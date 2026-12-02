# Current implementation first

## Source selection

OTC/OBC/OPC/OFR come from the current runtime catalogue. OLR comes from the current catalogue-rules profile. OVR comes from the Memory report validator. OUCC follows the schema accepting the current UI catalogue's local component identities. OSR follows the application-package schema, including required execution profiles. Exact origins and hashes are in [source-selection.json](source-selection.json).

Other current copies differ: Memory OBC admission allows legacy identities; agent context uses qualified identifiers for some families; older Memory-side OSR resources do not require the application's execution profile. Identical 0.1.0 labels do not make these copies interchangeable. The candidate documents selected roles and does not modify or claim to unify installed systems.

## OVR: retain the working string representation

Current Memory produces and stores `run.rulesets` as strings. Its existing report-store test exercises saving, exact retrieval, repeated-save identity, summary mismatch rejection, conflicting runId rejection, missing-check rejection, extra-field rejection and preserved record count. That behavior is the candidate's basis.

GitHub's historical 0.1.0 schema requires `{rulesetId, version}` objects, but its own `valid-report.json` uses strings and fails that schema. The website and Memory schema accept strings. This candidate preserves strings; it does not introduce the object migration discussed earlier.

The 0.2.0 schema retains current marker constraints and accepts the actual report fixtures without rewriting their `ovr` value. Do not infer an exact ruleset version from a string or relabel an archived report. Exact evaluator/ruleset provenance requires independent evidence.

Summary counts describe included issues. For paged reports, distinguish page counts from total counts. Memory's deterministic runId and target update timestamp do not prove a fresh execution. Zero errors is not proof that tests ran.

## OFR envelope

The current runtime directly reads `obj["ofr"]["operations"]`; the Memory function reader expects that envelope too. The old schema admitted `{}` because it did not require `ofr`. This candidate adds that root requirement. Current operation examples still validate; empty or unrelated objects are rejected. Installed validators are unchanged.

## Version and lifecycle

- 0.2.0 is the new specification/schema edition. Artifact versions and admitted wire markers remain separate; do not mechanically renumber project data.
- The public collection is release candidate 0.2.0-rc.2. All eight families are draft. Paths for 0.2.0 stay the same. For a repository-relative 0.1.0 schema path, add the prefix `archive/0.1.0/`. See the [schema archive](../archive/0.1.0/schemas/).
- Every original versioned 0.1.0 file is preserved byte-for-byte. Pin schema hashes when a historical identity has divergent variants.
- Active discovery has eight families. Explicit historical discovery retains the earlier twenty.
- Removing OCC from discovery does not remove it from installed agent bootstrap/context resources. Those consumers require a separate migration before claiming independence from OCC.

## Adopting the candidate

Review the source selection and verify required consumers before changing their pinned editions. Historical URLs and edition dates are in the archive. The standards MCP needs exact-version lookup; these repository changes do not deploy that fix. Memory's schema pins require their own reviewed update.
