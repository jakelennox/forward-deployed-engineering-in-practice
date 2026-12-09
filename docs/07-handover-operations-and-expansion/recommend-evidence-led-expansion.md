# Recommend evidence-led expansion

## Goal
Compare candidate slices for the work after the first policy pilot, assuming no new access approvals, and recommend one with a hypothesis, source owner, timebox, acceptance gates and stop rule. Then index the fourteen engagement documents in the README and audit them from a fresh clone for contradictions in the first slice, the owners, the four thresholds and what is still pending approval.

## Steps taken
1. Created the [expansion recommendation](../expansion-recommendation.md) from the course's comparison starter: the four course candidates plus shipment changes, each judged on user value, evidence readiness, permission complexity, operating cost and reversibility.
2. Recommended more approved ops policies, with the hypothesis, source owner, timebox, acceptance gates, file-level access check, security line and stop rule, and linked the recommendation to the original user problem and the pilot's current blockers.
3. Added the expansion recommendation to the README review index, so the index links all fourteen documents, and added a link to each module's evidence folder.
4. Linked the recommendation from the [handover pack](../handover-pack.md#linked-artefacts) (v0.2).
5. The fresh-clone audit follows this commit, once the branch is pushed (see [Audit](#audit)).

## Commands
~~~bash
grep -c '^| ' docs/expansion-recommendation.md
grep -c 'expansion-recommendation' README.md docs/handover-pack.md
export HALYARD_OWNER_NAME="$(git config user.name)"
python3 -I docs/checks/halyard_checks.py . --module 7 --owner-name "$HALYARD_OWNER_NAME"
for f in docs/[0-9][0-9]-*/*.md; do
  for h in "## Goal" "## Steps taken" "## Commands" "## Results" "## Observations"; do
    grep -q "^$h" "$f" || echo "$f is missing: $h"
  done
done
gitleaks git --redact -v .
gitleaks dir --redact .
~~~

## Results
Taken from expansion recommendation v0.1, handover pack v0.2 and the README review index.

### Done When items this exercise covers
- **docs/expansion-recommendation.md compares at least three slices and recommends one with a stop rule**: five slices in [Comparison](../expansion-recommendation.md#comparison); the stop rule is in [Recommendation](../expansion-recommendation.md#recommendation).
- **README.md links every document and every module folder and tag**: the review index links the fourteen documents and the seven evidence folders; the module-07 tag link resolves only after the tag.

### Recommendation
- **Rejected**: rate-card lookup, read-only CRM tools and ticket summarisation each need an access approval the files do not have (question log rows [6](../discovery-question-log.md#row-6), [7](../discovery-question-log.md#row-7), [15](../discovery-question-log.md#row-15) and [16](../discovery-question-log.md#row-16)), so the course's "Assume no new access approvals" rules them out for now.
- **Not a candidate**: shipment changes, a separate high-risk workflow ([row 14](../discovery-question-log.md#row-14)).
- **Recommended**: more approved ops policies, owned by the ops lead as source authority with one named owner per policy ([row 2](../discovery-question-log.md#row-2)), gated by the pilot's four thresholds and both blocking checks, with new cases proposed for GS-0.3.

### Audit
Pending. The embedded engineer clones the pushed branch into an empty directory, reads the fourteen documents in order and checks the first slice, the owners, the four thresholds and what is pending approval. This section will list each contradiction found and how it was resolved.

## Observations
- **Result that would withdraw the recommendation**: the first pilot shows no improvement in matched-task outcomes against the baseline, or records any leak, superseded version cited as current or outage reported as "no relevant document". Either result means the pilot's own design is in question, so the team investigates or stops before adding sources.
- **Comparison criteria without numbers**: no candidate has measured user value, because the baseline has not been taken ([row 10](../discovery-question-log.md#row-10)). User value is therefore labelled Assumption or Interview claim, and the verdicts rest on evidence readiness and permissions.
