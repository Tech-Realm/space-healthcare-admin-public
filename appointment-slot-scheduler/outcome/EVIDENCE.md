# Evidence: appointment-slot-scheduler

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check appointment-slot-scheduler`.

## Checks

```yaml
checks:
  - name: urgent-first-and-unbooked
    run: "python3 code/schedule.py outcome/fixtures/availability.csv outcome/fixtures/requests.csv --buffer 5 | tr '\\n' ';' | tr -d '\\r'"
    expect_stdout: "request,type,clinician,start,end;3,acute,Dr-A,2026-12-07 09:00,09:15;1,follow-up,Dr-A,2026-12-07 09:20,09:35;2,new-patient,Dr-A,2026-12-07 09:40,10:00;unbooked=4;"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 11 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:17:07 | local-python | default | darwin-a8f040c2 | FAIL | 0.13 |
| 2026-12-04T00:17:15 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:21:00 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T10:13:12 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:59:00 | local-python | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T17:59:00 | local-python | default | darwin-a8f040c2 | PASS | 0.22 |
| 2026-12-04T17:59:00 | local-python | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:11:01 | local-python | default | darwin-a8f040c2 | PASS | 0.54 |
| 2026-12-04T18:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.49 |

## Inputs (fixtures)

- `outcome/fixtures/availability.csv`
- `outcome/fixtures/requests.csv`

