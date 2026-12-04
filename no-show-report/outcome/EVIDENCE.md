# Evidence: no-show-report

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check no-show-report`.

## Checks

```yaml
checks:
  - name: rates
    run: "python3 code/noshow.py outcome/fixtures/history.csv --flag 0.25 --min-n 4"
    expect_regex: "overall +30\\.0% n=10[\\s\\S]*day:Mon +50\\.0% n=4 FLAG[\\s\\S]*day:Tue +0\\.0% n=3 low-n"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:52 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:17:08 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T00:21:01 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T10:13:14 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:59:02 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:59:02 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:59:03 | local-python | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:11:06 | local-python | default | darwin-a8f040c2 | PASS | 0.37 |
| 2026-12-04T18:11:06 | local-python | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:11:06 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |

## Inputs (fixtures)

- `outcome/fixtures/history.csv`

