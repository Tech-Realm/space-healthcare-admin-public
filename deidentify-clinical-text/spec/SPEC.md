# Redact identifiers (names, dates, phone, email, record numbers, addresses, ZIPs) from clinical free text before it is shared or analysed

## Goal

A redacted copy of free text with HIPAA Safe Harbor style identifiers replaced by tags ([NAME], [DATE], [PHONE], [EMAIL], [MRN], [ZIP3]) and a count per type; dates reduced to year.

Verified by: Synthetic note: every planted identifier is replaced, clinical content (medications, vitals) is untouched.

## Steps

1. Run `python3 code/deid.py note.txt --names names.txt > note.redacted.txt`.
2. Review the redacted text by eye; add missed names to names.txt and re-run.
3. Only share data that passed human review, under the organisation's policy (BAA/DUA).

## Edge cases

- Names without a title or not in the names list can be missed; use the names list from the record's demographics.
- Ages over 89 must be grouped as 90+ (done).
- ZIP codes keep 3 digits; Safe Harbor requires 000 for sparsely populated ZIP3s, check the census list.

## Don'ts

- Never put real patient data in fixtures, prompts, logs or git; fixtures are synthetic.
- Don't call rule-based output 'de-identified' for compliance without expert determination or full Safe Harbor review.
- Don't send identifiable text to any cloud API to redact it.
