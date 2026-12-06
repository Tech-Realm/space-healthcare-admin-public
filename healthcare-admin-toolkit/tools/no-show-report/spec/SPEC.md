# Measure appointment no-show rates by weekday, hour band and visit type and suggest where to overbook

## Goal

A no-show rate table (overall, by weekday, by hour band, by visit type) from appointment history, with the slots whose rate is above a threshold flagged as overbooking candidates.

Verified by: Synthetic history: overall 30.0%, Monday 50.0% flagged, Tuesday 0%.

## Steps

1. Export 3-6 months of appointment history without patient identifiers.
2. Run `python3 code/noshow.py history.csv --flag 0.25`.
3. Pilot overbooking or extra reminders only in flagged slots; re-measure after a month.

## Edge cases

- Small samples (< 20 visits in a cell) are marked low-n and never flagged.

## Don'ts

- Never put real patient data in fixtures, prompts, logs or git; fixtures are synthetic.
- Don't include patient identifiers in the export; this needs only time, type and status.
