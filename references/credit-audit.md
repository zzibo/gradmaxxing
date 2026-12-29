# Reconcile earned units

Start from two independent records. Do not reconstruct one from the other.

1. Read each transcript term, including recognised admission credits, exchanges and transfers. Preserve the original status and term privately. A year-long course can appear in progress before its final result. Exclude pending, unsuccessful, withdrawn and planned rows from earned units. Resolve repeats and equivalent codes before counting. A transfer without an identified course remains a separate credit record. Flag inferred matches.
2. Expand the dated EduRec Graduation Audit Report. For each course, record its additive allocations and separately note any conditions it satisfies. A split credit can have several parts. A repeated listing in a focus area, residency check or internship checklist adds no units. Keep the published overall earned total as an independent check.
3. Compare every credit key and value, counts by unit size and semester, and the overall totals. Investigate missing or mismatched records even if the grand totals match. Distinguish courses taken, recognised credits and transfer entries.
4. For the future plan, show current and projected gaps separately. Check prerequisites, level minima, focus area primaries, permitted overlaps, compulsory projects, residency, candidature, internships and semester loads. Test whether each claimed UE allocation is supported by a rule, scenario output or written faculty advice. A surplus alone cannot establish a reallocation. Do not add nested requirements to compute a shortfall.

## Optional local check

Run `python3 scripts/check_units.py ledger.json` on normalised records. Use a stable key per distinct earned credit. Consolidate split entries into one audit row. Use separate keys for repeated completions only when independently creditable. Example with synthetic records:

```json
{
  "transcript": [
    {"key":"placement","status":"in_progress","units":8},
    {"key":"placement","status":"passed","units":8},
    {"key":"exchange","status":"transfer","units":4}
  ],
  "audit": [
    {"key":"placement","parts":{"programme":6,"UE":2}},
    {"key":"exchange","parts":{"UE":4}}
  ],
  "audit_total":12
}
```

Also accepted are `admission`, `no_credit` and `planned`. Without Python perform the same checks manually. The helper verifies arithmetic and supplied matches only. It cannot verify a guessed identity, missing source records, category eligibility or graduation.
