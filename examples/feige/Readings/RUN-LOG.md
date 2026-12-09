# Check log

Written by `reader.py` from the saved pages; do not edit.

- Feige: 1/1 readings checked; 1071/1071 random trees recovered

Lean environment (Lean's version, the packages and every compiled file): `7e5f4cbc88bc14d27ba26907b0c4c0ce355337eb676cb37cc3d54722f70a7dc0`

## Feige

SHA-256 of the checked page: `545750d0412421c597a6200f109e63481dd3ba3cabc36b31493c2730c53c418e`
SHA-256 of the Lean files that declare its statements: `6dd039236d71fc5ddd216a20fb62c6a718e9a5b6de8e228725a4caa2c040ce15`

### `sharp_unit_slack_feige_complete` · `PalomarFeige.sharp_unit_slack_feige_complete`

- GF parses of the saved body: 1 complete
- Parsed tree equals the tree selected from the Lean export: True
- Saved body is the canonical rendering of the parsed tree: True
- Lean: accepted

Recovered proposition P′:

```lean
∀ ( n : ℕ ) , ∀ ( _ : ( 0 < n ) ) , ( PalomarFeige.IsOptimalFixedDimensionalFeigeBound n ( ( n / ( n + 1 ) ) ^ n ) )
```

Grammar regression for Feige: 1071/1071 random trees of the readings' grammars (fixed seed) came back as the unique parse of their own English.
