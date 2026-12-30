# Testing and troubleshooting

The following results come from existing project reports cross-checked against selected Python source. The private tests were not rerun for this portfolio. The public tests exercise a separate teaching example.

## 1. Where does a time interval end?

**Risk:** An observation in an unfinished interval could appear complete because the cache itself is new.

**Investigation:** The fixture builder includes a current-window observation, a malformed timestamp and missing inputs. The validator checks exclusion diagnostics. The consumer also checks row boundaries against the last completed interval.

**Recorded outcome:** The cache validation report records zero fixture failures. Completed intervals were retained, incomplete ones excluded and malformed timestamps reported. Separate expiry cases accepted the instant one second before expiry and rejected both the deadline itself and one second later.

**Takeaway:** Test both sides of a boundary and the boundary itself. An inclusive comparison could pass both neighbouring cases and still be wrong.

## 2. Why did the checks pass while readiness failed?

**Symptom:** The readiness report showed successful safety checks but no permission to proceed.

**Investigation:** The validator calculates the safety result separately and explicitly sets readiness to false. The dry-run report records 34 blocked entries and zero that would execute. Its protected-file comparison reported no change.

**Conclusion:** This was an expected refusal, not evidence of a broken run. The comparison covers the named protected files only. It does not demonstrate that execution works or that nothing anywhere was written.

## 3. Can an earlier verification resolve a later discrepancy?

**Problem:** An earlier positive result looked relevant to a historical data discrepancy.

**Diagnostic step:** Compare the target of the earlier check with the point under investigation. The provenance review found that they referred to different historical points.

**Disposition:** Unresolved in the reviewed evidence. Preserve the earlier result within its original scope. Require evidence for the exact target before treating the discrepancy as resolved.

## Reproduce the teaching example

Run `python3 -B -m unittest -v test_demo`. The tests pin the three expiry cases, exercise incomplete and malformed intervals, and reject future creation times. They cannot certify the private pipeline.
