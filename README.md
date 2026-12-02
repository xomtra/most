# MOST – Measured Oversight with Structured Traceability

**A methodology for AI-assisted development where people decide and AI prepares.**

> Status of this README: version 1.5.0, **ACCEPTED** by the owner on 2026-12-02. Versions are numbered MAJOR.MINOR.PATCH (section 14.1). Czech version: `README.cs.md`.

MOST is a practical methodology for software development in which AI (Claude) writes most of the code, tests and documentation, and a single product owner or a small team makes the decisions. It covers roles, GitHub and CI setup, the PR cycle, independent review, security, migrations, releases, templates and checklists. It grew out of practice on one real open-source project and repeated independent review.

## Who it is for
- A single owner or a small team, AI agents writing most changes, a repository on GitHub (ideally public), CI in GitHub Actions.
- Products where security, upgrades and honest communication matter (self-hosted software, data platforms, user tools).
- Less suitable for large teams with their own process and human reviewers, for one-off prototypes and for projects without versioned data.

## Getting started
1. Read the introduction, the glossary, section 1 (principles) and 5.6 (minimal mode).
2. Paste the text of section 17.1 into the project instructions (filled-in example: `examples/project-instructions-example.md`) and work through the Day 0 checklist (section 16.1, first part).
3. Create an adoption record (section 14.1) covering only the scope of minimal mode: the default status of the rules is "applies"; record the mechanisms due by Gate β as "manual" or "planned with a date".
4. Pin the version: record in the project instructions the number and tag of the version the project follows (section 14.2). Take a newer version only after a gap analysis and with the owner's consent.

**For existing users (up to 1.4, without a pin):** your pinned version is the last version you have an adoption record for. Record it in your instructions before you start reading the text from `main` (section 14.2). Every version can be found by its `vX.Y.Z` tag.

## Files
| File | Contents |
|---|---|
| `metodika-ai-assisted-vyvoje-v1.5.md` | Czech version (the text for AI context) |
| `ai-assisted-development-methodology-v1.5.md` | English version with the same structure |
| `CHANGELOG.md`, `CHANGELOG.en.md` | history of changes in earlier versions |
| `archive/` | earlier versions, unchanged |
| `examples/` | illustrative examples of filled-in templates (not part of the methodology text) |

The scripts and checks the text names are not included; the text describes the behaviour they must have.

## Licence
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may share and adapt the text, including for commercial purposes, as long as you credit the author, link to the licence and indicate changes. Author: Miroslav Dvořák. The text was written in collaboration with AI (Claude); it is provided without warranty and does not replace a security audit. Source and feedback: [github.com/xomtra/most](https://github.com/xomtra/most) (Issues).

---

## SWOT: where the methodology is strong and where it is weak

**What it rests on:** one project (an open-source data platform, two public repositories), 2026-11-22 to 2026-12-01: 238 merged PRs (185 product, 53 website), 23 product releases; methodology versions 1.0–1.4. Counts are from the GitHub API as of 2026-12-01. Other evidence comes from project records (PRs, CI runs, decisions, external reviews).

**How it is rated:** type of evidence **M** = measured (a run, a count from the API), **D** = documented by a record (repository state, PR, decision), **P** = observation from practice without a record, **O** = estimate or judgement. Impact on the methodology's goal (safe and sustainable development with AI): **H** high, **M** medium, **L** low. Opportunities and threats also have a likelihood (H/M/L). Items in each quadrant are ordered by impact.

**Limitations:** one project, one owner, nine days (2026-11-22 to 2026-12-01), no control group. The author, the reviewer, the tester and most of the external reviewers came from the same model family. The analysis was prepared by the AI that co-wrote the methodology and was assessed by two AI reviewers (one from a different family); their verdicts are input, and the owner decides. Valid for version 1.4.

### Strengths (S)
| # | Strength | Evidence | Impact |
|---|---|---|---|
| S1 | **Humans decide, AI prepares.** ADRs, the owner's explicit "yes", an AI verdict is not approval; irreversible steps only on direct instruction. | D: no ADR or methodology change was accepted without the owner's explicit "yes"; external reviews saying "accept" were not adopted early. (Does not cover minor decisions inside threads – see W2 and the anti-patterns.) | H |
| S2 | **Layered independent checks:** AI review by a different session from a script on the base branch, negative tests by a third session with a mutation check, the owner's checklist on `security` PRs. | M: one set of independent tests (350+ tests) caught all 18 inserted mutations and found 7 gaps – but the mutations were inserted by the test author, so this is not an independent measurement; D: the end-of-phase security review before the beta found nothing of high severity | H |
| S3 | **Upgrades and data handled from the first line of persistent data:** migrations with schema versioning, changelog as fragments. | D: migrations with schema versioning from the start; M: the N-1 → N upgrade test has run in CI since roughly the 10th release (it came late, which led to the "from the first release" rule) | M |
| S4 | **The methodology learns from real failures:** anti-patterns and rules with a documented trigger, the 14.1 change procedure with external review. | D: every item in a version's changes has a documented reason from practice | M |
| S5 | **Concreteness:** templates (ADR, PR, checklists, review and test briefs), checklists, metrics. | O: a new thread can start without inventing its own process | M |
| S6 | **Measurable gates with pre-registration.** | D: the quality gate measurement failed twice; every change of method went through an ADR with external review, and a deviation in one cell only with the owner's explicit consent | M |
| S7 | **Source of truth in files.** | D: after a document was lost when a chat was deleted, the loss did not recur within 3 days (a short window) | L |

### Weaknesses (W)
| # | Weakness | Evidence | Impact |
|---|---|---|---|
| W1 | **A rule without a mechanism.** The text runs ahead of implementation. | D: two days after 1.3, none of its mechanisms ran in the project (round budget, acknowledged risk, migration check, xfail lint); P: colliding migration numbers and manual merges over a red review followed. Version 1.4 aims to prevent this with the adoption record (W8). | H |
| W2 | **Load and a single point of failure: the owner.** Decisions, merges, checklists and reviews all go through one person; there is no stand-in. Version 1.4 adds three recurring duties (adoption record, backlog review, checklist part B). | P: decisions pile up into short windows; the owner's time is not measured | H |
| W3 | **Correlated errors of one model family** (author, reviewer, tester, most external reviews), review by a cheap model. | O: the methodology lists this as a risk; measuring a second model is in progress | H |
| W4 | **Priorities and release pace are not held.** | M: 81 of the 185 merged product PRs have a label (the other 104 predate labels); of those, `security` 39, `infra` 17, `analyzy` (the project's analytics label) 15, `gate-beta` 14 (labels may overlap). PRs on analytics and the gate make up at most ~36 % of labelled PRs, below the ≥ 60 % target; without labels on older PRs this cannot be generalised. Releases: 23 in 8 days (2026-11-23 to 11-30), and 2 minor releases in 2 days even after the release train was introduced | H |
| W5 | **AI review noise and cost.** | M: 8 and 10 review runs on two `security` PRs; on another PR a red review on 9 commits in a row because of an exception the owner had accepted | M |
| W6 | **Size and pace of methodology changes:** ~680 lines (Czech), 5 versions in 4 days; it is hard for readers to see what applies. | M | M |
| W7 | **A narrow evidence base:** one project, nine days, before the beta, no control group; PR and release counts measure activity, not quality. | D | M |
| W8 | **The 1.4 mechanisms are only procedural so far** (adoption record, number reservations, review rounds, evidence for an accepted risk); their effect will show only in the section 15 metrics. | O | M |
| W9 | **Platform ties** (Claude project, containers, connector, GitHub rulesets, Cloudflare); moving elsewhere needs adjustments. | D: several rules deal with the behaviour of a specific platform | M |

### Opportunities (O)
| # | Opportunity | Likelihood | Impact |
|---|---|---|---|
| O1 | **Automating adoption and metrics:** CI checks that report the status of rules and compute the section 15 metrics. Removes W1, reduces W2. | H | H |
| O2 | **A second model from a different family** as reviewer and external reviewer. Reduces W3 and W5. | M | H |
| O3 | **Publication (CC BY 4.0) and feedback** from other projects widen the evidence base (W7). | M | M |
| O4 | **New platform features:** merge queues, identity federation, better write APIs for agents. | M | M |
| O5 | **A light profile** (minimal mode and the core that cannot be switched off) lowers the barrier to entry (W6). | M | M |

### Threats (T)
| # | Threat | Likelihood | Impact |
|---|---|---|---|
| T1 | **Process theatre:** form (labels, checklists, ADRs) without real control, a false sense of security. | M | H |
| T2 | **Owner fatigue:** approving "blind", putting off checklists, switching checks off. | M | H |
| T3 | **Attack on the AI pipeline:** prompt injection from public issues, PRs and comments read by agents with write access; the bot account and the review key as targets. | M | H |
| T4 | **Leak of internal details** when project artefacts are published. | M | H |
| T5 | **A single model provider and platform:** a change in price, availability, model or rulesets breaks mechanisms or the budget. | M | M |
| T6 | **Misuse without context:** adopting the whole methodology at once without minimal mode overwhelms a new project. | M | M |
| T7 | **Model pace outruns verification:** pressure to release faster than gates and reviews can keep up. | M | M |
| T8 | **Legal uncertainty** about authorship and licensing of AI-generated text and code; provider terms. | L | M |

### Evaluation (TOWS) and what follows
| Strategy | Measure | Where in the methodology |
|---|---|---|
| **SO** | Publish together with our own adoption record as an example, openly including that most mechanisms are still "manual"; add a second model to the independent checks once measurement shows the benefit. | 14.1, 6.4, 6.5 |
| **WO** | Every rule with "Enforcement" gets a check or a metric in CI; a light profile for new projects. | 14.1, 15, 5.6 |
| **ST** | Irreversible steps, `security` and the core that cannot be switched off stay with the owner even under pressure on pace; public content only as data, not instructions. | 1, 2, 6.4, 8, 14.1 |
| **WT** | Watch the owner's load (deciding only on ADRs, merges and the monthly selection, a round budget, measuring review time); a pre-publication check with no internal details. | 5.6, 5.3, 6.4, 12 |

**Conclusion:** the methodology is strongest in governing decisions and in independent checks (S1, S2): that is where it has documented results. It is weakest in turning text into mechanisms, in keeping its own priorities and in the load on a single owner (W1, W2, W4). Version 1.4 answers this only procedurally and itself adds to the owner's load. The biggest uncertainty is whether the adoption record and the round budget will actually reduce W1 and W2, and whether the results hold beyond one project and one model family (W3, W7). Recommended use: start with minimal mode, adopt chapter by chapter with an adoption record, and track the section 15 metrics.
