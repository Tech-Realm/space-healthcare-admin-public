# Turn a filled patient intake form (text export) into clean JSON with required fields checked and values normalised

## Goal

A JSON record from a key: value intake form export with normalised DOB (ISO), phone (E.164-ish digits), allergies/medications lists, and a list of missing required fields.

Verified by: Synthetic form: DOB 03/04/1980 -> 1980-03-04, 'NKDA' -> [], missing insurance_id reported.

## Steps

1. Export the form to text (`pdftotext -layout form.pdf form.txt`).
2. Run `python3 code/intake.py form.txt > record.json`.
3. Fix missing fields with the patient; import the JSON into the PM/EHR by its own import route.

## Edge cases

- US date order (MM/DD/YYYY) is assumed; pass --dmy for DD/MM/YYYY forms.
- Unknown keys are kept under 'other'.

## Don'ts

- Never put real patient data in fixtures, prompts, logs or git; fixtures are synthetic.
- Don't guess missing values; report them.
