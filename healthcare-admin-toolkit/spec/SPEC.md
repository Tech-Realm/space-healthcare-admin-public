# healthcare-admin-toolkit

**Saves:** Looking for and vetting 4 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine healthcare admin jobs an agent otherwise rewrites each time.

This pack merges 4 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `appointment-reminder-plan` | Plan appointment reminder send times (e.g. 72h and 24h before) that respect quiet hours and skip past times | `tools/appointment-reminder-plan/spec/SPEC.md` |
| `appointment-slot-scheduler` | Book appointment requests into clinicians' free slots by priority and list what could not be booked | `tools/appointment-slot-scheduler/spec/SPEC.md` |
| `intake-form-normalize` | Turn a filled patient intake form (text export) into clean JSON with required fields checked and values normalised | `tools/intake-form-normalize/spec/SPEC.md` |
| `no-show-report` | Measure appointment no-show rates by weekday, hour band and visit type and suggest where to overbook | `tools/no-show-report/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
