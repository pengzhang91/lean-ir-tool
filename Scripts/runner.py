"""Shared helpers: the project's settings, Lean and GF, and the declarations of each page.

The tool (this folder: Lean/, Grammar/, Scripts/, Web/) reads one project at a time: the folder named by
IR_PROJECT, or else the current folder. That folder holds `ir.toml` and the project's tables, pages and logs.
The declarations are elaborated in the Lean project `[lean] project` names. The tool's own Lean files
(`IRTool.*`) import only Lean; they are compiled with that project's Lean and added to its search path.

`inventory(key)` lists the declarations of one page, in the order of `Tables/Inventory.tsv`,
with their modules, files and declaring lines.
"""
import csv
from dataclasses import dataclass
from functools import lru_cache
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tomllib

TOOL = Path(__file__).resolve().parents[1]  # the tool: Lean/, Grammar/, Scripts/, Web/
# The tool's version. A glossary definition that no mode made Lean accept is marked with it, and a later version
# searches again (Tables/GlossaryFallbacks.tsv).
VERSION = "0.2"
# Paths are made absolute without following links, so that a link (such as local/<project>) stays in the
# paths the pages show.
BASE = Path(os.path.abspath(os.environ.get("IR_PROJECT") or Path.cwd()))  # the project's folder, with ir.toml
if not (BASE / "ir.toml").is_file():
    raise SystemExit(f"No ir.toml in {BASE}: run from the project's folder, or set IR_PROJECT to it.")
with (BASE / "ir.toml").open("rb") as source:
    CONFIG = tomllib.load(source)
KNOWN = {"root": None, "plugin": None, "lean": {"project", "pin", "own_modules", "own_prefix", "preamble", "extra", "vocabulary",
                                  "memory_mb", "seconds", "separate_pages"},
         "grammar": {"extensions", "domain", "english_overrides"}, "pages": {"first", "title", "intro", "project"}, "glossary": {"closure"},
         "arithmetic": {"exact", "division", "exact_classes", "division_classes"},
         "web": {"characterized", "brand", "heading", "conventions", "repository", "commit", "folder", "definitions_first",
                 "expanded", "main"},
         # How the person takes part in the project's rounds (METHOD.md 2.4): after how many rounds they are asked
         # (`every`; 0: only at the end), whether each plan waits for them (`plan`: "model" or "person"), and at most
         # how many rounds run (`max_rounds`, default 3). Read by whoever runs the rounds, not by the tool.
         "rounds": {"every", "plan", "max_rounds", "limit"}}
for _k, _v in CONFIG.items():
    if _k not in KNOWN or (KNOWN[_k] and not set(_v) <= KNOWN[_k]):
        raise SystemExit(f"ir.toml: unknown setting {_k}" + (f": {sorted(set(_v) - KNOWN[_k])}" if _k in KNOWN else ""))
_rounds = CONFIG.get("rounds", {})
if not (isinstance(_rounds.get("every", 1), int) and _rounds.get("every", 1) >= 0
        and _rounds.get("plan", "model") in ("model", "person")
        and isinstance(_rounds.get("max_rounds", 3), int) and _rounds.get("max_rounds", 3) >= 1
        and isinstance(_rounds.get("limit", 0), int) and _rounds.get("limit", 0) >= 0):
    raise SystemExit("ir.toml: [rounds] every is a number ≥ 0, plan is \"model\" or \"person\", max_rounds a number ≥ 1, "
                     "limit a number ≥ 0 (0: no limit)")


def table(name, quoting=csv.QUOTE_MINIMAL):
    """The rows of the project's table Tables/<name>, as dicts. Only Pages.tsv and Inventory.tsv are required: a
    table the project does not have is empty."""
    path = BASE / "Tables" / name
    if not path.exists():
        return []
    with path.open() as source:
        return list(csv.DictReader(source, delimiter="\t", quoting=quoting))
ROOT = Path(os.path.normpath(BASE / CONFIG.get("root", ".")))        # the project's root: README, local/
LEAN = CONFIG["lean"]
PROJECT = Path(os.path.normpath(BASE / LEAN["project"]))            # the Lean project whose declarations are read
PIN = LEAN.get("pin", {})
COMMIT = PIN.get("commit")
PROJECT_URL = PIN.get("url")
OWN_MODULES = tuple(LEAN["own_modules"])                # the project's own modules, by their first component
OWN = LEAN["own_prefix"]                                # the namespace of the project's own constants
# A project vouches only for its own classes' arithmetic (selector.PROJECT_CLASSES): a library class there (Sub, say)
# would let every rule write that class's operations, the inexact ones too.
for _key in ("exact_classes", "division_classes"):
    for _c in CONFIG.get("arithmetic", {}).get(_key, []):
        if not _c.startswith(OWN):
            raise SystemExit(f"ir.toml: [arithmetic] {_key} names {_c}, which is not the project's own (own_prefix {OWN})")
# The settings at the top of every file Lean elaborates. Only open, attribute and set_option: they let more
# readings elaborate, and the kernel still compares each reading with the declaration's type.
PRELUDE = list(LEAN.get("preamble", []))
for _line in PRELUDE:
    if not re.match(r"(open|attribute \[local [^\]]*\]|set_option) ", _line):
        raise SystemExit(f"ir.toml: a preamble line may only open, set an attribute locally or set an option: {_line}")
# The project's own Lean vocabulary: modules of `[lean] extra` that every checked reading imports, next to the
# tool's IRTool.Vocabulary, for phrases whose Lean side the project defines (as constants of its own).
VOCABULARIES = list(LEAN.get("vocabulary", []))
BUILD = ROOT / "local" / "ir-build"                     # the compiled Lean files of the tool and the project
CACHE = ROOT / "local" / "ir-cache"                     # Lean's results from earlier runs (see Cache)
FRESH = os.environ.get("IR_FRESH") == "1"               # reuse no earlier result (reader.py --fresh)
LAKE = ["lake"]
with (BASE / "Tables" / "Pages.tsv").open() as source:
    PAGES = {r["page"]: r for r in csv.DictReader(source, delimiter="\t")}
KEYS = tuple(PAGES)
with (BASE / "Tables" / "Inventory.tsv").open() as source:
    # Every file the reader gives Lean imports the modules of all the pages, so that a page reads and checks the
    # same whether it is processed alone or with the others, and Lean loads them once for all pages.
    _ROWS = list(csv.DictReader(source, delimiter="\t"))
    ALL_MODULES = sorted({r["module"] for r in _ROWS})
# `[lean] separate_pages = true`: a file imports only the modules of the pages whose declarations it exports or
# checks, so each page reads and checks the same whether processed alone or with the others. For a project whose
# pages are independent files that cannot all be imported together (two of them declare the same name).
SEPARATE = bool(LEAN.get("separate_pages", False))
PAGE_OF = {r["declaration"]: r["page"] for r in _ROWS}
PAGE_MODULES = {}
for _r in _ROWS:
    PAGE_MODULES.setdefault(_r["page"], set()).add(_r["module"])


def modules_of(decls):
    """The project's modules that a Lean file exporting or checking these declarations imports: those of all the
    pages, or, with `separate_pages`, those of the declarations' own pages."""
    if not SEPARATE:
        return list(ALL_MODULES)
    missing = [d for d in decls if d not in PAGE_OF]
    if missing:
        raise ValueError(f"Not in Tables/Inventory.tsv, so on no page: {missing[:5]}")
    return sorted({m for d in decls for m in PAGE_MODULES[PAGE_OF[d]]})


def by_modules(decls):
    """{modules: [indices]} of these declarations, by the modules their Lean file imports (modules_of), in order:
    one group unless `separate_pages`."""
    groups = {}
    for i, d in enumerate(decls):
        groups.setdefault(tuple(modules_of([d])), []).append(i)
    return groups
PAGES_CONFIG = CONFIG.get("pages", {})
FIRST = PAGES_CONFIG.get("first", KEYS[0])
# The grammar: the tool's core (Grammar/IR.gf, IREng.gf, IRLean.gf), then the project's extensions in the order of
# `[grammar] extensions`. An extension "path/X" is the abstract module path/X.gf, which extends IR, its concrete
# modules XEng.gf and XLean.gf, and, if the selector needs constructions for it, path/X.py (see selector.py).
GRAMMAR_CONFIG = CONFIG.get("grammar", {})
# `[glossary] closure = true`: the glossary also reads the project's definitions that other definitions show.
GLOSSARY_CONFIG = CONFIG.get("glossary", {})
GRAMMARS = [(TOOL / "Grammar", "IR")]
for _p in GRAMMAR_CONFIG.get("extensions", []):
    _path = Path(os.path.normpath(BASE / _p))
    if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", _path.name) or _path.name in [n for _, n in GRAMMARS]:
        raise SystemExit(f"ir.toml: a grammar extension needs a new module name, a capitalized word: {_p}")
    for _s in ("", "Eng", "Lean"):
        if not (_path.parent / f"{_path.name}{_s}.gf").is_file():
            raise SystemExit(f"ir.toml: the grammar extension {_p} has no {_path.name}{_s}.gf")
    GRAMMARS.append((_path.parent, _path.name))


def declared(path):
    """The categories and functions an abstract module declares, {name: "category" or "function"}."""
    text = re.sub(r"--.*", "", re.sub(r"\{-.*?-\}", "", path.read_text(), flags=re.S))
    out, section = {}, None
    for statement in (text.split("{", 1)[1].rsplit("}", 1)[0] if "{" in text else "").split(";"):
        words = statement.split()
        if not words:
            continue
        if words[0] in ("cat", "fun", "data", "def", "flags"):
            section, statement = words[0], statement.split(words[0], 1)[1]
        if section == "cat":
            out |= {part.split()[0]: "category" for part in statement.split(",") if part.split()}
        elif section in ("fun", "data") and ":" in statement:
            out |= {n.strip(): "function" for n in statement.split(":", 1)[0].split(",") if n.strip()}
        elif section == "data" and "=" in statement:   # data C = f | g …
            out[statement.split("=", 1)[0].split()[0]] = "category"
            out |= {part.split()[0]: "function" for part in statement.split("=", 1)[1].split("|") if part.split()}
    return out


# GF allows a name once in a grammar: an extension that declares a category or function of the core (or of an earlier
# extension) would stop GF with an error that does not name the extension, and a rule card's slots for it would
# replace the core's.
_DECLARED = {}
for _folder, _name in GRAMMARS:
    for _n, _kind in declared(_folder / f"{_name}.gf").items():
        if _n in _DECLARED:
            raise SystemExit(f"Grammar extension {_name}: the {_kind} {_n} is already declared in {_DECLARED[_n]}.gf; "
                             "rename it in the extension")
        _DECLARED[_n] = _name


@lru_cache(maxsize=None)
def plugin():
    """The project's plugin (ir.toml, `plugin`), or None. The tool calls the plugin's functions where it has them:
    heading(entry), the heading of a declaration on its page (default: its name); check(key), problems that stop
    the reading of a page (such as citations of the source that do not match it); and the hooks of web.py
    (describe, index_source, QUOTED)."""
    if "plugin" not in CONFIG:
        return None
    path = BASE / CONFIG["plugin"]
    spec = importlib.util.spec_from_file_location("ir_plugin", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules["ir_plugin"] = module
    spec.loader.exec_module(module)
    return module


def grammar_files():
    """The source files of the grammar, the core's first."""
    return [folder / f"{name}{s}.gf" for folder, name in GRAMMARS for s in ("", "Eng", "Lean")]


def copy_grammar(work):
    """Copy the grammar's source files into `work`, where a grammar made from them is compiled."""
    for f in grammar_files():
        if not (work / f.name).exists():
            shutil.copyfile(f, work / f.name)


# Core rules whose English the project's extensions write instead (`[grammar] english_overrides`): the core's English
# module is inherited without them, and an extension's English module defines them (`IREng - [R, …] ** { lin R = … }`).
# Their Lean side stays the core's: an extension's Lean module that defined one too would clash with the core's, which
# GF refuses. So an override changes only how a rule reads; it is parsed back, checked and audited like a rule.
ENGLISH_OVERRIDES = list(GRAMMAR_CONFIG.get("english_overrides", []))
# Not the rules whose symbols the conventions define (arithmetic, ℕ's truncated operations, numerals, the entries of
# structures and constructors): a project's English for them would mean something else under the same conventions.
FIXED_ENGLISH = {"Add", "Minus", "Mul", "Div", "Pow", "Neg", "SMul", "Mod", "NatSub", "NatDiv", "NumT", "As", "Cast",
                 "Make", "MadeTerm", "IsElement", "Elem", "FinSum", "FinProd"}
if FIXED_ENGLISH & set(ENGLISH_OVERRIDES):
    raise SystemExit(f"ir.toml: [grammar] english_overrides may not change {sorted(FIXED_ENGLISH & set(ENGLISH_OVERRIDES))}, "
                     "whose symbols the conventions define")


def grammar_parents(suffix=""):
    """The modules that a grammar made from the whole grammar extends: "IR" and each extension (the core's English
    module without the rules the project overrides)."""
    def module(i, name):
        if i == 0 and suffix == "Eng" and ENGLISH_OVERRIDES:
            return f"{name}{suffix} - [{', '.join(ENGLISH_OVERRIDES)}]"
        return name + suffix
    return ", ".join(module(i, name) for i, (_, name) in enumerate(GRAMMARS))


# GF compiles a rule once for every combination of its arguments' parameters (a Term has 13 bracket classes): a rule with
# k Term arguments is 13^k rules, and past about a million GF runs out of memory. Such a rule must take its arguments in
# a category without parameters (Val, Case), as the constructor-by-fields and match rules and the frames of six or more
# slots (selector.frame_val_slots) do.
MAX_COMBINATIONS = 10 ** 6


@lru_cache(maxsize=None)
def parameter_sizes():
    """For each category of the English grammar (the core and the extensions), how many parameter values it carries."""
    params, sizes = {}, {}
    for folder, name in GRAMMARS:
        path = folder / f"{name}Eng.gf"
        if not path.exists():
            continue
        text = re.sub(r"--.*", "", path.read_text())
        sections = re.split(r"(?m)^\s*(param|lincat|lin|oper|flags)\b", text)
        for kind, body in zip(sections[1::2], sections[2::2]):
            if kind == "param":
                for m in re.finditer(r"(\w+)\s*=\s*([A-Z]\w*(?:\s*\|\s*[A-Z]\w*)*)\s*;", body):
                    params[m[1]] = len(m[2].split("|"))
            elif kind == "lincat":
                for m in re.finditer(r"([\w\s,]+?)\s*=\s*(\{[^}]*\}|\w+)\s*;", body):
                    size = 1
                    for field in m[2].strip("{}").split(";"):
                        if ":" in field:
                            size *= params.get(field.split(":")[1].strip(), 1)
                    for cat in m[1].split(","):
                        sizes[cat.strip()] = size
    return sizes


def check_combinations(abstract, where):
    """Refuse a rule (a `fun` line, or `f, g : A -> B ;`) whose arguments' parameters combine into more than
    MAX_COMBINATIONS rules, before GF tries to compile it."""
    sizes = parameter_sizes()
    for m in re.finditer(r"(?:fun\s+)?([\w, ]+?)\s*:\s*([\w\s>-]+?)\s*;", abstract):
        args = [a.strip() for a in m[2].split("->")][:-1]
        n = 1
        for a in args:
            n *= sizes.get(a, 1)
        if n > MAX_COMBINATIONS:
            raise ValueError(f"{where}: rule {m[1].strip()} has {n:,} combinations of its arguments' parameters (more "
                             f"than {MAX_COMBINATIONS:,}); give its arguments a category without parameters, as Val")


@lru_cache(maxsize=None)
def checked_grammar():
    """The pre-check of the core grammar and the project's extensions, once per run."""
    check_combinations(abstract_source(), "the grammar and its extensions")


def abstract_source():
    """The abstract syntax of the whole grammar, without comments."""
    return "".join(re.sub(r"--.*", "", (folder / f"{name}.gf").read_text()) for folder, name in GRAMMARS)


def run(args, *, cwd, stdin=None, env=None, check=True):
    result = subprocess.run(args, cwd=cwd, input=stdin, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and result.returncode:
        raise ValueError(result.stdout + result.stderr)
    return result


@lru_cache(maxsize=None)
def lean_path():
    """The Lean project's search path, then the compiled files of the tool and of the project."""
    if COMMIT:
        head = run(["git", "rev-parse", "HEAD"], cwd=PROJECT).stdout.strip()
        if head != COMMIT:
            raise ValueError(f"{PROJECT} is at {head}, expected {COMMIT}")
        if run(["git", "status", "--porcelain"], cwd=PROJECT).stdout.strip():
            raise ValueError(f"{PROJECT} has changes that are not in commit {COMMIT}")
    path = run([*LAKE, "env", "printenv", "LEAN_PATH"], cwd=PROJECT).stdout.strip()
    return path + os.pathsep + str(BUILD)


# The tool's Lean files, each after the ones it imports, and the options of their Lake library.
TOOL_MODULES = ["IRTool.Export", "IRTool.Check", "IRTool.Vocabulary", "IRTool.Glossary"]   # in import order
TOOL_OPTIONS = ["-DautoImplicit=false", "-DrelaxedAutoImplicit=false"]


def compile_lean(src, root, module, options=()):
    olean = BUILD / Path(*module.split(".")).with_suffix(".olean")
    olean.parent.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["LEAN_PATH"] = lean_path()
    run([lean_binary(), *options, f"--root={root}", "-o", str(olean), "-i", str(olean.with_suffix(".ilean")),
         str(src)], cwd=PROJECT, env=env)


def build_reader():
    """The tool's Lean files (Lean only), then the project's own Lean files of `[lean] extra`, which may
    import the Lean project; all compiled with the Lean project's Lean. A file is compiled again when it or
    an earlier file changed, or when the Lean project's Lean or the tool's version changed (a release unpacked from
    an archive keeps its files' times, which may be older than the files compiled by the version before)."""
    stamp = BUILD / "toolchain"
    version = run([lean_binary(), "--version"], cwd=PROJECT).stdout.strip() + f"\nir-tool {VERSION}"
    sources = [(TOOL / "Lean" / Path(*m.split(".")).with_suffix(".lean"), TOOL / "Lean", m, TOOL_OPTIONS)
               for m in TOOL_MODULES]
    for folder in LEAN.get("extra", []):
        top = Path(os.path.normpath(BASE / folder))
        for src in sorted(top.glob("*.lean")):
            sources.append((src, top.parent, f"{top.name}.{src.stem}", ()))
    stale = not stamp.exists() or stamp.read_text() != version
    for src, root, module, options in sources:
        olean = BUILD / Path(*module.split(".")).with_suffix(".olean")
        stale = stale or not olean.exists() or olean.stat().st_mtime < src.stat().st_mtime
        if stale:
            compile_lean(src, root, module, options)
    BUILD.mkdir(parents=True, exist_ok=True)
    stamp.write_text(version)


@lru_cache(maxsize=None)
def lean_binary():
    """The toolchain's own `lean`, not elan's proxy, so that the memory measured is Lean's."""
    return run(["elan", "which", "lean"], cwd=PROJECT).stdout.strip()


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read_cache_file(path):
    """A cache file's entries, or none when it is missing or cannot be read (cut short when a disk filled up, say):
    a cache only saves work, so an unreadable one is set aside and its results are computed again."""
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text())
    except (ValueError, UnicodeDecodeError):
        print(f"Cache file {path} cannot be read; it is set aside and its results are computed again.", flush=True)
        path.replace(path.with_suffix(".unreadable"))
        return {}


_STAMPS = None   # {path: [[size, mtime_ns], sha256]} of the files hashed by earlier runs


def file_digests(files):
    """{file: SHA-256 of its content}. A file whose size and modification time are those recorded by an earlier
    run keeps that run's hash; the others are read."""
    global _STAMPS
    stamps_path = CACHE / "file-hashes.json"
    if _STAMPS is None:
        _STAMPS = read_cache_file(stamps_path)
    out = {}
    for f in files:
        st = f.stat()
        stamp = [st.st_size, st.st_mtime_ns]
        known = _STAMPS.get(str(f))
        out[f] = known[1] if known and known[0] == stamp else sha256(f.read_bytes())
        _STAMPS[str(f)] = [stamp, out[f]]
    CACHE.mkdir(parents=True, exist_ok=True)
    part = stamps_path.with_suffix(f".{os.getpid()}")
    part.write_text(json.dumps(_STAMPS))
    part.replace(stamps_path)
    return out


@lru_cache(maxsize=None)
def environment():
    """A fingerprint of everything Lean loads besides the file it is given: its version, the Lean project's
    packages (lake-manifest.json), and every compiled file of the Lean project and of the tool (by content)."""
    h = hashlib.sha256()
    h.update(run([lean_binary(), "--version"], cwd=PROJECT).stdout.encode())
    h.update((PROJECT / "lake-manifest.json").read_bytes())
    for top in (PROJECT / ".lake" / "build" / "lib" / "lean", BUILD):
        files = sorted(p for p in top.rglob("*") if p.is_file()
                       and not p.name.endswith((".hash", ".trace", ".ilean", ".json")) and p.name != "toolchain")
        digests = file_digests(files)
        for f in files:
            h.update(f"{f.relative_to(top)}\0{digests[f]}\n".encode())
    return h.hexdigest()


class Cache:
    """Lean's results for commands in one context: the environment, the imports and the lines before the
    commands. A command's result depends only on these and on its own text (each command is elaborated on its
    own, and its messages carry no line numbers), so a result found here is the one Lean would print again.
    With FRESH nothing is read, and this run's results replace the stored ones."""
    used = {}   # kind -> {"run": n, "reused": n}

    def __init__(self, kind, *context, lean=True):
        self.used = Cache.used.setdefault(kind, {"run": 0, "reused": 0})
        context = [environment(), *context] if lean else list(context)
        self.path = CACHE / kind / f"{sha256(chr(0).join(context).encode())}.json"
        self.data = read_cache_file(self.path)
        self.new = {}

    def get(self, command):
        if FRESH or command not in self.data:
            return None
        self.used["reused"] += 1
        return self.data[command]

    def put(self, command, value):
        self.used["run"] += 1
        self.new[command] = value

    def save(self):
        if self.new:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            part = self.path.with_suffix(f".{os.getpid()}")
            part.write_text(json.dumps({**self.data, **self.new}, ensure_ascii=False))
            part.replace(self.path)


def declaration_files(entries):
    """SHA-256 of the Lean files that declare these entries (their paths below the Lean project and their bytes):
    the check log records it, and the web pages show signatures and docstrings only from these exact files."""
    h = hashlib.sha256()
    for path in sorted({e.path for e in entries}):
        h.update(f"{os.path.relpath(path, PROJECT)}\0".encode() + path.read_bytes() + b"\0")
    return h.hexdigest()


class LeanRunaway(Exception):
    """Lean's memory passed the limit, or Lean printed nothing for longer than the time limit, and the run was
    stopped. `output` is what Lean printed until then."""
    def __init__(self, message, output=""):
        super().__init__(message)
        self.output = output


def footprint(pid):
    """The physical footprint of a process in bytes: resident, compressed and swapped memory (macOS), anonymous
    resident and swapped memory (Linux, /proc/PID/status). Lean's own memory cap (`--memory`) does not stop elaboration, and its
    resident size hides what is swapped out."""
    if sys.platform.startswith("linux"):
        try:
            with open(f"/proc/{pid}/status") as f:
                fields = dict(line.split(":", 1) for line in f if ":" in line)
        except OSError:
            return 0
        # Anonymous memory, resident or swapped: not the pages of mapped files (Mathlib's .olean files, which the
        # kernel can drop and read again), which macOS's footprint does not count either.
        return sum(int(fields.get(k, "0 kB").split()[0]) for k in ("RssAnon", "VmSwap")) * 1024
    import ctypes

    class Info(ctypes.Structure):   # struct rusage_info_v0
        _fields_ = [("uuid", ctypes.c_uint8 * 16)] + [(f, ctypes.c_uint64) for f in (
            "user_time", "system_time", "pkg_idle_wkups", "interrupt_wkups", "pageins", "wired_size",
            "resident_size", "phys_footprint", "proc_start_abstime", "proc_exit_abstime")]
    info = Info()
    if ctypes.CDLL("/usr/lib/libproc.dylib").proc_pid_rusage(pid, 0, ctypes.byref(info)) != 0:
        return 0
    return info.phys_footprint


def lean(path):
    """Elaborate one Lean file in the Lean project's environment; messages as JSON lines.

    A run whose memory passes IR_LEAN_MEMORY_MB megabytes (default: `[lean] memory_mb` in ir.toml, else 4500),
    or that prints nothing for IR_LEAN_SECONDS seconds (default: `[lean] seconds`, else 600), is stopped and raises
    LeanRunaway. The time counts from the last thing Lean printed: the checks print a line each when they are done,
    so it limits one check (or Lean's start, which loads the imports), not the whole file. A kernel check that
    computes (a sum over the divisors of 30⁴, unfolded) can run for many minutes with steady memory, which the
    memory limit alone does not stop. A successful check prints nothing, so a run that ends any other way than
    with exit code 0 or 1 (1: some command failed) raises too: its output is never read as a result."""
    import pty
    import select
    import tempfile
    import threading
    import time
    import tty
    env = os.environ.copy()
    env["LEAN_PATH"] = lean_path()
    limit = int(os.environ.get("IR_LEAN_MEMORY_MB", LEAN.get("memory_mb", 4500))) * 2 ** 20
    seconds = float(os.environ.get("IR_LEAN_SECONDS", LEAN.get("seconds", 600)))
    # Lean's output goes to a terminal (a pseudo-terminal, raw, so that a line ends in \n alone), where it writes each
    # line at once; into a file or a pipe it would keep it until it exits, and a run stopped early would show nothing
    # of the checks it finished. A thread copies it into `out` as it comes.
    master, slave = pty.openpty()
    tty.setraw(slave)
    stop = threading.Event()
    with tempfile.TemporaryFile("w+b") as out, tempfile.TemporaryFile("w+") as err:

        def copy():
            while True:
                if select.select([master], [], [], 0.1)[0]:
                    data = os.read(master, 1 << 16)
                    if data:
                        out.write(data)
                        out.flush()
                        continue
                if stop.is_set():
                    return
        copier = threading.Thread(target=copy, daemon=True)
        try:
            # Lean exits after `maxErrors` errors (100 by default; only the command line sets it), so that later
            # checks would print nothing, as if accepted: no limit. reader.lean_file also checks that Lean read the
            # whole file.
            process = subprocess.Popen([lean_binary(), "-DmaxErrors=0", "--json", str(path)], cwd=PROJECT, env=env,
                                       stdout=slave, stderr=err)
            copier.start()
            peak, size, since, why = 0, 0, time.monotonic(), None
            while process.poll() is None:
                peak = max(peak, footprint(process.pid))
                now = os.fstat(out.fileno()).st_size
                if now != size:
                    size, since = now, time.monotonic()
                why = (f"Lean used more than {limit // 2 ** 20} MB" if peak > limit else
                       f"Lean printed nothing for {seconds:g} s" if time.monotonic() - since > seconds else None)
                if why:
                    process.kill()
                    process.wait()
                    break
                time.sleep(0.25)
        finally:
            # Lean has ended: what it wrote is in the terminal's buffer, which the thread empties before it stops.
            stop.set()
            if copier.is_alive():
                copier.join()
            os.close(master)
            os.close(slave)
        out.seek(0)
        if why:
            # The output may end inside a character Lean was writing: decode leniently.
            raise LeanRunaway(f"{path.name}: {why} and was stopped", out.read().decode("utf-8", errors="replace"))
        err.seek(0)
        result = subprocess.CompletedProcess(process.args, process.returncode, out.read().decode("utf-8"), err.read())
    if result.returncode not in (0, 1):
        raise ValueError(f"{path.name}: Lean ended with code {result.returncode}\n{result.stderr[-2000:]}")
    return result


@lru_cache(maxsize=None)
def gf_fingerprint(gf, libraries):
    """SHA-256 of the GF executable and of its libraries."""
    h = hashlib.sha256(Path(gf).read_bytes())
    for lib in sorted(Path(libraries).glob("*.dylib")) if libraries else []:
        h.update(lib.read_bytes())
    return h.hexdigest()


GF_HEADER = re.compile(r"\b(?:abstract|concrete|resource|interface|instance)\s+\w+(?:\s+of\s+(\w+))?\s*=([^{]*)\{")


def gf_sources(work, modules):
    """{module: text} for the modules and every module they extend, open or implement, all in `work`."""
    found, todo = {}, list(modules)
    while todo:
        m = todo.pop()
        if m in found:
            continue
        found[m] = (work / f"{m}.gf").read_text()
        head = GF_HEADER.search(re.sub(r"--.*", "", found[m]))
        if not head:
            raise ValueError(f"{m}.gf: no module header")
        # Not the rules a module is inherited without or with only (`IREng - [Pow]`, `IREng [Pow]`).
        parents = re.sub(r"\[[^\]]*\]", "", head[2])
        deps = ([head[1]] if head[1] else []) + [d for d in re.findall(r"[A-Za-z_]\w*", parents)
                                                 if d not in ("open", "in", "with")]
        for d in deps:
            if not (work / f"{d}.gf").is_file():
                raise ValueError(f"{m}.gf uses {d}, which is not in {work}")
        todo += deps
    return found


class Grammar:
    """A GF grammar made in `work` from `name`.gf and its concrete `languages`, run in batch mode.
    GF is `GF_BIN`, `gf` on the path, or a copy in `local/tools/` of this project.
    GF's output is a function of the grammar's sources, GF itself and the command, so a command's output from an
    earlier run with the same sources and GF is reused (Cache). GF compiles the grammar only when a command
    must run; the sources must then still be the ones the grammar was made from."""

    def __init__(self, work, name, languages, source_dir):
        self.work = work
        self.env = os.environ.copy()
        self.gf = os.environ.get("GF_BIN") or shutil.which("gf")
        libraries = None
        if not self.gf:
            local = ROOT / "local" / "tools"
            if not (local / "gf").is_file():
                raise ValueError("Set GF_BIN to the path of your GF executable.")
            self.gf = str(local / "gf")
            self.env["DYLD_LIBRARY_PATH"] = libraries = str(local)
        for module in (name, *languages):
            if source_dir != work:
                shutil.copyfile(source_dir / (module + ".gf"), work / (module + ".gf"))
        self.modules = (name, *languages)
        self.gf_id = gf_fingerprint(self.gf, libraries)
        self.key = self.sources_key()
        self.cache = Cache("gf", self.key, lean=False)
        self.compiled = False

    def sources_key(self):
        sources = gf_sources(self.work, self.modules)
        return sha256(chr(0).join([self.gf_id, *(f"{m}{chr(0)}{sources[m]}" for m in sorted(sources))]).encode())

    def compile(self):
        if self.sources_key() != self.key:
            raise ValueError(f"The sources of grammar {self.modules[0]} changed after it was made")
        run([self.gf, "-make", *(lang + ".gf" for lang in self.modules[1:])], cwd=self.work, env=self.env)
        self.compiled = True

    def batch(self, commands, grammar):
        out = [self.cache.get(f"{grammar}{chr(0)}{cmd}") for cmd in commands]
        todo = [i for i, o in enumerate(out) if o is None]
        if not todo:
            return out
        if not self.compiled:
            self.compile()
        marker = "END_OF_SCOPE_RESULT"
        script = "".join(f'{commands[i]}\nps "{marker}"\n' for i in todo)
        result = run([self.gf, "--run", grammar + ".pgf"], cwd=self.work, env=self.env, stdin=script)
        groups = re.split(rf"(?m)^{marker}$", result.stdout)
        if len(groups) != len(todo) + 1 or groups[-1].strip() or result.stderr.strip():
            raise ValueError(f"Unexpected GF output: {result.stderr or result.stdout[:400]}")
        for i, group in zip(todo, groups):
            out[i] = [line.strip() for line in group.splitlines() if line.strip()]
            self.cache.put(f"{grammar}{chr(0)}{commands[i]}", out[i])
        self.cache.save()
        return out

    def render(self, trees, grammar, language):
        results = self.batch([f"l -all -lang={language} {tree}" for tree in trees], grammar)
        out = []
        for tree, result in zip(trees, results):
            if len(result) != 1:
                raise ValueError(f"Expected one linearization of {tree}, got {result}")
            out.append(result[0])
        return out


@dataclass(frozen=True)
class Entry:
    name: str
    module: str
    path: Path
    line: int


def module_file(module):
    """The source file of a module of the project, of the Lean project or of one of its packages."""
    rel = Path(*module.split(".")).with_suffix(".lean")
    for root in (ROOT, PROJECT / "src", PROJECT, *sorted((PROJECT / ".lake" / "packages").glob("*"))):
        if (root / rel).is_file():
            return root / rel
    raise ValueError(f"No source file for module {module}")


DECL = re.compile(r"^(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|nonrec)\s+)*"
                  r"(?:theorem|lemma|alias|def|abbrev|instance|structure|class|inductive)\s+([^\s:({\[]+)")


def declarations(path):
    """Full name -> declaring line, for the declarations of one file. Namespaces and sections are
    followed; a name written in full (New.x, _root_.x) is taken as written."""
    out, scopes = {}, []
    for line, s in enumerate(path.read_text().splitlines(), 1):
        if m := re.fullmatch(r"namespace ([\w.']+)\s*", s):
            scopes.append(("namespace", m[1]))
        elif m := re.fullmatch(r"(?:noncomputable\s+)?section(?:\s+([\w.']+))?\s*", s):
            scopes.append(("section", m[1] or ""))
        elif re.fullmatch(r"mutual\s*", s):   # closed by a bare `end`, like an anonymous section
            scopes.append(("mutual", ""))
        elif m := re.fullmatch(r"end(?:\s+([\w.']+))?\s*", s):
            if scopes:
                scopes.pop()
        elif m := DECL.match(s):
            name = m[1].removesuffix(".")   # `theorem f.{u} : …` names its universes after the name
            prefix = [n for kind, n in scopes if kind == "namespace"]
            full = name[len("_root_."):] if name.startswith("_root_.") else ".".join([*prefix, name])
            out.setdefault(full, line)
    return out


def inventory(key):
    """The declarations of one page, in the order of Tables/Inventory.tsv."""
    with (BASE / "Tables" / "Inventory.tsv").open() as source:
        rows = [r for r in csv.DictReader(source, delimiter="\t") if r["page"] == key]
    entries = []
    for r in rows:
        path = module_file(r["module"])
        found = declarations(path)
        short = r["declaration"]
        if short not in found:
            matches = [n for n in found if n == short or n.endswith("." + short)]
            if len(matches) != 1:
                raise ValueError(f"{short}: {len(matches)} declarations of that name in {r['module']}")
            short = matches[0]
        entries.append(Entry(short, r["module"], path, found[short]))
    if not entries or len({e.name for e in entries}) != len(entries):
        raise ValueError(f"Empty or duplicate inventory for page {key}")
    return entries
