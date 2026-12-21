# MOST – Measured Oversight with Structured Traceability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24760661.svg)](https://doi.org/10.5281/zenodo.24760661)

**A methodology for AI-assisted development where people decide and AI prepares.**

> Status of this README: version 2.2.1, **ACCEPTED** by the owner on 2026-12-21 (tag `v2.2.1`). Versions are numbered MAJOR.MINOR.PATCH (section 14.1). Czech version: `README.cs.md`.
>
> The SWOT reflects the state as of 2026-12-17: it assesses practice from a project on version 1.6.0 and the 2.0.0 text (section 18) as written. The 2.1.0 and 2.2.0 changes (section 18 of each version) do not alter the ratings, because their effect has not been documented in practice yet. Version 2.1.0 bears on W2 (new duties for the methodology's owner: selecting proposals, approving their exact wording, the private channel), W6 (the rule balance and the soft size budget in section 14.1), W7 and O3 (a feedback channel: the improvement loop in section 14.5, issue templates and `SECURITY.md`; as of 2026-12-21 the repository has 18 issues, all labelled `podnet` and opened by the project's bot account, none from outside), and T3 and T4 (issue content is untrusted input; conditions for publishing a proposal). Version 2.2.0 bears on S1 (mandatory PR approval always applies, section 3.2), T3 (the agent's remote access to the owner's machine only from an environment where the agent cannot reach the owner's credentials or signing key, section 3.5) and W6 (the clean-up review removed 12 restatements; the Czech text has 27,046 words and 1,130 lines, against 27,026 and 1,141 in 2.1.0 and 24,696 and 1,062 in 2.0.0).

The MOST methodology is a practical approach to software development in which AI (Claude) writes most of the code, tests and documentation, and a single product owner or a small team makes the decisions. It covers roles, GitHub and CI setup, the PR cycle, independent review, security, migrations, releases, templates and checklists. From version 2.0.0 it has a general core that applies to every project, and profiles P1–P5 with rules only for a product with a particular property: installed at the user's site, analytical output, user sign-in, a public website, a public project (section 4.7). From version 2.1.0, projects record friction with the methodology and send proposals for changes back to this repository (the improvement loop, section 14.5; see Feedback and security). It grew out of practice on one real open-source project and repeated independent review.

## Who it is for
- A single owner or a small team, AI agents writing most changes under a separate bot account (section 3.1), a repository on GitHub (ideally public), CI in GitHub Actions.
- Products where security, upgrades and honest communication matter (self-hosted software, data platforms, user tools). Thanks to the profiles, from version 2.0.0 it can also be used for other types of product (for example SaaS, a library, a CLI); there is no practice with them yet.
- Less suitable for large teams with their own process and human reviewers, for one-off prototypes and for projects without versioned data.

## Getting started
1. Read the introduction, the glossary, section 1 (principles) and 5.6 (minimal mode).
2. Paste the text of section 17.1 into the project instructions and work through the Day 0 checklist (section 16.1, first part).
3. Create an adoption record (section 14.1) covering only the scope of minimal mode: the default status of the rules is "applies"; record the mechanisms due by Gate β as "manual" or "planned with a date". For each profile, state "applies" or "does not apply, because the product does not have the property" (section 4.7). The improvement loop (section 14.5) may be marked "not adopted" with a reason; the conditions for publishing a proposal (section 14.1) apply regardless.
4. Pin the version: record in the project instructions the number and tag of the version the project follows (section 14.2). The current version is 2.2.1 (tag `v2.2.1`). Take a newer version only after a gap analysis and with the owner's consent.

**For existing users (up to 1.4, without a pin):** your pinned version is the last version you have an adoption record for. Record it in your instructions before you start reading the text from `main` (section 14.2). Every version can be found by its `vX.Y.Z` tag. Moving from the 1.x series to the 2.x series is MAJOR: the adoption record states the profiles that apply and converts the statuses as described in section 18 of version 2.0.0 (`archive/`, the "Conversion" paragraph). Moves within the 2.x series (2.0.0 → 2.1.0 → 2.2.0) are MINOR: the adoption record covers only the items in the "Conversion" paragraph of section 18 of each skipped version (earlier versions in `archive/`); the gap analysis covers section 18 of every skipped version (section 14.2). When moving to 2.2.0, a project with a bot but without mandatory approval turns that approval on as a ruleset migration (section 3.2), and uses the agent's remote access to the owner's machine only after checking that the agent cannot reach the owner's credentials or signing key (section 3.5).

**Warning for the 2.1 series** (section 14.2): 3.5 allowed the agent's remote access to the owner's machine, including for signing, without separating the owner's credentials and signing key; fixed in 2.2.0 (see `CHANGELOG.en.md`).

## Files
| File | Contents |
|---|---|
| `metodika-ai-assisted-vyvoje-v2.2.md` | Czech version (the text for AI context) |
| `ai-assisted-development-methodology-v2.2.md` | English version with the same structure |
| `CHANGELOG.md`, `CHANGELOG.en.md` | history of changes in earlier versions |
| `archive/` | earlier versions, unchanged (Czech 1.0–2.1, English 1.1–2.1) |
| `LICENSE` | CC BY 4.0 licence |
| `CITATION.cff` | citation data for the methodology |
| `SECURITY.md` | private reports: rule flaws with a security impact and proposals that should not be public |
| `.github/ISSUE_TEMPLATE/` | issue templates: methodology change proposal, text error |
| `scripts/check_profiles.py` | check of the profile tags `[P1]`–`[P5]` in the Czech and English texts against the list in section 4.7 |
| `tests/` | negative tests of the tag check |
| `.github/workflows/profiles.yml` | workflow that runs the tag check and its tests on every PR |

The scripts and checks the methodology text names are not in the repository; the text describes the behaviour they must have. The tag check is infrastructure of the methodology repository, not part of the methodology.

## Licence
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may share and adapt the text, including for commercial purposes, as long as you credit the author, link to the licence and indicate changes. Author: Miroslav Dvořák. The text was written in collaboration with AI (Claude); it is provided without warranty and does not replace a security audit. Source: [github.com/xomtra/most](https://github.com/xomtra/most).

## Feedback and security
- **Proposals to change the methodology** from projects that use the MOST methodology (external ones included): an issue with the "Methodology change proposal" template (record format in section 17.15, procedure in section 14.5). The repository is public and the issue author's account is visible; nothing internal belongs here.
- **Privately** (a rule flaw with a security impact, a proposal with a hidden source): email info@xomtra.com as set out in [`SECURITY.md`](SECURITY.md). Product vulnerabilities do not belong here.
- Text errors without a rule change: the "Text error" template.

## Citation
Archived on Zenodo: [doi:10.5281/zenodo.24760661](https://doi.org/10.5281/zenodo.24760661) (the DOI for all versions; Zenodo also gives each version its own). DOI of version 2.2.1: [doi:10.5281/zenodo.25487832](https://doi.org/10.5281/zenodo.25487832); version 2.2.0: [doi:10.5281/zenodo.25467688](https://doi.org/10.5281/zenodo.25467688); version 2.1.0: [doi:10.5281/zenodo.25431173](https://doi.org/10.5281/zenodo.25431173). Citation details are in `CITATION.cff`, and GitHub offers them under "Cite this repository". Cite the version your project follows (section 14.2).

---

## SWOT: where the methodology is strong and where it is weak

**What it rests on:** one project (an open-source data platform, three public repositories: product, website and news server), 2026-11-22 to 2026-12-17: 403 merged PRs (306 product, 77 website, 20 news server), 28 product releases (the last on 2026-12-14, the first beta 0.15.0 on 2026-12-11); methodology versions 1.0.0–2.0.0, the project pinned to 1.6.0 since 2026-12-14 and before that on 1.1–1.5 with adoption records. Counts are from the GitHub API as of 2026-12-17 00:45 UTC. Other evidence comes from project records (PRs, CI runs, repository settings, decisions, external reviews).

**How it is rated:** type of evidence **M** = measured (a run, a count from the API), **D** = documented by a record (repository state, PR, decision), **P** = observation from practice without a record, **O** = estimate or judgement. Impact on the methodology's goal (safe and sustainable development with AI): **H** high, **M** medium, **L** low. Opportunities and threats also have a likelihood (H/M/L). Items in each quadrant are ordered by impact.

**Limitations:** one project, one owner, 26 days (2026-11-22 to 12-17), Gate β not formally declared, no control group. The author, the reviewer, the tester and most of the external reviewers came from the same model family. The original analysis (as of 2026-12-01, version 1.4) was prepared by the AI that co-wrote the methodology and was assessed by two AI reviewers (one from a different family). This update (as of 2026-12-17, version 2.0.0) was prepared by the same model family without a new external review; a different session checked it against the project records for factual accuracy. The assessment is input, and the owner decides. The project the assessment draws on is on 1.6.0, so items about the 2.0.0 profiles assess the text, not practice (O).

**Changes from the assessment as of 2026-12-01:** W1 and W8 weakened (the 1.3 and 1.4 mechanisms now run in required checks), new records added to S2, S6 and T3, W4 persists (the share of analytics PRs fell, the release pace calmed down), W2 and W6 strengthened (1.5 added duties and text), new S8 (traceable versions) and W10 (mechanisms are code that fails).

**Changes from the assessment as of 2026-12-02:** W4 strengthened (the share of analytics PRs fell further), W5 and W8 updated with new measurements (review runs, green staging for four releases), W6 adjusted (the text keeps growing, but profiles separate what does not concern a project), W9 and T6 clarified (the subtitle and rules no longer tie the methodology to Cloudflare and one type of product; ratings unchanged, the effect of profiles is not documented yet), O5 partly taken up (the 2.0.0 profiles), S8 updated with a MAJOR version.

### Strengths (S)
| # | Strength | Evidence | Impact |
|---|---|---|---|
| S1 | **Humans decide, AI prepares.** ADRs, the owner's explicit "yes", an AI verdict is not approval; irreversible steps only on direct instruction. | D: no ADR or methodology change was accepted without the owner's explicit "yes"; the project moved to 1.5.0 only after a gap analysis, an external review and the owner's consent, and the owner set the level of both PATCH versions. (Does not cover minor decisions inside threads – see W2 and the anti-patterns.) | H |
| S2 | **Layered independent checks:** AI review by a different session from a script on the base branch, negative tests by a third session with a mutation check, the owner's checklist on `security` PRs, external review by a different model family. | M: one set of independent tests (350+ tests) caught all 18 inserted mutations and found 7 gaps – but the mutations were inserted by the test author, so this is not an independent measurement; D: an independent negative test by another session found a medium-severity bypass of a new required check, fixed before merge; D: the end-of-phase security review before the beta found nothing of high severity; D: the 1.5.0 text went through two rounds of external review by a model from a different family | H |
| S3 | **Upgrades and data handled from the first line of persistent data:** migrations with schema versioning, changelog as fragments. | D: migrations with schema versioning from the start; M: the N-1 → N upgrade test has run in CI since roughly the 10th release (it came late, which led to the "from the first release" rule); D: on `main` it blocks publishing the images, but it is not yet a required PR check | M |
| S4 | **The methodology learns from real failures:** anti-patterns and rules with a documented trigger, the 14.1 change procedure with external review. | D: every item in a version's changes has a documented reason from practice; faults in new mechanisms (W10) are fixed by another PR with tests, not by switching them off | M |
| S5 | **Concreteness:** templates (ADR, PR, checklists, review and test briefs, ADR register, roadmap), checklists, metrics. | D: the project's ADR register and roadmap were rebuilt to the 1.5 templates within one day, and the PR template carries the external review line; O: a new thread can start without inventing its own process | M |
| S6 | **Measurable gates with pre-registration.** | D: the quality gate measurement failed twice and the third run met all conditions; every change of method went through an ADR with external review, and a deviation in one cell only with the owner's explicit consent; the points of the pre-beta gate are closed one by one with a record and the owner's confirmation | M |
| S7 | **Source of truth in files.** | D: after a document was lost when a chat was deleted, the loss did not recur within 4 days (a short window); the state before the rebuild of the register and roadmap stayed archived in files | L |
| S8 | **Traceable methodology versions:** MAJOR.MINOR.PATCH numbering, a signed tag for every version since 1.4.0, the project pinned to a specific version, a profile tag check in the methodology repository's CI. | D: the project reads the methodology from the tag of its pinned version; the move to 1.6.0 went through an adoption record after a gap analysis; the MAJOR 2.0.0 went through a level B review, two level C rounds, copy-editing and a README review by another session, and has a signed tag | M |

### Weaknesses (W)
| # | Weakness | Evidence | Impact |
|---|---|---|---|
| W1 | **A rule without a mechanism.** The text runs ahead of implementation, but the gap has shrunk to days. | D: two days after 1.3 was accepted, none of its mechanisms ran, and colliding migration numbers and manual merges over a red review followed; as of 2026-12-02 all four (round budget, acknowledged risk, migration check, xfail lint) and the evidence for an accepted risk from 1.4 run in required PR checks whose source is GitHub Actions. The 1.5 mechanisms (consistency check, external review levels, roadmap operations) are still manual, or a script run on demand that covers only the first part of the checks | M |
| W2 | **Load and a single point of failure: the owner.** Decisions, merges, checklists, external reviews and tags all go through one person; there is no stand-in for decisions. Versions 1.4 and 1.5 added recurring duties (adoption record, backlog review, checklist part B, roadmap operations with a source, external review levels on ADRs and PRs, handing the external review to a different model family by hand, a signed tag for every version). | D: the owner twice created the tag of one methodology version on the wrong commit before getting it right; a continuity runbook and an offline backup signing key reduce the impact of an outage, not the load; P: decisions pile up into short windows; the owner's time is not measured | H |
| W3 | **Correlated errors of one model family** (author, reviewer, tester, most external reviews), review by a cheap model. | D: external review of the methodology text now also uses a model from a different family; the AI review of all product PRs, `security` included, still uses one cheap model of the same family (a known deviation from 6.5); O: the benefit of a second model for PR review has not been measured yet | H |
| W4 | **Priorities are not held.** | M: since 2026-12-03, 78 product PRs merged, all labelled; `security` 47, `infra` 20, `gate-beta` 8, `analyzy` (the project's analytics label) 6 (labels may overlap). PRs on analytics and the gate make up 17 % (13 of 78), analytics alone 8 %, below the ≥ 60 % target and lower than as of 2026-12-02 (31 %). M: 4 releases in 15 days (0.14.1, 0.15.0-rc.1, 0.15.0, 0.16.0); the release train and the cap of 1 minor per calendar week hold (0.15.0 on a Friday, 0.16.0 on a Monday) | H |
| W5 | **AI review noise and cost.** | M: the AI review workflow ran 1411 times in total, 559 of them since 2026-12-03 (78 merged PRs; the count includes unmerged PRs and repeated events); D: on one PR with an accepted risk, the review attributed the same finding to a different file and class each time; taking over the verdict on approval (6.4 in 2.0.0) is meant to cut repeated runs, its effect is not measured yet | M |
| W6 | **Size and pace of methodology changes:** it is hard for readers to see what applies. The 2.0.0 profiles separate rules that do not concern a project, but the text as a whole keeps growing. | M: the Czech text has 1062 lines and 24.7 k words (1.6: 989 and 22.4 k, 1.4: 678 and 13.7 k); 10 versions in 20 days (2026-11-28 to 12-17), one of them MAJOR; two weeks without a new version after 1.6.0 | M |
| W7 | **A narrow evidence base:** one project, 26 days, no control group, no outside feedback; PR and release counts measure activity, not quality; no project of another type has tried the 2.0.0 profiles yet. | D: the methodology repository has been public since 2026-12-01 and has no issues from outside | M |
| W8 | **The effect of the mechanisms has not been measured yet.** | D: the section 15 metrics are not computed automatically; M: staging passed green for all four releases since 2026-12-03 (before that it failed three times in a row); D: the staged rollout (Promote after canary) ran after the full 24-hour canary for 0.14.1 and with a shortened canary under a new project ADR for 0.15.0; O: the benefit of the merge window and the ready-for-approval report (1.6.0) has only been observed, not measured | M |
| W9 | **Platform ties** (Claude project, containers, connector, GitHub rulesets); moving elsewhere needs adjustments. Since 2.0.0, Cloudflare and specific tools (pytest, cosign, Trivy, CodeQL) are only examples. | D: several rules deal with the behaviour of a specific platform; a repository ruleset cannot pin the workflow allowed to report a required check (T3) | M |
| W10 | **Enforcing mechanisms are code that fails** and has to be maintained and tested. | D: a fix to one required check broke its run on review events on `main` and blocked PR merges until another PR fixed it; an independent test found a bypass of the same check (S2) | M |

### Opportunities (O)
| # | Opportunity | Likelihood | Impact |
|---|---|---|---|
| O1 | **Finishing the automation of adoption and metrics:** the rule mechanisms already run in CI (W1); what remains is the status of rules, the section 15 metrics and the rest of the consistency check. Reduces W2 and W8. | H | H |
| O2 | **A second model from a different family** also as PR reviewer, starting with `security`. Reduces W3 and W5. | M | H |
| O3 | **Publication (CC BY 4.0) and feedback** from other projects widen the evidence base (W7). | M | M |
| O4 | **New platform features:** merge queues, identity federation, better write APIs for agents, pinning the workflow of required checks with an organisation ruleset (W9, T3). | M | M |
| O5 | **Profiles and a light entry:** the 2.0.0 profiles (rules only for a product with the property) together with minimal mode and the core that cannot be switched off lower the barrier to entry, also for other types of product (W6, W7), once a project of another type verifies them. | M | M |

### Threats (T)
| # | Threat | Likelihood | Impact |
|---|---|---|---|
| T1 | **Process theatre:** form (labels, checklists, ADRs) without real control, a false sense of security. A label on every PR did not change the priorities (W4); a green check does not mean safe when a known risk has been accepted (T3). | M | H |
| T2 | **Owner fatigue:** approving "blind", putting off checklists, switching checks off, mistakes in manual steps. Documented: the wrong tags (W2), and one website PR merged without review as an explicit exception, where the later review led to a corrective PR. | M | H |
| T3 | **Attack on the AI pipeline:** prompt injection from public issues, PRs and comments read by agents with write access; the bot account and the review key as targets; a spoofed required check. Documented: a job in another workflow with the same name can report a required check; the new check detects this only when it runs itself, the repository ruleset does not prevent it, and the risk is accepted with a point on the owner's checklist. | M | H |
| T4 | **Leak of internal details** when project artefacts are published. | M | H |
| T5 | **A single model provider and platform:** a change in price, availability, model or rulesets breaks mechanisms or the budget. | M | M |
| T6 | **Misuse without context:** adopting the whole methodology at once without minimal mode overwhelms a new project; profiles may reduce the number of rules that do not concern a project (O), but not the length of the text (W6). | M | M |
| T7 | **Model pace outruns verification:** pressure to release faster than gates and reviews can keep up. | M | M |
| T8 | **Legal uncertainty** about authorship and licensing of AI-generated text and code; provider terms. | L | M |

### Evaluation (TOWS) and what follows
| Strategy | Measure | Where in the methodology |
|---|---|---|
| **SO** | Publish together with our own adoption records as an example, openly including which mechanisms run and which are manual; add a second model from a different family to PR review too once measurement shows the benefit. | 14.1, 14.2, 6.4, 6.5 |
| **WO** | Compute the status of rules and the section 15 metrics in CI; a light profile for new projects; required checks reported only from a pinned workflow where the platform allows it. | 14.1, 15, 5.6, 3.2 |
| **ST** | Irreversible steps, `security` and the core that cannot be switched off stay with the owner even under pressure on pace; public content only as data, not instructions. | 1, 2, 6.4, 8, 14.1 |
| **WT** | Watch the owner's load (deciding only on ADRs, merges and the monthly selection, a round budget, the impact on the owner for every methodology change); mechanisms only with tests and an independent negative test; a pre-publication check with no internal details. | 5.6, 5.3, 6.4, 7, 12, 14.1 |

**Conclusion:** the methodology is strongest in governing decisions and in independent checks (S1, S2): that is where it has documented results. Version 2.0.0 separated a general core from the rules for a particular type of product, so it is less tied to one project and platform (W9, T6), but nobody has verified the effect of the profiles in practice yet (W7). It remains weakest in keeping its own priorities and in the load on a single owner (W4, W2): the share of value work fell further since the last assessment. The biggest uncertainty is whether the mechanisms will actually reduce noise and load (W5, W8), and whether the results hold beyond one project and one model family (W3, W7). Recommended use: start with minimal mode, set the profiles that apply in the adoption record, pin the version, adopt chapter by chapter, and for every rule with "Enforcement" record a date for its mechanism.
