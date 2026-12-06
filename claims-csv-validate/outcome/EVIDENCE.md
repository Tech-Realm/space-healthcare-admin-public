# Evidence: claims-csv-validate

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check claims-csv-validate`.

## Checks

```yaml
checks:
  - name: errors-per-line
    run: "python3 code/claims_check.py outcome/fixtures/batch.csv 2026-12-04 | tr '\\n' ';'"
    expect_stdout: "C1 OK;C2 ERR npi check digit;C3 ERR icd10 shape; cpt/hcpcs shape;C4 ERR dos after claim date;C5 ERR charge <= 0;lines_with_errors=4;"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:52 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:17:07 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:21:00 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T10:13:13 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:59:01 | local-python | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:59:01 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:59:01 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.22 |
| 2026-12-04T18:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.31 |

## Inputs (fixtures)

- `outcome/fixtures/batch.csv`

