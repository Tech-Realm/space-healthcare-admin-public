# Evidence: appointment-reminder-plan

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check appointment-reminder-plan`.

## Checks

```yaml
checks:
  - name: plan
    run: "python3 code/reminders.py outcome/fixtures/appts.csv --offsets 72,24 --quiet 21-08 --now 2026-12-04T10:00 | tr '\\n' ';' | tr -d '\\r'"
    expect_stdout: "appointment,channel,offset_h,send_at,note;A1,sms,72,2026-12-05 08:00,moved after quiet hours;A1,sms,24,2026-12-07 08:00,moved after quiet hours;A2,email,72,,skipped (past);A2,email,24,2026-12-04 15:00,;"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:51 | local-python | default | darwin-a8f040c2 | FAIL | 0.08 |
| 2026-12-04T00:17:06 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T00:21:00 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T10:13:12 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:58:59 | local-python | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T17:59:00 | local-python | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T17:59:00 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:10:58 | local-python | default | darwin-a8f040c2 | PASS | 1.05 |
| 2026-12-04T18:11:01 | local-python | default | darwin-a8f040c2 | PASS | 2.38 |
| 2026-12-04T18:11:01 | local-python | default | darwin-a8f040c2 | PASS | 0.51 |

## Inputs (fixtures)

- `outcome/fixtures/appts.csv`

