"""How many pages to write at once on this machine (Rounds/round.sh without -j), and the size of a project's copy.

    jobs.py PROJECT PAGES WORK    prints "N why": N jobs, and the numbers it was chosen from
    jobs.py --size PROJECT        prints the size in KB of one copy of the project (Scripts/parallel.sh)

N is the smallest of: the number of pages, the number of processors, and how many jobs the memory holds (each job:
IR_LEAN_MEMORY_MB, or `[lean] memory_mb` in ir.toml, else 4500 MB for Lean, and 1500 MB for Python and GF; the memory
is what Linux reports as available, or elsewhere the machine's memory less 2 GB for the system). Every copy stays
until the merge, so the copies for all pages must fit under WORK; if they do not, N is 1: one page at a time, in the
project itself, needs no copy.
"""
import os
import shutil
import sys
import tomllib
from pathlib import Path

OTHER_MB = 1500    # Python and GF beside Lean, per job
SYSTEM_MB = 2048   # left to the system where the available memory is not known


def root(project):
    """The project's root (ir.toml's `root`): the folder a job copies."""
    p = Path(project)
    return (p / tomllib.loads((p / "ir.toml").read_text()).get("root", ".")).resolve()


def copy_kb(project):
    """The size of one copy: the project's root without Lean builds, Rounds/ and Web/ (parallel.sh leaves them out)."""
    total = 0
    for d, dirs, files in os.walk(root(project)):
        dirs[:] = [x for x in dirs if x not in (".lake", "lean", "Rounds", "Web")]
        total += sum(os.path.getsize(os.path.join(d, f)) for f in files if not os.path.islink(os.path.join(d, f)))
    return total // 1024


def memory_mb():
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) // 1024
    except OSError:
        pass
    return os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") // 2 ** 20 - SYSTEM_MB


def job_mb(project):
    lean = tomllib.loads((Path(project) / "ir.toml").read_text()).get("lean", {})
    return int(os.environ.get("IR_LEAN_MEMORY_MB", lean.get("memory_mb", 4500))) + OTHER_MB


def main():
    if sys.argv[1] == "--size":
        print(copy_kb(sys.argv[2]))
        return
    project, pages, work = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    cpus = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 1
    memory = max(1, memory_mb() // job_mb(project))
    n = max(1, min(pages, cpus, memory))
    need, free = copy_kb(project) * pages * 12 // 10, shutil.disk_usage(work).free // 1024
    why = f"pages {pages}, processors {cpus}, memory for {memory}"
    if n > 1 and need > free:
        n, why = 1, why + f"; the {pages} copies need about {need // 2 ** 20} GB and {free // 2 ** 20} GB are free"
    print(n, why)


if __name__ == "__main__":
    main()
