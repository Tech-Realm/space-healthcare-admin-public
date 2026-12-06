<!-- lp:generated:start -->
# Healthcare admin (public packs): pack index

Space `healthcare-admin-public` · category business · visibility public-approved · owner waleed

## business

### healthcare-admin-toolkit 1.0.0

4 small healthcare admin tools in one pack, each with its own spec, fixture and check: appointment-reminder-plan, appointment-slot-scheduler, intake-form-normalize, no-show-report.

Goal: Pick the tool for the job, read its own spec, run it from its folder.

- path: `healthcare-admin-toolkit/`
- keys: none
- tools: python3
- tested with: claude-fable-5-2
- checks: L1 executed · 4/4 via local · reliability 1/1

## healthcare-admin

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
<!-- lp:generated:end -->
