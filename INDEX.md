<!-- lp:generated:start -->
# Healthcare admin (public packs): pack index

Space `healthcare-admin-public` · category business · visibility public-approved · owner waleed

## healthcare-admin

### appointment-reminder-plan 1.0.0

Plan appointment reminder send times (e.g. 72h and 24h before) that respect quiet hours and skip past times

Goal: A send-plan CSV (appointment, channel, send_at) with reminders at chosen offsets, moved out of quiet hours, skipped if already past, ready for whatever sender the clinic uses. Verified by: Synthetic: reminders at 07:00 move to 08:00 (end of quiet hours, still before the visit); a reminder already in

- path: `appointment-reminder-plan/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/10

### appointment-slot-scheduler 1.0.0

Book appointment requests into clinicians' free slots by priority and list what could not be booked

Goal: A schedule CSV (request, clinician, start, end) that fits requests into availability windows (urgent first, then by request time), with buffer minutes, plus an unbooked list. Verified by: Synthetic fixture: urgent request lands first, a 60-min request that fits no window is reported unbooked.

- path: `appointment-slot-scheduler/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/11

### claims-csv-validate 1.0.0

Pre-check a batch of claim lines for format errors (ICD-10, CPT, NPI check digit, dates, charges) before submission

Goal: A per-line error list for a claims CSV: invalid ICD-10-CM code shape, CPT/HCPCS shape, NPI Luhn check digit, service date in the future or after the claim date, non-positive charge, missing fields. Verified by: Synthetic batch: 1 clean line passes; each of 4 bad lines reports its specific error.

- path: `claims-csv-validate/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 10/10

### deidentify-clinical-text 1.0.0

Redact identifiers (names, dates, phone, email, record numbers, addresses, ZIPs) from clinical free text before it is shared or analysed

Goal: A redacted copy of free text with HIPAA Safe Harbor style identifiers replaced by tags ([NAME], [DATE], [PHONE], [EMAIL], [MRN], [ZIP3]) and a count per type; dates reduced to year. Verified by: Synthetic note: every planted identifier is replaced, clinical content (medications, vitals) is untouched

- path: `deidentify-clinical-text/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/10

### intake-form-normalize 1.0.0

Turn a filled patient intake form (text export) into clean JSON with required fields checked and values normalised

Goal: A JSON record from a key: value intake form export with normalised DOB (ISO), phone (E.164-ish digits), allergies/medications lists, and a list of missing required fields. Verified by: Synthetic form: DOB 03/04/1980 -> 1980-03-04, 'NKDA' -> [], missing insurance_id reported.

- path: `intake-form-normalize/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 10/10

### no-show-report 1.0.0

Measure appointment no-show rates by weekday, hour band and visit type and suggest where to overbook

Goal: A no-show rate table (overall, by weekday, by hour band, by visit type) from appointment history, with the slots whose rate is above a threshold flagged as overbooking candidates. Verified by: Synthetic history: overall 30.0%, Monday 50.0% flagged, Tuesday 0%.

- path: `no-show-report/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 10/10
<!-- lp:generated:end -->
