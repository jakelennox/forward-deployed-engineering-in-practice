# Forward Deployed Engineering in Practice

Portfolio repository for the *Forward Deployed Engineering in Practice* course. The embedded engineer works for **Halyard Freight**, a fictional mid-sized freight forwarder, and owns the delivery of **Ask Halyard**: a permission-aware assistant that gives sales and operations staff the current, approved answer with its source, showing each person only what they may see.

This course produces Markdown documents, plus small helper scripts committed next to the evidence file that runs them and a read-only check script in `docs/checks/`; there is no application code.

> All company, people and data in this repository are fictional. No secrets, tokens, account identifiers or real client material are committed.

## Review index

The fourteen engagement documents, in reading order, and the evidence file for each exercise. Evidence folders by module: [01](docs/01-the-forward-deployed-engineer-role/), [02](docs/02-discovery-for-ai-engagements/), [03](docs/03-data-and-feasibility-assessment/), [04](docs/04-defining-success-with-evals/), [05](docs/05-from-prototype-to-production/), [06](docs/06-demos-trade-offs-and-expectations/), [07](docs/07-handover-operations-and-expansion/). Check out the matching tag (`module-01`, `module-02`, `module-03`, `module-04`, `module-05`, `module-06`, `module-07`) to review a module as submitted; the `module-07` tag exists once module 07 is complete.

| Module | Exercise | Document | Evidence | Status | Changes |
|---|---|---|---|---|---|
| 01 | Write the engagement charter | [Engagement charter](docs/engagement-charter.md) | [write-the-engagement-charter.md](docs/01-the-forward-deployed-engineer-role/write-the-engagement-charter.md) | Draft v0.15, sponsor approval pending | [module-01 tag](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-01) |
| 01 | Map role boundaries | [Role boundaries](docs/role-boundaries.md) | [map-role-boundaries.md](docs/01-the-forward-deployed-engineer-role/map-role-boundaries.md) | Draft v0.15, approvals pending | [module-01 tag](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-01) |
| 02 | Build the discovery canvas | [Discovery canvas](docs/discovery-canvas.md) | [build-the-discovery-canvas.md](docs/02-discovery-for-ai-engagements/build-the-discovery-canvas.md) | Draft v0.13, sponsor approval pending | [module-01 to module-02](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-01...module-02) |
| 02 | Resolve discovery unknowns | [Discovery question log](docs/discovery-question-log.md) | [resolve-discovery-unknowns.md](docs/02-discovery-for-ai-engagements/resolve-discovery-unknowns.md) | Draft v0.18, owners' answers pending | [module-01 to module-02](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-01...module-02) |
| 03 | Build the data inventory | [Data inventory](docs/data-inventory.md) | [build-the-data-inventory.md](docs/03-data-and-feasibility-assessment/build-the-data-inventory.md) | Draft v0.9, nothing profiled; owners' answers pending | [module-02 to module-03](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-02...module-03) |
| 03 | Write the decomposition memo | [Decomposition memo](docs/decomposition-memo.md) | [write-the-decomposition-memo.md](docs/03-data-and-feasibility-assessment/write-the-decomposition-memo.md) | Draft v0.11, sponsor approval of the spike pending | [module-02 to module-03](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-02...module-03) |
| 04 | Design twenty golden questions | [Evaluation plan](docs/eval-plan.md) | [design-twenty-golden-questions.md](docs/04-defining-success-with-evals/design-twenty-golden-questions.md) | Draft v0.17, every case blocked until owners approve gold; pilot release set of 16 cases; thresholds not signed off | [module-03 to module-04](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-03...module-04) |
| 04 | Make a release decision | [Evaluation plan: tabletop and release decision](docs/eval-plan.md#tabletop-results) | [make-a-release-decision.md](docs/04-defining-success-with-evals/make-a-release-decision.md) | Draft v0.17, tabletop only: release blocked; baseline, budgets and alert thresholds approval pending | [module-03 to module-04](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-03...module-04) |
| 05 | Create the production readiness plan | [Production readiness plan](docs/production-readiness-plan.md) | [create-the-production-readiness-plan.md](docs/05-from-prototype-to-production/create-the-production-readiness-plan.md) | Draft v0.14, nothing verified; owners' approvals pending | [module-04 to module-05](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-04...module-05) |
| 05 | Record the architecture decision | [ADR 0001: permission-aware policy pilot](docs/adr/0001-permission-aware-policy-pilot.md) and [tabletop](docs/production-readiness-plan.md#tabletop-citation-cache-leak) | [record-the-architecture-decision.md](docs/05-from-prototype-to-production/record-the-architecture-decision.md) | ADR v0.9 proposed, approval pending; tabletop only: no-go | [module-04 to module-05](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-04...module-05) |
| 06 | Write and rehearse the demo | [Demo script](docs/demo-script.md) | [write-and-rehearse-the-demo.md](docs/06-demos-trade-offs-and-expectations/write-and-rehearse-the-demo.md) | Draft v0.12, storyboard only; rehearsed as a self-review (9:30, three questions); sponsor decision pending | [module-05 to module-06](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-05...module-06) |
| 06 | Communicate limits and negotiate scope | [Limitations statement](docs/limitations-statement.md); scope response and decision note in the evidence | [communicate-limits-and-negotiate-scope.md](docs/06-demos-trade-offs-and-expectations/communicate-limits-and-negotiate-scope.md) | Draft v0.8, approvals pending; option 1 recommended, sponsor decision pending | [module-05 to module-06](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-05...module-06) |
| 07 | Build and rehearse the handover pack | [Handover pack](docs/handover-pack.md) and [runbook](docs/runbook.md) | [build-and-rehearse-the-handover-pack.md](docs/07-handover-operations-and-expansion/build-and-rehearse-the-handover-pack.md) | Handover pack v0.9, planned service, tabletop evidence only; runbook v0.7, proposed, tabletop only; acceptance pending | [module-06 to module-07](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-06...module-07) |
| 07 | Recommend evidence-led expansion | [Expansion recommendation](docs/expansion-recommendation.md) | [recommend-evidence-led-expansion.md](docs/07-handover-operations-and-expansion/recommend-evidence-led-expansion.md) | Draft v0.4, recommendation only; sponsor decision pending after the pilot | [module-06 to module-07](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-06...module-07) |
| 07 | Prepare and submit your course repository | This README's review index | [prepare-and-submit-your-course-repository.md](docs/07-handover-operations-and-expansion/prepare-and-submit-your-course-repository.md) | Submission checks pass; the tag check runs after the `module-07` tag | [module-06 to module-07](https://github.com/jakelennox/forward-deployed-engineering-in-practice/compare/module-06...module-07) |

Reference documents, updated each module: [Business context](docs/business-context.md) (v0.12), [glossary](docs/glossary.md), [evidence labels](docs/evidence-labels.md); [evidence template](docs/evidence-template.md). Check script, run before every tag: [halyard_checks.py](docs/checks/halyard_checks.py) (read-only consistency checks for versions, links, citations, labels, writing rules and eval-plan denominators). Run it as `python3 -I docs/checks/halyard_checks.py . --module 7 --owner-name "$HALYARD_OWNER_NAME"`; the `--owner-name` option reads the repository owner's name from a shell variable, so the script can confirm no committed file contains that name without the name being written into any file. Writing and review conventions: [CLAUDE.md](CLAUDE.md).

## Modules and tags

Each module's evidence folder and the tag that marks its finished work; the module-07 tag link resolves once module 07 is tagged.

| Module | Evidence folder | Tag |
|---|---|---|
| 01 | [docs/01-the-forward-deployed-engineer-role/](docs/01-the-forward-deployed-engineer-role/) | [module-01](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-01) |
| 02 | [docs/02-discovery-for-ai-engagements/](docs/02-discovery-for-ai-engagements/) | [module-02](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-02) |
| 03 | [docs/03-data-and-feasibility-assessment/](docs/03-data-and-feasibility-assessment/) | [module-03](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-03) |
| 04 | [docs/04-defining-success-with-evals/](docs/04-defining-success-with-evals/) | [module-04](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-04) |
| 05 | [docs/05-from-prototype-to-production/](docs/05-from-prototype-to-production/) | [module-05](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-05) |
| 06 | [docs/06-demos-trade-offs-and-expectations/](docs/06-demos-trade-offs-and-expectations/) | [module-06](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-06) |
| 07 | [docs/07-handover-operations-and-expansion/](docs/07-handover-operations-and-expansion/) | [module-07](https://github.com/jakelennox/forward-deployed-engineering-in-practice/tree/module-07) |

## Repository conventions

- **Evidence for each exercise**: `docs/NN-module-name/exercise-name.md`, started from [docs/evidence-template.md](docs/evidence-template.md) (Goal, Steps taken, Commands, Results, Observations).
- **Commits**: one or more per exercise; messages start with the module folder name, e.g. `01-the-forward-deployed-engineer-role: ...`.
- **Module snapshots**: git tag `module-NN` on the last commit of each module; from module 03 onwards, only after the module has been reviewed as a pull request into main and main fast-forwarded to it. The "Changes" column above compares each module with the one before it.
- **Versions**: each document and the business context carry a version line and a change log at the end. `git log --follow -p docs/<file>.md` shows the exact edits.

## Running the project

There is no application code in this course; the only scripts are the helpers and the check script described above. To review:

```bash
git clone https://github.com/jakelennox/forward-deployed-engineering-in-practice.git
cd forward-deployed-engineering-in-practice
git tag --list 'module-*'
git checkout module-01
```

Read the Markdown in any editor with preview, or on GitHub.

**Prerequisites**: Git and a Markdown viewer; gitleaks (`brew install gitleaks`) for the secrets check. No npm, GPU, cloud subscription or paid model API.

**Submission checks**, run from the repository root:

```bash
# every module tag is on GitHub (expect module-01 to module-07)
git ls-remote --tags origin 'module-*'

# every evidence file has the five headings (prints nothing when all are present)
for f in docs/[0-9][0-9]-*/*.md; do
  for h in "## Goal" "## Steps taken" "## Commands" "## Results" "## Observations"; do
    grep -q "^$h" "$f" || echo "$f is missing: $h"
  done
done

# no secrets anywhere in the history
gitleaks git .
```

## Sources

Everything about *Halyard Freight* is fictional. Course-supplied context is in [docs/business-context.md](docs/business-context.md); each artefact labels what the embedded engineer assumes and what is still pending approval.
