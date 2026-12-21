# MOST – change history

History of MOST methodology versions (called PRCAT up to version 1.4.0, before that "AI-Assisted Software Development Methodology"). Current changes are in section 18 of the methodology. Numbers in this history come from the one project the methodology grew out of; they have no public link to a run or commit and serve only to illustrate why a change was made. Section references apply to the version concerned.

From version 1.5.0, versions are numbered MAJOR.MINOR.PATCH (section 14.1); versions 1.0–1.4 correspond to 1.0.0–1.4.0.

## Version 2.2.1 (2026-12-21)
PATCH: in the 5.6 table the `[P1]` tag in two cells now follows the full stop of the sentence it covers (4.7), Czech and English; EN 7 aligned with CZ (the sentence on merging the test PR before the code author's last commit stands on its own after the sentence on the commit that removes a marker). The meaning of the rules is unchanged. Accepted by the owner on 2026-12-21.

## Version 2.2.0 (2026-12-21)
See section 18 of the version 2.2 text. MINOR, clean-up review under 14.1: consistency with the core that cannot be switched off (thread PRs are opened by the bot account; mandatory approval and the owner's review of CI changes without a no-bot variant; remote access to the owner's machine only from a checked environment without the owner's credentials or signing key – 3.1, 3.2, 3.5, 6.1, 6.4, 16.1) and removal of 12 redundant restatements of rules stated elsewhere (sections 2, 4.2, 4.7, 9, 13.1, 14, 16.1). No rule unit marked for removal. Text size: CZ 27,046 words (2.1.0: 27,026), EN 34,003 (2.1.0: 33,961). Accepted by the owner on 2026-12-21.

## Version 2.1.0 (2026-12-19)
See section 18 of the version 2.1 text. MINOR: improvement loop (14.5, friction log 17.15, triggers, filter, channels, mapping proposals between versions), governing criterion for changes, conditions for publishing a proposal, criterion for relaxing, removing and automating, balance and soft budget, clean-up review and removal of rules (14.1). Repository: `SECURITY.md` (private channel) and issue templates (proposal, text error); these do not change the version. Accepted by the owner on 2026-12-19. Warning: 3.5 allowed the agent's remote access to the owner's machine, including for signing, without separating the owner's credentials and signing key (a conflict with 3.1 One agent identity), fixed in 2.2.0.

## Version 2.0.0 (2026-12-17)
See section 18 of the version 2.0.0 text. MAJOR: a general core and profiles P1–P5 by product property (new 4.7, tags in the text, a tag check in the repository's CI); the rule "data export and import as a product feature" removed (section 9); also taking over an AI review verdict, AI output as principles plus a project ADR, checks against the current base, required checks from the effective rules, C for an adoption record, a check of partial proposals, historical ADRs and the core during an upgrade, the unit of a rule, the reviewer brief. Repository: the script `scripts/check_profiles.py` with tests and the `profiles` workflow.

## Version 1.6.0 (2026-12-02)
See section 18 of the version 1.6.0 text: a "ready for approval" report tied to the head commit, check status in the report, a merge window, README review at every version.

## README (2026-12-02, no new version)
The SWOT in the README (Czech and English) updated to the state as of 2026-12-02 and the 1.5 series: new counts from the GitHub API, W1 and W8 reassessed against the mechanisms running in CI, new S8 and W10, changes from 2026-12-01. Methodology text unchanged.

## Version 1.5.2 (2026-12-02)
PATCH: placeholders of the form `<…>` outside code blocks put in backticks; GitHub used to render them as HTML tags and hide them (e.g. `<list>` and `<language>` in 17.1). Text unchanged.

## Version 1.5.1 (2026-12-02)
PATCH: illustrative example of the filled-in project instructions template in section 17.1; no rule changed. The owner set the level to PATCH (14.1).

## Version 1.5.0 (2026-12-02)
See section 18 of version 1.5.0.

## Version 1.4.0 (2026-12-01)
See section 18 of version 1.4.0 (`archive/ai-assisted-development-methodology-v1.4.md`).

## Version 1.3.0 (since 1.2.0)
Five lessons from the first day of adopting 1.2 (a bot account, a stricter ruleset, AI review as a required check):
1. **One agent identity** (3.1, 6.3, 5.6, 16.1, 17.1). Why: the bot account opened the PR through the connector, but git pushes from the container went under the owner's credentials. The commits were not signed with a key the ruleset accepts, the owner was the last pusher (and so could not approve the PR), and the merge went through only with the rule temporarily switched off.
2. **Introducing or tightening a ruleset is a migration** (3.2, 6.3, 16.1). Why: open PRs opened by the owner's account could not be approved once required approval and Code Owners were switched on, and had to be reopened under the bot account.
3. **Acknowledged risk** (6.4, 15, 17.3). Why: AI review reported the same high-severity finding on every run about a scope the owner had consciously split off into a separate decision; the only way to merge was to switch the review off.
4. **Switching review off for a single PR**, with the global switch only for outages, with a warning and a deadline (6.4, 15, 16.1). Why: the global switch, used because of one PR, turned review off for every PR, and switching it back depended on the owner remembering.
5. **The independent negative test pattern with a mutation check** (6.4, 7, 15, 16.2, new 17.11). Why: a different session with none of the author's context wrote over 350 tests from the requirement and used a mutation check to show they catch 18 deliberately inserted bugs; it found 7 gaps (recorded as xfail). The AI review of those tests also showed that a rejection must be told apart from a crash.

Added after the external review of the supplementary proposals (2026-11-29, internal brief and follow-up, verdict "revise"; owner: merge into 1.3), lessons from the second day of adoption:
6. **A calculation change only with an evaluation** (6.1, 6.2, 7, 13.2, 15, 16.1, 17.3). Why: evaluation and pre-registration were required only by individual ADRs; changes to the default analysis window and data cap could pass with unit tests, and nothing prevented adjusting thresholds in the PR that had to meet them.
7. **A reviewable last push by the bot** (6.3, 13.2, 16.1). Why: by merging tests into the PR branch the owner became the last pusher and could not approve; GitHub does not count "Update branch" as a reviewable push; only a bot commit with a real change helped.
8. **Limits of the agent's write channel** (3.1, 16.1, 17.3). Why: the connector sent each file whole (files of 131 and 220 kB failed), expanded escape sequences in tests and did not set file permissions; threads then silently used git push under another identity.
9. **Migration numbers across parallel PRs** (9, 13.2, 16.1). Why: two parallel PRs added a migration with the same number; it was handled only by a note in a thread.
10. **A new repository's ruleset following its workflows** (3.2, 13.2, 16.1). Why: a copied ruleset required checks that did not exist in the new repository; required checks had been added with any source.
11. **The life cycle of a negative-test finding and coordinated disclosure** (7, 8, 13.2, 16.1, 17.11). Why: five sets of independent tests in one day, about 40 strict xfails; one high-severity finding would have been revealed by a public xfail before the fix, and the methodology did not cover it.
12. **A budget of AI review rounds** (6.4, 13.2, 15, 17.3). Why: a PR went through five review rounds, each with new minor points; the owner read all of them.

Editorial: assigning ADR numbers (4.2).

After the external review of the whole of 1.3 (2026-11-29, verdict "revise", internal follow-up): an acknowledged risk is cancelled by a new push, an upper limit on acknowledgements and switch-offs (more than 5 a month), an explicit one-identity precondition for acknowledged risk and the single-PR switch, the global switch does not affect `security` PRs or CI changes, the `evaluation` check and the xfail lint are required from Gate β at the latest, mutations cover every fail-closed path.

Stylistic copy-editing of the Czech and English versions (2026-11-29, by a session other than the author of the changes; no change to content or scope, no information removed).

New anti-patterns: two agent identities, ruleset without a migration, review overrules the owner, global kill switch, a test that cannot fail; calculation change without evaluation, the owner as last pusher, colliding migration numbers, copied ruleset, endless review, disclosed gap.

## Version 1.2.0 (since 1.1.0)
Seven lessons from practice (the same day 1.1 was adopted):
1. **Source of truth in shared files from day one** (principle 9, 3.4, 4.1, 4.4, 16.1, 17.1, 17.2): the HLD and Plan live in `hld/`, not in chat knowledge; they are edited directly after an ADR is accepted; the ADR template drops "text to paste"; the folder is backed up. Why: deleting a chat lost the only copy of the HLD, which then had to be rebuilt.
2. **AI review scripts run from the base branch; the owner always reviews changes to `.github/` and the CI scripts** (3.2, 6.4, 17.3). Why: a PR that changes a workflow or the review script could otherwise edit its own check.
3. **Controlling AI review costs** (new 6.5, metrics): a separate workspace with a limit, a cheap model for ordinary PRs, token and cost output, switching off only through an explicit switch; the review fails closed.
4. **CI without stored keys** through identity federation (OIDC/WIF) as the target state; a key in a secret only as a limited interim step (3.2, 8, 16).
5. **Changelog as fragments** (`changelog.d/`), merged only at release (3.2, 6.2, 10, 17.3). Why: parallel PRs collided in `[Unreleased]`, and merges then needed conflicts resolved by hand.
6. **N-1 → N upgrade test from the first release** (7, 9, 5.6, 16). Why: the test arrived only after about ten releases, when the upgrade paths had to be reconstructed after the fact.
7. **An AI reviewer's verdict is not the owner's approval** (principle 1, roles, 4.2, 6.1, 14, 17.1, 17.7). Why: a review containing "you can adopt them" easily reads as approval, and a thread would then adopt changes without the owner.

New anti-patterns: source of truth in the chat, a PR edits its own check, uncontrolled review costs, long-lived keys in CI, changelog conflicts, approval from AI. A change log now opens the document.

**Changes after the external review of 1.2 (2026-11-28; reviewer: accept with changes; the verdict is input, not approval):**
- When the limit runs out, the API fails or the review times out, `security` PRs and CI changes still fail closed, and other PRs pass with a prominent warning and the fallback (6.4, 6.5).
- Criteria for a stronger review model: `security`, PRs over ~300 lines, `.github/`, CI scripts, migrations, authentication; a random sample as a complement (6.5).
- A bot account for thread PRs as a recommendation (3.1); without one, owner review of CI changes is a process rule, not technical enforcement (6.4).
- A backup of the shared folder as a required Day 0 step (16.1).
- Identity federation in CI after the beta, by Gate 1.0 at the latest (3.2, 5.6, 16.2, 16.3).
- A new section 14.1 **Changes to the methodology itself** (when to propose, how, what not to do): the reviewer's proposal taken almost unchanged, with the addition of archiving the previous version, recording a thread's lesson in memory instead of changing the methodology on the fly and (at the owner's request) the required outputs of every version: a versioned file name, Czech and English versions, and stylistic copy-editing of both.
- Stylistic copy-editing of the Czech and English versions (no change to content or scope, no information removed).
- Not adopted: a technical safeguard for owner approval (the reviewer: the rule is enough); a prescribed tool for changelog fragments. The "a PR edits its own check" anti-pattern was already in 1.2.

## Version 1.1.0 (since 1.0.0, after the review of 2026-11-28)
- Principles: verifiability of AI claims (5), a new fresh-context principle (11), two review modes.
- Roles: thread length, handoff note, external reviews in a new chat.
- Day 0: AI review as a required check, replaced by the owner's checklist for up to 7 days.
- Documents: a cap of ~15 KB on active memory, monthly compaction, "obsolete" marking.
- Planning: WIP measured on PRs merged in the last 14 days; a new **minimal mode** (5.6).
- Cycle: threads start by loading the current state; a shorter checklist in two-model mode; a negative test from a third party; no `security` PR merged without the checklist; a fallback when AI review is unavailable.
- Testing: tests the author writes after implementation go through review. Migrations: the two-step procedure spelled out.
- Operations: 48 working hours. Anti-patterns: context poisoning, shared model blind spot, process overload.
- External reviews: full vs. minimal. Metrics: PRs stopped by AI review. Templates: review brief ("no high-severity findings"), handoff note.
- Refinements after the second review round: ADRs on default behaviour cover telemetry, remote control and default roles; a longer wait for security PRs that add a network path, role or secret; the memory cap for larger projects is changed through an ADR.
