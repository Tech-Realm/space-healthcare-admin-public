# Book appointment requests into clinicians' free slots by priority and list what could not be booked

## Goal

A schedule CSV (request, clinician, start, end) that fits requests into availability windows (urgent first, then by request time), with buffer minutes, plus an unbooked list.

Verified by: Synthetic fixture: urgent request lands first, a 60-min request that fits no window is reported unbooked.

## Steps

1. Export availability and the request queue (synthetic or from your PM system, kept local).
2. Run `python3 code/schedule.py availability.csv requests.csv --buffer 5`.
3. Confirm bookings in the practice-management system; contact unbooked patients.

## Edge cases

- Requests tied to a clinician are only placed with that clinician.
- Windows shorter than the visit + buffer are skipped.

## Don'ts

- Never put real patient data in fixtures, prompts, logs or git; fixtures are synthetic.
- Don't send confirmations automatically from this output; the PM system is the source of truth.
