# Plan appointment reminder send times (e.g. 72h and 24h before) that respect quiet hours and skip past times

## Goal

A send-plan CSV (appointment, channel, send_at) with reminders at chosen offsets, moved out of quiet hours, skipped if already past, ready for whatever sender the clinic uses.

Verified by: Synthetic: reminders at 07:00 move to 08:00 (end of quiet hours, still before the visit); a reminder already in the past is skipped.

## Steps

1. Run `python3 code/reminders.py appts.csv --offsets 72,24 --quiet 21-08 --now 2026-12-04T10:00`.
2. Feed the plan to the clinic's SMS/email tool.
3. Message text: date, time, location, how to reschedule; no clinical details.

## Edge cases

- If moving out of quiet hours would pass the appointment start, the reminder is moved earlier (to the evening before quiet starts).
- Patients without consent for a channel are excluded upstream.

## Don'ts

- Never put real patient data in fixtures, prompts, logs or git; fixtures are synthetic.
- Don't include diagnosis, test or procedure details in reminder text.
