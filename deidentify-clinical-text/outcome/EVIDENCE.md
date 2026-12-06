# Evidence: deidentify-clinical-text

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check deidentify-clinical-text`.

## Checks

```yaml
checks:
  - name: all-planted-ids-removed
    run: "python3 code/deid.py outcome/fixtures/note.txt --names outcome/fixtures/names.txt 2>/dev/null | grep -cE 'Testperson|00987654|555-010|example\\.org|03/14|Alex Example|12 Sample|62704|92-year'; true"
    expect_stdout: "0"
  - name: clinical-content-kept
    run: "python3 code/deid.py outcome/fixtures/note.txt --names outcome/fixtures/names.txt 2>/dev/null"
    expect_regex: "\\[ZIP3 627\\][\\s\\S]*BP 128/82, started metformin 500 mg"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:52 | local-python | default | darwin-a8f040c2 | FAIL | 0.08 |
| 2026-12-04T00:17:07 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T00:21:01 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T10:13:13 | local-python | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T17:59:01 | local-python | default | darwin-a8f040c2 | PASS | 0.22 |
| 2026-12-04T17:59:01 | local-python | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T17:59:01 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:11:03 | local-python | default | darwin-a8f040c2 | PASS | 0.66 |
| 2026-12-04T18:11:04 | local-python | default | darwin-a8f040c2 | PASS | 0.59 |
| 2026-12-04T18:11:05 | local-python | default | darwin-a8f040c2 | PASS | 0.56 |

## Inputs (fixtures)

- `outcome/fixtures/names.txt`
- `outcome/fixtures/note.txt`

