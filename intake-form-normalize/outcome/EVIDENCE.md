# Evidence: intake-form-normalize

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check intake-form-normalize`.

## Checks

```yaml
checks:
  - name: normalised
    run: "python3 code/intake.py outcome/fixtures/form.txt | python3 -c \"import json,sys;r=json.load(sys.stdin);print(r['dob'],r['phone'],r['allergies'],len(r['medications']),r['missing'],r['consent'])\""
    expect_stdout: "1980-03-04 +15550100123 [] 2 ['insurance_id'] True"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:52 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:17:07 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:21:01 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:13:14 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:59:02 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:59:02 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:59:02 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:11:04 | local-python | default | darwin-a8f040c2 | PASS | 0.35 |
| 2026-12-04T18:11:04 | local-python | default | darwin-a8f040c2 | PASS | 0.49 |
| 2026-12-04T18:11:04 | local-python | default | darwin-a8f040c2 | PASS | 0.41 |

## Inputs (fixtures)

- `outcome/fixtures/form.txt`

