# MOST – Measured Oversight with Structured Traceability

**A methodology for AI-assisted development where people decide and AI prepares** (Claude, GitHub, Cloudflare)

This is neither a product nor an endorsement of the companies named; it is a process tested with their tools. Short name: MOST (MOST Methodology); up to version 1.4.0 the methodology was called PRCAT (Process with Review, Controls, Adoption and Traceability). Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (Creative Commons Attribution 4.0 International): you may share and adapt the text, including for commercial purposes, as long as you credit the author, link to the licence and indicate changes. Author: Miroslav Dvořák. Source and feedback: github.com/xomtra/prcat (Issues). The text was written in collaboration with AI (Claude); it is provided without warranty and does not replace a security audit.

Version 1.5.0-draft.4, 2026-12-02 (**DRAFT**, awaiting external review, stylistic copy-editing and acceptance by the owner; version 1.4.0 applies). This is a general methodology for new greenfield projects in which Claude writes most of the code, tests and documentation, and a single product owner (or a small team) makes the decisions. It draws on one real project (an open-source data platform, hundreds of PRs in its first weeks) and on repeated independent review. It contains nothing project-specific. The scripts and checks the text names (`release prepare`, `migrations`, `last-pusher`, `evaluation`, the review script) are not part of the methodology; the text describes the behaviour they must have.

**Change log**

| Version | Date | Status | Changes |
|---|---|---|---|
| 1.5.0-draft.4 | 2026-12-02 | DRAFT; reviews of the numbering and the pinned version (revise) incorporated | the name MOST instead of PRCAT; pinned version and upgrade in a project (principle 12, 14.2, core); MAJOR.MINOR.PATCH version numbering (14.1, glossary); maintenance debt in the idea backlog (4.5, 5.3, 15, 17.12); 1.0–1.4 converted to 1.0.0–1.4.0. Details in section 18 |
| 1.4.0 | 2026-12-01 | ACCEPTED by the owner on 2026-12-01 after review by two AI reviewers and by the owner (accept) and stylistic copy-editing of the Czech and English versions by another session; in force | the PRCAT name and the CC BY 4.0 licence; adoption of every version with a core that cannot be switched off; number reservations; xfail markers across sessions; a mechanical definition of a review round; evidence for an accepted risk; verified claims about state; a PR size exception; a procedure for a failed gate; the idea backlog; public AI channels; glossary. Details in section 18 |
| 1.3.0 | 2026-11-29 | ACCEPTED by the owner on 2026-11-29; replaced by 1.4.0 | one agent identity, ruleset as a migration, acknowledged risk, switching review off for a single PR, the independent negative test pattern, evaluation of calculation changes, migration numbers, a budget of review rounds, coordinated disclosure |
| 1.2.0 | 2026-11-29 | ACCEPTED by the owner on 2026-11-29 | source of truth in files, review from the base branch, review costs, identity federation as the target, changelog as fragments, upgrade test from the first release, an AI verdict is not approval, section 14.1 |
| 1.1.0 | 2026-11-28 | after external review | fresh context, minimal mode, two review modes, review fallback |
| 1.0.0 | 2026-11-28 | first version | principles, roles, Day 0, documents, planning, PR cycle, testing, security, migrations, release, operations, templates |

Versions are numbered MAJOR.MINOR.PATCH (14.1); versions 1.0–1.4 correspond to 1.0.0–1.4.0. Earlier versions are kept in `archive/`, and the detailed history of changes in earlier versions is in the methodology's separate `CHANGELOG.md`. A version applies once the owner explicitly accepts it; a positive verdict from the external reviewer is not enough (principle 1).

**How to use it:** save this file to the shared files of a new Claude project (for example `methodology/`), and optionally to project knowledge too. Paste the text from section 17.1 into the project instructions with the number of this version; the project follows it until the owner approves a move to a newer one (14.2). The first thread works through the Day 0 checklist (section 16.1) and sets up the document skeleton (section 4) **in the shared files**, not in the chat.

**The core lesson behind it:** AI can write code faster than you can verify its value, its security and whether it upgrades safely. The mistakes a model makes in code tend to reappear in its own tests and reviews. The methodology therefore rests on four safeguards:
- **fresh context:** every thread starts from the current state, not from what a long conversation remembers;
- **disciplined priorities:** value before infrastructure;
- **independent checks:** a different session, a different model, and a human for security;
- **operational readiness from the start:** migrations, upgrades and diagnostics.

**Two review modes:** the methodology works with a single model and with a second model from a different family. Where the process differs, the text says so (sections 6.4 and 17.4). The **minimal mode** for a project's first weeks is described in section 5.6.

**Glossary:**
- **Thread:** one Claude session with one task; the **coordinator** is Claude in the project chat, which starts threads and summarises them.
- **Project, shared files, knowledge:** a Claude project with a common folder of files (the source of truth) and optional project knowledge (copies only).
- **Bot:** a separate account under which threads write to GitHub; the **connector** is the link between Claude and GitHub through which it commits.
- **Owner:** the person who decides (product owner).
- **Pinned version:** the methodology version X.Y.Z a project follows; it changes only through an upgrade under 14.2.
- **Methodology version MAJOR.MINOR.PATCH:** MAJOR only by a closed list (a rule reversed, removed or merged, sections renumbered, the core that cannot be switched off weakened, the wording of a principle changed, the licence of a published version changed); MINOR is any other change of meaning; PATCH does not change the meaning of the rules. A reference to "MOST X.Y" means the latest PATCH of the X.Y line (within a project, its pinned version); the adoption record states the full version (14.1); "PRCAT 1.0–1.4" are the same versions under the earlier name. Not to be confused with product versions (section 10).
- **XPASS(strict):** a test marked as a strict expected failure (xfail) that passed; CI then fails.
- **PR labels:** `value`, `analysis`, `gate-beta`, `security`, `infra`, `docs`.

---

## 1. Principles

1. **Humans decide, AI prepares.** Every decision that changes the goal, architecture, security or licence, or that cannot be undone, is written up as an ADR and needs an explicit "yes" from the owner. A proposal from another AI session is not approval, and neither is an AI reviewer's verdict: "you can adopt this" or "accepted" in a review is input for the owner, not their "yes".
2. **Value before infrastructure.** Until it is proven that the product is useful to its users, work that tests that value takes priority (the WIP rule, section 5.3).
3. **Independent checks.** Code is never reviewed in the session that wrote it. A human also reviews every security change against a checklist.
4. **Measurable gates.** Each phase ends with a gate whose verifiable criteria are set in advance (pre-registration). A gate is not moved after measurement without a new ADR.
5. **Truthfulness and verifiability.** The website, README, UI and documentation claim only what holds in the latest release. Numbers are only measured, and link to a run and a commit. AI-generated claims about code, libraries, APIs or the state of the project count as unverified until a test, a source, another session or the owner confirms them.
6. **Secure defaults.** Fail closed, least privilege, secrets only where they are needed, and nothing leaves the system without consent (telemetry is opt-in).
7. **Upgrades are the critical path.** Schema versions, migrations and an upgrade test exist from the first line of persistent data.
8. **Small steps, steady rhythm.** Small PRs, a release train, a canary. Fast code generation is no reason to release fast.
9. **One source of truth for everything, in files from day one.** Decision status lives in the ADR register, the plan in the roadmap, facts in project memory, the architecture in the HLD and Plan. All of these are files in the project's shared folder (or in a repository), never only the contents of a chat or of project knowledge, which can be deleted. Anything finished or superseded goes to the archive.
10. **What we will not do** matters as much as what we will. The list is kept explicitly and changes only through an ADR.
11. **Fresh context.** Every thread starts from its brief and the current state (ADR register, roadmap, memory, HLD and Plan), not from what a long conversation "remembers". Long threads are closed (section 2).
12. **A project follows its pinned methodology version.** Every version of the methodology stays traceable for good. A project in progress follows the version it has pinned; a newer version applies to it only after the gaps between the project's state and the new version have been analysed and resolved, and the owner has agreed (14.2).

## 2. Roles

| Role | Who | Responsibilities |
|---|---|---|
| **Product owner** | human | goals, priorities, approving ADRs and gates, merging, signing tags, deployment and anything irreversible; targeted review of security PRs |
| **Coordinator** | Claude (project chat) | splits work into threads, watches the roadmap and WIP, summarises results, maintains memory; keeps the register of migration number reservations, reserves ADR numbers in the register and triages the idea backlog |
| **Thread (worker)** | Claude (one session per task) | one task = one thread = one branch; code, tests, docs, PR; updates ADR status and the roadmap at the end |
| **Reviewer** | a different Claude session, ideally a different model | adversarial PR review ("find a reason not to merge this"), security checklist |
| **External reviewer** | a different AI model (or a person) | independent assessment of the concept, roadmap, methodology and gates, based on a self-contained brief |
| **Beta testers, raters** | people | feedback and human ratings for the usefulness gates |

Rules:
- A thread may not approve itself or another thread. Approval is only a message from the owner, or their choice in a tool that records it (for example a card with options). A positive verdict from an external reviewer or a PR reviewer is input; the thread adopts nothing until the owner explicitly says "yes" to the specific change.
- Irreversible steps (production, deployment, tags, deleting data, outbound messages) happen only on the owner's direct written instruction in the thread, for example "deploy".
- The owner signs and pushes release tags from their own machine. AI never pushes a tag.
- **Thread length:** one task, at most one series of dependent PRs (A, B, C), and at most about two working days. The thread closes once its last PR is merged. Further work starts in a new thread with a **handoff note** (goal, status, decisions, open items, links to PRs and ADRs). Do the same when a conversation is visibly losing track (repeating mistakes, citing superseded decisions) or is nearing automatic context compaction.
- A PR is always reviewed by a session other than its author; in two-model mode, primarily by the second model.
- Reviews of the concept, gates and methodology never take place in the same Claude project or in the same chat as earlier reviews. Send a self-contained brief to a new chat, ideally with a different model.

## 3. Tools and setup (Day 0)

### 3.1 Accounts and identity
- **A GitHub organisation** for the product, not a personal account. The organisation owner is a dedicated product account (for example `<product>-admin`), separate from the personal account. 2FA is mandatory for everyone.
- **Product identity:** a `support@<domain>` address (Cloudflare Email Routing) and the brand name. If that is the intent, code and docs contain no personal details of the author and no references to other companies.
- **Signing:** an SSH signing key for tags on the organisation owner's account, a **backup key kept offline**, and a recovery procedure in the runbook. Thread commits must show as Verified under the agent identity (see *One agent identity* below). When a Claude cloud container signs them with its own key: **never override `user.name`/`user.email`** in the container, otherwise the signature fails (`unknown_key`) and the ruleset blocks the merge. Commits created through a connector or the platform API are signed by the platform.
- **Claude ↔ GitHub:** install the Claude GitHub App only on the product's repositories, and connect an account with the permissions the threads need and no more.
- **A bot account for thread PRs (recommended):** threads open PRs under a separate account (for example `<product>-bot`), not the owner's. Only then does required owner review through CODEOWNERS work (GitHub does not let anyone approve their own PR), and the history shows what the AI wrote.
- **One agent identity:** everything a thread writes to GitHub (branches, commits, pushes, PRs, comments, labels) goes under a single identity, the bot account. The agent's environment (container, credential helper, variables, SSH keys, git proxy) **never holds the owner's credentials**. Otherwise pushes are attributed to the owner: the "approval of the most recent push" rule then blocks the owner's own approval, commits may not be signed with a key the ruleset accepts, the history does not show what the AI wrote, and above all the agent can technically do everything the owner can (merge, settings, bypass), so the separation through a bot account is only apparent. Recommended path: commits and pushes through a connector or the platform API (the platform signs them and attributes them to the bot); local git in the container only for tests, diffs and preparing content. Otherwise, the environment holds the bot's git credential and signing key, never the owner's. **Verification:** a test PR from a thread (author, committer, pusher, Verified signature) at setup and after every change to the connection, the connector or the environment.
- **Limits of the agent's write channel:** a connector or platform API often has limits (a file is sent whole, so large files fail; content is altered, for example escape sequences are expanded; file permissions are not set). The project names them in a note on the environment (project memory). When a thread has to use another route (for example git push for a lock file or a large file), it records a **write deviation** in the PR (what and why), and the last push is still a bot commit with a real change (section 6.3). Recommended practice: keep the files that threads change often small (translations per language or page, large modules split).

### 3.2 Repository
- Make it public from the start if the product is open source: rulesets, secret scanning with push protection and CodeQL are then free. Settle the licence **before the first external users** and do not change it afterwards; relicensing after a community has formed damages trust.
- **Ruleset `protect-main`:**
  - a PR is required;
  - required status checks: lint, tests, contract tests, scan, build and **AI review**. Until AI review runs as an Action or App, but for no more than 7 days after the repository is created, it is replaced by the owner's checklist recorded in the PR;
  - signed commits, no force pushes or deletions, linear history;
  - **squash merge only**.
- Turn on mandatory approval by a second person only when a second person exists; with one account opening and approving PRs it would block every merge. AI review as a check plus targeted owner review takes its place (section 6.4). With a bot account (section 3.1), the owner is the second approver: 1 approval, Code Owners review, dismissal of stale approvals on new pushes, and approval of the most recent push.
- **Introducing or tightening a ruleset is a migration.** This applies to a new required rule (approvals, Code Owners, approval of the most recent push, signed commits, a new required check) and to a change of the identity under which threads open PRs. Procedure: (1) list the open PRs and branches; either merge each before the change, or plan in advance to reopen it under the new identity (a new PR from the same branch, the old one closed with a link); (2) after the change, a test PR verifies that merging is blocked and can be unblocked only in the prescribed way; (3) a temporary exception (switching a rule off, a bypass) only by the owner's decision, with the reason and the times it was switched off and on recorded in the history, and the rule restored immediately; (4) the procedure is in the runbook.
- **A new repository's ruleset is not copied.** Required checks match the workflow jobs that exist in that repository; a check is made required only after the workflow that reports it is merged, and its source is GitHub Actions, not "any source" (otherwise anyone with permission to write statuses could set it). A new repository goes through a test PR before threads start working on it. An overview of the rulesets of all repositories lives in one project file.
- **A tag ruleset** (owner only), immutable releases, and a `release` environment restricted to `v*` tags.
- **Actions:** only GitHub's own actions, verified creators and an allowlist. Pin every action to a SHA, keep `GITHUB_TOKEN` read-only, and require approval of workflows from external contributors.
- **CI without stored keys (target state after the beta, by Gate 1.0 at the latest):** CI reaches the cloud, the registry and signing through short-lived OIDC tokens (Workload Identity Federation, keyless signing). A long-lived key in a secret is only an interim step, kept in a single job and environment, never available to forks, with the narrowest scope, a spending or usage limit and a rotation date in the runbook. For every secret, the runbook records whether and when federation will replace it (depending on what the provider supports).
- **Security:** dependency graph, Dependabot alerts, secret scanning with push protection, CodeQL, private vulnerability reporting, `SECURITY.md`.
- **Renovate** (or Dependabot) for dependency updates, including image digests and action SHAs.
- **Repository files:** `CODEOWNERS` (the owner is a required reviewer of `.github/`, the review scripts and the release scripts), PR and issue templates, `CONTRIBUTING.md`, `CHANGELOG.md` (Keep a Changelog, with entries written as fragments in `changelog.d/`, section 6.2), `LICENSE`, `NOTICE`, a CLA (if you want to keep the option to relicense), `docs/adr/`.
- **Structure from the start:** `docs/` (architecture, security, setup, releasing, adr), `scripts/` (release, checks), `tests/` in every package, migrations in one place.

### 3.3 Cloudflare and the website
- The domain on Cloudflare, DNS, and **Email Routing** for the support address.
- The website in its own repository (a static site generator on Workers or Pages). Builds are connected through the Cloudflare GitHub app to the website repository only. Use **API tokens with the narrowest scope** (separate tokens for builds and for DNS-01 certificates), named and listed in the runbook.
- Security headers (CSP, nosniff, frame-ancestors), cookieless Web Analytics, or no analytics at all.
- A "coming soon" site can go live early to collect sign-ups, but it claims only what is true.

### 3.4 Claude project
- **Project instructions** as in section 17.1 (language, source of truth, ADR rules, security, approvals).
- **Source of truth in the project's shared files from day one:** the HLD and the Plan (`hld/HLD.md`, `hld/plan.md`), the ADR register, the roadmap and this methodology. Threads read and edit them directly; once an ADR is accepted, the thread updates the affected HLD and Plan sections itself, with no "text to paste". Chats and project knowledge are not storage: deleting a chat or the knowledge must not lose anything that is not in the files. Project knowledge may hold only dated copies, never the only copy.
- **Shared project files:** structured as in section 4.4, with a backup of the shared folder (an export, or a git repository for internal documents) once a week and before every compaction.
- **Project memory:** a short index (under ~8 KB) plus one file per area. A new lasting fact is written down in the same turn it emerges. Never store secrets in memory.

### 3.5 Environment
- Claude cloud containers for development. **Remote Control or folder access** to the owner's machine only for work that must run there (signing, deploying to the owner's own hardware).
- **Staging** (a test installation with a fake data source) from the first version that installs anything.
- Long runs (full test suites, benchmarks) go where the project's rule says: GitHub Actions from a branch, the owner's machine, or the cloud overnight.

## 4. Documents and decisions

### 4.1 Required documents
| Document | Location | Contents |
|---|---|---|
| HLD | shared files (`hld/HLD.md`), publicly `docs/architecture.md` | goals and scope, market position, architecture, security, data, distribution |
| Plan | shared files (`hld/plan.md`) | phases, iterations, gates, testing, deployment, deferred work, what we will not do |
| ADR register | shared files (`memory/decisions.md`), later `docs/adr/README.md` | number, decision, status, file; next free number |
| Roadmap | `memory/roadmap.md` | working order, status, items waiting on the owner |
| Idea backlog | `memory/ideas.md` | ideas not yet decided on; status and review date (section 4.5) |
| Reservation register | `memory/reservations.md` | migration numbers per component assigned to threads (section 9); ADR numbers are reserved in the ADR register |
| Adoption records | an ADR or checklist in the project | for every methodology version, a table rule → status (section 14.1) |
| Threat model | `docs/security.md` + internal analysis | STRIDE, findings with severity, what has been resolved |
| Evaluation methodology | `docs/evaluation.md` | for products with analytics or AI output: metrics, pre-registration, results with commit and run |
| Runbook | internal | releases, keys, accounts, rotation, incidents, recovery |

### 4.2 ADRs
- **One number sequence across all of the project's repositories.** Statuses: PROPOSED → ACCEPTED / REJECTED / DEFERRED / SUPERSEDED (with a link to the replacement). An implementation without an accepted ADR does not become default behaviour.
- Template in section 17.2: context, decision, alternatives, rationale, consequences, **HLD/Plan sections changed**. Once the owner accepts it, the thread edits those sections in `hld/` directly and notes in the ADR what it changed.
- An ADR becomes ACCEPTED only through an explicit message from the owner. A positive verdict from the external reviewer is recorded in the ADR as input ("reviewer: accept with changes"); it does not change the status.
- Every PR that implements an ADR updates its status in the register (definition of done). At release time the register is checked against the code.
- The number is assigned from the register when the proposal is created (a PROPOSED row), or earlier through a reservation (a RESERVED row, section 9); the register is the only source of ADR numbers. Do not use provisional numbers while drafting, as they collide. A rejected or lapsed number stays in the register and is never reused. A reworked proposal is a new version of the same number (v1, v2), not a new number.
- Publish ADRs (`docs/adr/`, in English, with no internal details) by the start of the beta at the latest. Until then, the internal register and an up-to-date README are enough.

### 4.3 Open questions
Every proposal document ends with numbered open questions. When a decision is made, the list is updated and the answer recorded in the ADR.

### 4.4 Shared project files
```
hld/              HLD.md, plan.md (the source of truth)
memory/           README (index), roadmap.md, decisions.md, ideas.md, reservations.md, history.md, areas/…
<topic>/          ADRs and supporting material for the topic (measurements, scripts, images)
roadmap/          roadmap revisions, gates, reviews
archive/          finished and superseded files (README with reasons), dead ends
uploads/          the owner's files (do not touch)
```
Rules:
- Active memory (index plus area files; the idea backlog and the reservation register do not count, as they are read only during triage, review and number assignment) stays under ~15 KB, with the index under ~8 KB. Larger projects change the cap through an ADR.
- New files go into subfolders.
- Delete review screenshots after the merge, since they can be regenerated.
- **Compact once a month or at the end of each phase:** superseded ADRs and documents move to the archive, the HLD keeps only the current state, and long-lived documents get "Status as of …" headers.
- The owner may mark any document "obsolete – do not use", and threads then stop reading it.

### 4.5 Idea backlog
The idea backlog is the single place for non-binding ideas. It separates "we thought of it" from "we decided" (ADR) and "we are doing it" (roadmap). Flow: idea backlog → (the owner's selection) → ADR → roadmap. An idea is not a commitment, an ADR is a decision, the roadmap is the order of work.

- **What belongs there:** every idea for a change to the product, website, process or methodology that has not yet been decided and does not belong to the task in progress. Sources: the owner, threads (an idea outside the task's scope), external reviews (proposals not accepted or deferred), later beta testers (from public discussions, by link only).
- **Rule for threads:** a thread does not implement an idea outside its brief; it records it in the backlog (status New) and continues with its task. Proposals to change the methodology (14.1) are kept in the backlog with the type `methodology`, not in separate files outside it.
- **What does not belong there:** bugs (issue, PR), security findings (their own procedure and severity), open questions on an ADR in progress (4.3), tasks already on the roadmap.
- **Maintenance debt (type `debt`):** work that stabilises or simplifies an existing feature without adding new user value. It is classified with a boundary test, in this order: (1) a security finding, including a kept finding or an accepted risk → the procedure in section 8, not the backlog; (2) the system behaves wrongly against its specification, a test or the documentation, and this can be reproduced → a bug (issue, PR); (3) behaviour or user value changes → an idea; (4) behaviour is correct, but change, operation or upgrade cost more or carry more risk than they should (duplication, two paths to the same result, research code in the runtime, a dependency held by a version override, a flaky test with no product bug, a kept medium review finding) → `debt`; (5) anything already on the roadmap gets only a single row with a link. For debt, value is read as **impact** (H/M/L); the entry has two extra fields, **Evidence** (file and extent, PR, incident, measurement; how often the code changes) and **Return condition**. Instead of Rejected, debt has the status **Accepted debt** (consciously not addressed) with a mandatory reason and return condition (gate, date or trigger); after the second deferral, debt expires into Accepted debt, not into Rejected. Accepted debt is not archived; when its return condition occurs, it goes to the next review. Rejected only when the boundary test shows the entry is not debt. **Inflow:** a kept medium review finding with no follow-up PR is recorded by the thread at merge as debt (status New) with a link to the PR; a deliberate shortcut is recorded by the thread in the PR where it was taken. Security findings are not.
- A note on terms: maintenance debt is not **architectural groundwork** for future products (5.3), which has its own ceiling.
- **Entry** (template 17.12): a summary table at the top (ID, title, type, status, value/cost, review by) and one section per idea below it. IDs are never renumbered or deleted; they have the form `IDEA-NNN`. Value (H/M/L) and cost (S ≤ 1 PR, M 2–4 PRs, L > 4 PRs or a new ADR with external review) are rough classes, not scores. **The owner records value and cost at the review**; triage fills in only facts (problem, conflicts, affected ADRs, earliest time) so that an AI estimate does not anchor the owner. An AI estimate and a recommendation belong only in the review brief (5.3), kept separate and labelled "AI estimate, not a decision".
- **Statuses:**
```
New ──triage──▶ Assessed ──owner review──▶ Selected → ADR NNN / roadmap
                   │                 ├─▶ Deferred (until a date or gate, max. 2×) ──▶ back to review
                   │                 │        └─ after the 2nd deferral without selection ──▶ Rejected ("expired without selection")
                   │                 └─▶ Rejected (reason; reopened only with a new argument)
                   └─▶ Merged (with IDEA-xxx, duplicate)
```
  - **New:** recorded, nobody has assessed it.
  - **Assessed:** the facts are filled in (by the coordinator; without one, by the thread when recording it); nothing has been decided. An assessed idea goes into the review brief no later than the second review after it was recorded.
  - **Selected:** the owner decided to turn the idea into an ADR (or a small roadmap task if it changes neither default behaviour nor the HLD). The entry links to the ADR; from then on it is tracked in the register, not in the backlog.
  - **Deferred:** has a review date or gate. "Waiting for data or an experiment" belongs here too (with a note on what for). An idea can be deferred at most twice; there is no extension after the second deferral. At the review after the second deferral, the owner selects or rejects it; if the owner does not decide, it moves to Rejected with the reason "expired without selection"; the coordinator (without one, the thread at triage) records this as applying the rule, not as a decision.
  - **Rejected:** with a reason; a rejected idea (including an expired one) is reopened only with a new argument (as with rejected ADRs).
  - **Merged:** a duplicate, with a link to the main entry.
  - **Accepted debt** (type `debt` only): consciously not addressed, with a reason and a return condition; for debt it replaces Rejected and expiry (see the Maintenance debt bullet).
- Selected, rejected and merged entries move to `archive/ideas-<year>.md` at the review or the monthly compaction (4.4); one row stays in the table.
- Cadence and decisions: section 5.3.

## 5. Planning

### 5.1 Phases and iterations
- Phase 1 is always **the smallest product that demonstrates value**, together with a way to measure that value. Infrastructure for scaling, cloud and plugins comes only after the value is proven, unless security demands it sooner.
- Each iteration has deliverables and an estimate in weeks; each phase has a gate.

### 5.2 Gates
- Criteria are **measurable, set in advance and achievable**. Statistical criteria state the sample size, the interval and who decides. If no choice of parameters can meet a criterion, the criterion is wrong, not the code. It changes only through a new ADR with a rationale, and the new thresholds are frozen before the next run.
- **The procedure for a failure is part of the pre-registration.** The pre-registration of a gate measurement also sets the **limits of a fix**: which method parameters may be corrected after a failure, how many further attempts, who decides and what the options are (a fix within the limits with a new measurement, a postponement, a change of scope). A fix within the limits is recorded in `docs/evaluation.md` with a commit **before** the new measurement and needs no new ADR. Anything outside the limits, and every threshold change, needs an ADR.
- Do not place a gate that needs people (raters, testers) before the beta those people will come from. **Recommended split:** Gate β (public beta) and Gate 1.0.
- **Gate β (template):**
  - a clean, hands-off installation on every supported channel, with a short time to first value (for example ≤ 15 min);
  - baseline quality under control (the statistical part of the metrics);
  - performance and memory on the target hardware;
  - conservative defaults wherever the model is not yet validated;
  - a green upgrade test;
  - no open high-severity security finding;
  - honest communication of limitations in the product, README and website.
- **Gate 1.0 (template):** full quality according to the pre-registration (including human ratings), at least two weeks of beta without blocking bugs, backup and restore with a guide and a test, diagnostics and support.

### 5.3 WIP rule and cadence
- **Until Gate β, at least 3 out of 5 PRs go towards validating value** (core features, evaluation, usefulness). Security and administration get fixes and gate items only. Measure it by the labels of **PRs merged in the last 14 days**.
- Architectural groundwork for future products gets at most 1 PR in 4–5, and that is a ceiling, not a target.
- **A weekly release train** on a fixed day, with patch releases only for security issues and blocking bugs, both before and during the beta. Fast code generation is no reason to release more often.
- **Idea backlog (4.5):**
  - **Triage** (the coordinator, continuously, by the weekly release train at the latest; without a coordinator, the thread when recording): every New → Assessed or Merged, facts only. The coordinator neither selects nor rejects and does not record value or cost.
  - **Backlog review** (the owner, once a month, target ≤ 15 min, combined with the monthly compaction 4.4): the coordinator prepares a brief (17.12) with at most 5 candidates (Deferred past their date first, then the oldest Assessed; at most 2 of them debt, in this order: first Accepted debt whose return condition has occurred, then higher impact at lower cost, then the older entry), for each first the facts, then a separately labelled estimate and a recommendation to select / defer / reject with the impact on WIP. The owner records value and cost and decides; the outcome is written to the backlog. The actual time of the review is recorded; if it repeatedly takes longer than 30 min, the number of candidates is reduced.
  - **An extraordinary review** at a gate (Gate β, Gate 1.0) and when capacity frees up (WIP below the limit, an empty queue of value work).
  - **Recommended selection cap:** at most 2 Selected per review, so selection does not break the WIP rule; this is the coordinator's recommendation, not a hard rule. Of these, at most 1 debt is recommended (within the cap, not on top of it). **Budget for small debt:** at a review the owner may approve a budget (for example 1 PR per iteration) for debt with cost S that changes neither behaviour, defaults nor security; within it the order follows the rule above, and the owner decides individually only on M and L debt. Until Gate β, debt counts towards PRs outside value validation and is taken only if it blocks a gate item, lowers upgrade risk or speeds up work on value (for example a flaky test in CI). An idea that conflicts with the "what we will not do" list (5.4) can be Selected only together with an ADR that changes the list.
  - **Only the owner decides.** A recommendation from the coordinator or an external reviewer is not a selection (as with ADRs).

### 5.4 What we will not do
An explicit list in the Plan and the roadmap, valid until Gate 1.0. Examples:
- a cloud version, an appliance, extra editions and distribution channels;
- a plugin architecture, localisation of the admin interface;
- new APIs or tools before Gate β;
- changes to AI behaviour outside the security core;
- new public support and documentation channels (a chatbot, a community) other than static docs and the support channels in section 11 (only through an ADR with a WIP assessment).

It changes only through an ADR.

### 5.5 Market and positioning
Before the beta, do a short market survey (verified sources, dated) and write an ADR on positioning: what the product is, what it is not, and what it runs alongside. The website, README and announcements follow it.

### 5.6 Minimal mode (first 4–6 weeks or until the first release)
To keep the process from overwhelming a single person, only a mandatory core applies at the start:

| Required from Day 0 | Deferred until Gate β (or the first external user) |
|---|---|
| project instructions, ADR register, roadmap, memory (index), idea backlog with a monthly review (4.5, 5.3), reservation register for migration numbers (section 9; without a coordinator the owner keeps it, or the thread records the number before its first commit), an adoption record for every methodology version within the scope of this table (14.1) | weekly dogfooding report |
| ADRs only for goal, positioning, licence, stack, security principles, data schema and default behaviour (always covering telemetry, remote control and default roles) | staging and canary, a release train with a `beta` channel |
| PR template with DoD, AI review, checklist on `security` PRs; one agent identity (3.1) | diagnostic bundle, support, the full runbook |
| CI: lint, types, tests, authorisation matrix, scan; migrations with schema versioning; N-1 → N upgrade test from the second release | restore test, fuzzing, benchmarks on hardware |
| source of truth (HLD, Plan, register, roadmap) in shared files; AI review with a cost limit | identity federation in CI instead of keys (a target after the beta, by Gate 1.0 at the latest; until then a key in one job with a limit and rotation) |
| HLD and Plan as a short skeleton (1–3 pages) | reviews other than for major architecture and gates |

The owner decides only on ADRs, merges and, once a month, the selection from the idea backlog; threads maintain everything else. Moving beyond minimal mode is a Gate β item.

## 6. Development cycle

### 6.1 From task to PR
1. The owner assigns a task. The coordinator hands it to a thread, and the thread gets a title that names its goal.
2. **Thread start:** load the current ADR register, roadmap, memory and the relevant parts of the HLD and Plan. The checklist states which state the thread starts from (date, latest ADR). Superseded and rejected ADRs are never implemented.
3. The thread posts a checklist of steps and creates a `claude/<thread>` branch. It gets migration and ADR numbers through a reservation (section 9). Tests derived from the ADR come first (mandatory for security and migrations), then the implementation.
4. **Small PRs:** aim for under 400 lines excluding tests (added and changed lines excluding tests, generated files, lock files and test data; documentation and migrations count), one thing per PR. A large change becomes a series of PRs in a clear order (A, B, C). For a series of PRs that depend on each other (stacked PRs, a test PR into the author's branch), the thread's brief sets the merge order, not a later collision. **Size exception:** exceeding the target is acceptable only when splitting would create a broken or unsafe intermediate state; the PR then has a "Size exception" section (lines excluding tests, why it cannot be split, which parts the review must read together), and both the AI review and the owner assess it. Repeated exceptions (more than 1 in 10 PRs) are a reason to change how work is split, not the target. If the thread is losing track or nearing context compaction, finish the PR with a smaller scope and continue in a new thread with a handoff note (section 2).
5. The PR follows the template (section 17.3), with the **definition of done** filled in and a label (`value`, `analysis`, `gate-beta`, `security`, `infra`, `docs`).
6. CI is green. A red main blocks every merge except the fix.
7. **AI review** by a different session runs as a status check. A `security` PR also gets an **owner review against the checklist** (section 17.4).
8. The owner squash-merges, or the thread does so on the owner's explicit instruction in the thread (approval from a reviewer or the external reviewer does not count).
9. The thread updates ADR status, the roadmap and memory, and closes only once the PR is merged.

### 6.2 Definition of done (every PR)
- ADR status in the register and in the ADR file matches the code;
- a changelog entry as **a separate fragment** (`changelog.d/<PR number or branch>.<type>.md`, type added/changed/fixed/security/upgrade) rather than an edit to `CHANGELOG.md`, so parallel PRs never compete for the same lines. `release prepare` merges the fragments into `CHANGELOG.md` (section 10). Behaviour or schema changes add an upgrade fragment (the upgrade note);
- tests: positive and negative; forbidden cases for security changes; migrations and an upgrade test for schema changes;
- for a calculation change (`analysis` label): an output-equivalence test, or an evaluation with its result in `docs/evaluation.md` (section 7);
- security impact: yes/no and why;
- affected documentation (docs, README, website) is updated, or a website task is filed for the release;
- no secrets, internal addresses or personal data in the repository.

### 6.3 Commits and branches
- Signed commits under one agent identity (section 3.1): through a connector or the API, or with the container's default identity, but only if a test PR proves that both author and committer are the bot and the signature is Verified (section 3.1); otherwise only through the connector or the API. Commit messages are in English, in the form "area: what and why".
- Commits that break the ruleset's rules (unsigned, a different pusher) are not fixed by rewriting history without the owner's decision; the options are a one-off exception under section 3.2 (step 3) or a new PR.
- **A reviewable last push by the bot.** Before approval, the PR's last pusher is the bot account and the last push contains a real file change. "Update branch" (merging `main` with the button) and the owner merging another session's PR into the PR branch do not count as a reviewable push; the branch is therefore updated against the base by the bot (merging `main` with a bot commit) or a merge queue, never by the owner with the button: the owner would become the last pusher and the "approval of the most recent push" rule would block their approval. A PR with another session's tests is merged into the author's branch by the bot (the code author's thread), never by the owner, and before the code author's last commit with a real change. Enforcement: a `last-pusher` check (a script from the base branch) verifies the pusher of the head commit through the API where the platform allows it; a test PR verifies the reliability of that data when it is introduced (section 3.2).
- No force pushes to other people's branches. When a push is rejected, merge the remote branch rather than rebasing.

### 6.4 Independent review
- **AI review:** a separate session with an adversarial brief and none of the author's context. It gets the diff, the ADR and the checklist, but not the author's reasoning, and is ideally a different model. It outputs findings with severity and location, and the check fails on any high-severity finding.
- **The review runs from the base branch.** The review script, its brief, its dependencies (a lock file) and the workflow that can see the key run from the target branch (`main`), never from the PR's code. A PR therefore cannot weaken its own review or read the key. The PR text and the diff go to the model as data (in separate fenced blocks), and the model's output is escaped in the comment and annotations. The PR that introduces the review fails its own review by design; the owner reviews it.
- **The owner always reviews CI changes.** A PR that changes `.github/` (workflows, templates, CODEOWNERS), the review or release scripts, or the rules of the checks is reviewed by the owner whatever its label, just like a `security` PR; otherwise an author could edit the checks that watch it. Enforcement: thread PRs are opened by a bot account (section 3.1) and CODEOWNERS requires owner review on these paths. When threads open PRs under the owner's account, this cannot be enforced technically (a confirmation in the PR could be written by the thread itself), so it is a process rule and the owner works through checklist 17.4 as for a `security` PR.
- **Fail closed, and switch off only explicitly.** A missing key, an answer outside the schema or a high-severity finding always fails the check. When the limit runs out, the API fails or the review times out, the check fails for `security` PRs and for PRs that change `.github/` or the CI scripts; other PRs pass **with a prominent warning** (a neutral or warning state and a comment saying "review did not run – limit/outage") so one exhausted credit does not stop documentation and ordinary PRs. The review can be turned off only by an explicit switch (a repository variable such as `REVIEW_OFF=true`) that the owner sets and that shows in the log. In both cases the fallback below applies.
- **Acknowledged risk.** When AI review keeps reporting a high-severity finding about something the owner has consciously decided otherwise (for example a scope explicitly deferred to another ADR), the owner may acknowledge the finding. The record contains the finding's identification (path or area and category, not the exact wording, which changes between runs), a link to the ADR or the owner's message, and its validity (only the head commit at which it was recorded; a new push cancels it, and the owner acknowledges it again if the reason still holds). An acknowledged finding is still shown in later runs as "acknowledged risk (ADR NNN)" but does not fail the check; any other high-severity finding fails it. Rules: only the owner records an acknowledgement, and the review script from the base branch **verifies this through the API** (who added the label or comment, or the owner's approving review), not by the presence of text; an entry by a thread or the bot has no effect. The script filters acknowledged findings, and the reviewer does not know about them (independence). For `security` PRs and CI changes, an acknowledgement does not replace checklist 17.4. The number of acknowledgements is a metric (section 15). **Upper limit:** more than 5 in total (acknowledged risks + single-PR switch-offs) per calendar month in a repository means the review brief must be adjusted or the reviewer replaced (the owner decides, recorded in project memory); the review script or the coordinator counts them from the label history. **Precondition:** acknowledgements and the single-PR switch provide protection only if the agent holds no owner credentials (section 3.1); otherwise a thread could record them itself and both safeguards fail. They are therefore introduced only after the one-identity test PR. **Until the mechanism is in place** (adoption, 14.1), the owner records the conscious decision in the PR and the ADR, and the thread mentions it in the PR description; the review is not repeated because of it. Accepting a risk (including an acknowledged risk) requires evidence under section 8.
- **Switching off for a single PR.** Besides the global switch, the owner has a switch for a single PR (for example a `review-skip` label). The script verifies through the API that the owner added it, and it applies only to the head commit at which it was added (a new push cancels it). Use it when the review cannot be run for this PR or is plainly unreliable. When the issue is a single finding about a conscious decision, an acknowledged risk takes precedence (the review keeps running). The fallback below applies.
- **The global switch** is only for an outage or an exhausted limit at the provider: when on, it posts a warning on every PR, the times it is switched on and off are recorded in the history, and switching it back has a deadline (for example 24 h) and is an item on the owner's checklist. **The global switch does not affect `security` PRs or CI changes:** for them the check still fails during an outage, and the owner uses the single-PR switch with the fallback (full checklist, 24 h delay).
- **A budget of AI review rounds.** An adversarial review finds something new in every round and does not converge without a stopping rule. A **round** is a review run on a new head commit that follows an author commit, when the previous run reported a medium or high finding; updating the branch from the base (a merge commit by the bot or the merge queue) and a repeated run on the same head do not count as rounds. The review script counts rounds (not the thread) and prints the budget status on every run. The default is at most **3 blocking rounds** (2 for PRs under 100 lines excluding tests); from the next round the script turns medium and low findings into non-blocking comments. **A high-severity finding always blocks**, except for an acknowledged risk and a single-PR switch-off (above); the budget never applies to it. For `security` PRs and CI changes, medium and low findings become non-blocking after the budget runs out, as for other PRs, and the owner assesses them before the merge in checklist 17.4 (part B). A medium finding the author does not fix goes into the PR section "Review findings kept" with a reason, or into a follow-up PR; a medium finding about confidentiality, integrity, authorisation or secrets is kept only with evidence under section 8. The owner may reject keeping a finding: it is then fixed even after the budget runs out, and the owner does not approve the PR until then. Repeated new medium findings of the same kind are a reason to adjust the review brief, not to add a round.
- **Human review of `security` PRs** uses checklist 17.4:
  - in single-model mode, the full seven points (about 10 minutes);
  - in two-model mode, a short version (points 1, 2, 5 and 7, about 5 minutes);
  - the full version still applies whenever a PR adds a new network path, a new role or a new source of secrets;
  - part B (kept findings and accepted risks, about 2–5 minutes) in both modes whenever the PR has any. For other PRs with an accepted risk, the reviewer (17.5) and the owner at merge check the evidence.
- **An independent negative test:** every `security` PR has at least one negative test not written by the code's author (a third session or the owner), following the pattern in section 7 and brief 17.11.
- **No `security` PR is merged without the checklist.** If the owner puts it off, the PR waits; there is no "merge now, check later".
- **Fallback when AI review is unavailable, technically broken or switched off by the owner (globally or for a single PR):**
  - a non-security PR may go in with a note from the owner in the PR;
  - a `security` PR goes in only with the owner's full checklist and a 24-hour merge delay, and the AI review is run once the check is back;
  - for a new network path, role or source of secrets, the owner decides whether to wait longer (typically until review is restored).
- **An unreliable reviewer** (one that keeps raising false alarms or misses bugs that the negative tests catch) is replaced, or its brief is reworked.
- **A periodic security review** at the end of each phase covers the threat model, findings F1…Fn with severity, and a plan. A high-severity finding blocks the gate.
- A review by the same session that wrote the code does not count.

### 6.5 AI review costs
- **A separate account or workspace at the model provider** used only by CI, with a **hard monthly spending limit**. The key from that workspace is used for nothing else. Reaching the limit never lets PRs through silently: `security` PRs and CI changes fail, and other PRs pass with a prominent warning (section 6.4).
- **A cheap model for ordinary PRs** by default (a small model is enough for an adversarial read of a diff). **A stronger model or higher effort** always for: the `security` label; PRs over ~300 lines excluding tests; changes to `.github/`, the CI scripts, migrations and authentication or authorisation code. A random sample of other PRs (for example 10 %) complements this and shows what the cheap model misses; a sample alone is not enough as the criterion. The model and effort are repository variables, not hard-coded.
- **Token and cost output** on every run (in the PR comment or the job summary): input and output tokens, the model and an estimated price. The monthly total is a process metric (section 15).
- **Limited input:** leave out generated files and lock files, and cap the size; above the cap, review only the affected parts and say so.
- Turning the review off for cost reasons happens only through the owner's explicit switch (section 6.4), never by deleting the key.

## 7. Testing and quality

| Layer | What | When |
|---|---|---|
| Static analysis | linter, formatter, type checks, import contracts (architectural boundaries) | every PR |
| Unit | logic, calculations, parsing | every PR |
| **Negative and authorisation** | a matrix: every route/API/tool × role × missing and forged headers/identities → expected result (fail closed) | every PR (mandatory from the first route) |
| Contract | against the real external system in a container (not just a mock) | every PR |
| Smoke | the full stack in CI (compose/add-on), first start, health | every PR |
| **Upgrade** | the last released version (N-1), installed the way a user installs it, with data → upgrade to N following the docs: migrations, data preserved, login and tokens work | **from the first release:** every PR that changes the schema or the installation, release PRs; a required check |
| **Restore** | backup → restore into a clean installation → verify | release PRs, before Gate 1.0 |
| Golden tests | reproducible results (same IDs and scores) across refactoring | PRs that change calculations (as an output-equivalence test it is a required check, rule below) |
| Property/fuzz | query parser, filters, guards | ongoing |
| Performance | benchmark on target hardware (CPU, peak memory) | PRs that change calculations, releases |
| Quality evaluation | synthetic data with known ground truth, public datasets (downloaded from a manifest, never in the repository), pre-registration, human ratings | nightly runs, calibration rounds; before merge for `analysis` PRs (rule below) |

Rules:
- Tests are written by a different session from the implementation, or at least before it, from the ADR. Tests that the author writes after implementing get the same AI review as code, which checks whether they test the requirements or merely the implementation.
- Nightly runs store metrics only (as an artifact with the commit), and numbers in documentation come only from there.
- Lessons from real-world operation become regression scenarios.
- **Upgrade test from the first release.** As soon as 0.1.0 is out, CI has a job that takes the highest stable tag as N-1 (not a hand-picked version). Before the first release, a clean installation and migrations from an empty database are enough. Putting it off "until there are more versions" means writing it later on top of a dozen untested upgrade paths.
- **A calculation change only with an evaluation** (for products with analytics or AI output). A PR that changes the calculation of an analytical output or its default parameters (thresholds, windows, caps, data selection) carries the `analysis` label:
  - **always required:** an output-equivalence test, or an evaluation on synthetic data with known ground truth; **additionally a public dataset** (from a manifest, never in the repository) for a change of default parameters, a new method, or where an analytics methodology ADR requires it;
  - **a change that does not alter results** (refactoring, performance) needs only an output-equivalence test: base and head produce the same output on a fixed synthetic set (same IDs and scores). The claim "results do not change" is thus verified mechanically, not taken on trust;
  - **the procedure for a failure in advance:** the pre-registration sets the limits of a fix to the method in case the result misses the threshold (section 5.2);
  - **thresholds in advance:** the criteria (thresholds, sample size, **tolerances** for non-deterministic calculations and floating point: absolute and relative, IDs and discrete scores exact) live in a machine-readable criteria file; a tolerance is a threshold too. The equivalence test uses a fixed seed and stable ordering;
  - **result with the commit:** an entry in `docs/evaluation.md` (commit, run ID, dataset version, sample size, result against the threshold); without it the PR is not merged.
  - **Enforcement:** CI fails when a PR changes calculation paths (listed in `.github/analysis-paths`; analytics defaults belong there) without the `analysis` label. A required `evaluation` check runs from the base branch: identical output → it passes; a difference → it requires an entry for the head commit, verifies that the run ID exists as a CI artifact for the same commit, and compares the result with thresholds **read from the base branch**. The criteria file and the path list have the owner in CODEOWNERS; a threshold change is merged separately **before** the PR that has to meet it (thresholds changed in the PR have no effect). The synthetic set runs in every CI run, the public dataset in a manually triggered or nightly workflow on the head commit; the merge waits.
  - **No exceptions:** the check has no switch and no "the owner agreed in the PR". An urgent calculation fix goes through a new ADR that adjusts the thresholds, then a follow-up PR.
  - **Phased introduction:** until Gate β, or until the first `analysis` PR that changes default parameters (whichever comes first), the rule alone, checked by the owner through the PR template (an entry in `docs/evaluation.md`), is enough; the `evaluation` check is required from Gate β at the latest.
- **The independent negative test pattern** (brief 17.11):
  - it is written by a session other than the code's author, with none of the author's context: from the requirement (ADR, description of behaviour, checklist), not from the implementation or the author's tests; it uses the code only through its entry points (main function, CLI, HTTP, tool);
  - it tests the real entry point against a fake environment (fake API, fake model, fake platform) and covers every fail-closed path as well as the permitted exceptions;
  - for rejections it checks **the specific deliberate rejection** (message, code, state), not just a non-zero exit code, so that a crash does not count as a rejection;
  - gaps it finds are recorded as **strict xfail** with a finding ID and a link to the ADR (nothing is deleted or fixed in the same PR), and each is run with `--runxfail` to verify that it fails for the right reason; the fix removes the xfail **in the same PR** (a strict xfail fails CI on an unexpected pass, so this cannot be forgotten). **Marker order and ownership:** (1) the test PR is merged into the author's branch right after the tests are reviewed, before the findings are fixed; (2) the author of a fix removes the xfail marker of the finding it fixes in the same commit as the fix and changes nothing else in the test; (3) if the fix gets ahead of the test merge, the test author removes the marker in the test PR before the merge (one commit, no new round of test review), and the test PR is still merged into the author's branch before the code author's last commit (6.3); (4) only the test author changes a test's expectations (assert, count, behaviour); if their thread is no longer active, the owner decides (or assigns a new test thread). A commit that removes a marker changes only the marker in the tests; AI review verifies this and reports any other test change as a medium finding. An owner decision that changes the required behaviour is passed to the test author at the same time as to the code author. Enforcement: `xfail_strict = true` in the test configuration and a CI lint that rejects an xfail without `strict`, without a `reason` carrying the finding ID, or with a generic `raises=Exception`;
  - **mutation check:** it deliberately inserts bugs into a copy of the code (fail closed → fail open, a dropped condition, a swapped status code, a missing path check) and verifies that the tests catch each one. The list of mutations and the result are reproducible (a script or a CI artifact), because a review cannot verify them from the diff;
  - the PR targets the author's PR branch and is merged before it; AI review judges it as code (looking for tests that cannot fail).

## 8. Security

- **A threat model** before the first network service (STRIDE, assets, trust boundaries), updated at the end of each phase.
- **Fail closed** everywhere: a missing identity, role or header means rejection. The server checks the role on every action.
- **Least privilege:**
  - an internet-facing service holds no secrets it does not need;
  - database roles are separated (for example, the audit role is INSERT-only);
  - services get no outbound network access unless they need it;
  - credentials for data sources live only in the ingestion service.
- **Sessions and tokens:**
  - short-lived access tokens (≤ 60 min), refreshed against a server-side session;
  - sessions stored in the database, with "sign out everywhere";
  - one-time bootstrap codes (hash only, short validity);
  - a hard-coded consent screen.
- **Audit** every call to a sensitive tool, and keep secrets out of the logs.
- **Secrets:** generated at installation, stored separately, rotatable; never in the repository, memory or logs. In CI, the target is no stored secrets at all (identity federation, section 3.2).
- **Supply chain:** signed images (cosign), pinned dependencies and actions (digest, SHA), Trivy/CodeQL, an SBOM, and `SHA256SUMS` on releases; installations reference images by digest.
- **Coordinated disclosure of a finding.** A high-severity finding that a public test or description would reveal before it is fixed does not go into the public repository: the description and the test are kept in private storage (a private project folder or the platform's security advisory), the fix is written by a session other than the test's author, and the test is added to the fixing PR. Disclosure (test + description) happens with the fixing PR at the latest, exceptionally within 14 days after the fix is merged; a longer embargo only by the owner's recorded decision. If the finding could have leaked a secret, the owner decides on rotation.
- **Evidence for an accepted risk.** The trigger is **accepting a risk**: keeping a finding, accepting it within limits or as a residual risk, an acknowledged risk, and **lowering the severity** (a decision by the author or the owner to keep a finding at a lower severity than the review gave; variation in the review's rating between runs does not count). Required for high and medium findings; recommended for low ones, and the owner may ask for it. **The review sets the class of the finding**; when in doubt, the stricter regime applies, and a change of class by the author counts as lowering the severity.
  - **Confidentiality, integrity, authorisation, secrets** (including fail-open in authorisation): the evidence must (a) list every place that reads or writes the protected data or permission, (b) back each with a test or a permission (grant, role), and (c) include a test that pins the list, so that a new place fails CI. Anything guarded only by order or convention in the application code is stated as a caveat and either gets a test or goes into the residual risks.
  - **Consciously deferred scope** (typically an acknowledged risk): **evidence of limited impact** – who, through which path and what they can do, what limits it, and a test of the boundary.
  - **Other classes** (availability, a missing test, logic with no effect on data): a rationale and a test or a follow-up PR.
  - Without the evidence the risk is not accepted and the severity is not lowered; the obligation cannot be avoided by reclassifying or by not claiming that the finding is unexploitable.
- **Public AI channels** (a documentation chatbot, AI answers in a forum or community): the channel may see only published content (public sources of the latest release); its corpus is built automatically from public sources, and CI scans it for secrets and internal details. A user's question is untrusted input (prompt injection): the channel has no tools that write and no access to non-public data. Query logs only as far as necessary, with retention and no additional personal data; a cost limit and rate limiting.
- **Security claims** in `docs/security.md` match the code exactly ("what we guarantee and what we don't"). Planned features are never described as done.
- AI output: a fixed core of rules in code (what the model must never do), user settings stored locally only, and nothing injected into the prompt remotely.

## 9. Data, schemas and migrations (from day one)

- A schema version table for every database or component. **Migrations live in one place**, are numbered and forward-only, and run with a single command in an init step before the services start, under an advisory lock.
- **Migration numbers across parallel PRs:** a migration number in a PR is provisional; before merging it must be unique and consecutive against the current base (whoever merges second renumbers and adjusts the upgrade test). Enforcement: a `migrations` check from the base branch combines the migrations of head and `main` and fails on a duplicate or missing number; the "branch up to date with base" ruleset (or a merge queue) makes sure it runs against the current `main`; the branch is updated by the bot with its own commit or by the merge queue, not by the owner with the "Update branch" button (section 6.3).
- **Number reservations.** Whoever assigns threads (the coordinator; in minimal mode without a coordinator, the owner) gives the thread a migration number from the shared reservation register (per component) and reserves an ADR number in the ADR register (a RESERVED row); the thread does not pick a number itself. Reserve at the start, or as soon as the thread finds it needs a migration or an ADR, always before its first commit containing it. One person or the coordinator writes the register (serially); without either, the thread writes the number itself, reads the file again after writing to check that nobody else holds the number, and only then uses it. A reservation lapses when the thread closes without a merge: the migration number is released and assigned to the next thread (it was never on the base, so no gap appears); the ADR number stays in the register as "lapsed". Tests find a migration by name or label, not by number. The `migrations` check remains a safeguard for when a reservation fails.
- If the database is newer than the code, startup is refused with a clear error. Destructive changes take two steps across two minor versions: the first stops using the old structure and ships an upgrade note, the second removes it. The upgrade test covers the path across both versions.
- The N-1 → N upgrade test runs from the first release (section 7), and `release prepare` refuses a release whose schema version changed without an upgrade note.
- Rolling back means restoring a backup (documented and tested). The upgrade note recommends taking a backup before upgrading.
- Plan major database upgrades before they are needed.
- Bind data to the identity of its source, so data from different instances cannot be mixed. Data export and import are product features, not manual procedures.

## 10. Release and distribution

1. A `release prepare X.Y.Z` script updates the version in every manifest, merges the fragments from `changelog.d/` into `CHANGELOG.md` and deletes them, updates versioned docs, and checks for an upgrade note when the schema changed. It produces a release PR, which goes through CI (including the upgrade test) and is merged to a green main.
2. The owner signs and pushes the tag. The release workflow verifies the signature, promotes the images built on main (no rebuild), and attaches the artifacts, `SHA256SUMS` and signatures.
3. **Canary:** the owner's installation runs on the `beta` channel for 24 hours before `stable`. Staging updates automatically.
4. Verify the release: install from the artifact by following the docs, then run a smoke test.
5. SemVer. Before 1.0, a minor release may include breaking changes only if the release notes open with an upgrade note.
6. User installation needs as few prerequisites as possible, for example only Docker and curl, with a release archive instead of a git clone.

## 11. Operations and support

- **Staging** with a fake data source (replaying synthetic data) from every release.
- **A weekly dogfooding report** from the owner's installation: processing lag, data growth, peak memory, log errors, job durations, and results from the product's core. Trends, not just the current state.
- **A diagnostic bundle** from the admin interface (version, edition, configuration without secrets, health, the last 24 h of redacted logs, data statistics) that a tester can produce within two minutes.
- **Support:** issue templates (bug, installation, output quality), Discussions and a support email. During the beta, the response target is 48 **working** hours, with an auto-reply along the lines of "received, I'll get back to you by …".
- **Telemetry** is opt-in, minimal and documented, and off by default.
- **Notices about new versions** and security fixes in the admin interface (signed, with no effect on behaviour).
- **Runbook and continuity:** releasing without the main machine, recovering keys and accounts, rotating tokens, handling incidents, and an offline backup signing key. The test: "ship a release without the owner's main machine".
- **Bus factor:** CONTRIBUTING, architecture in the docs, and "good first issues" by the start of the beta.

## 12. Website, documentation and communication

- The README and website state the **positioning, supported platforms and clients, hardware requirements and known limitations** (a *Known limitations* section). They are updated with every release that changes any of these (a task in the release PR).
- Docs are in English (plus localisations as the audience requires), with step-by-step guides verified on a clean installation.
- Screenshots and examples use synthetic data only and are labelled as examples.
- Internal documents (analyses, personal infrastructure, market research) never go into public repositories.

## 13. Working rules for AI

### 13.1 Do
- A thread's brief states the goal, the context, what is out of scope and the expected output; for a series of PRs, also the merge order. One thread = one task.
- A thread starts with a checklist and ends by updating ADR status, the roadmap and memory.
- Write security and migration tests from the ADR before the implementation.
- Numbers in documents come only from measurements with a commit and a run; label estimates as estimates.
- **Claims about state** (what a branch, tag or release contains, a file name, a configuration, what is deployed) are made only after checking the current source, with a link (file:line, commit, tag, command output). **The current source** is a file, command or API read in this session; memory, the conversation context and a message from another thread are not. Without a check, the claim is labelled "estimate, unverified": a quick answer is still possible, it just does not pass for a verified one. This applies to the coordinator and to memory entries too: state in memory carries a date and a source.
- A thread does not implement an idea outside its brief, but records it in the idea backlog (4.5).
- Code is never reviewed by the session that wrote it.
- Before a major decision, prepare a self-contained brief and get an external review (section 14). Present the outcome to the owner as a proposal, and adopt it only after their explicit "yes".
- Write everything lasting (decisions, status, HLD, Plan) to files in the turn it emerges; leave nothing only in the chat.
- Clean up files and memory regularly (once per phase): move superseded items to the archive and add status headers.

### 13.2 Anti-patterns (from practice)
| Anti-pattern | Symptom | Safeguard |
|---|---|---|
| Pace outrunning value | dozens of PRs into infrastructure, none into validating value | WIP rule, labels, a weekly check of the ratio |
| Correlated errors | the same model's mistake in both the code and its tests (for example a fail-open check) | AI review by a different session, negative tests, the human checklist |
| Decision drift | an ADR still "proposed" but already shipped; a stale README | DoD, checking the register at release |
| Invented numbers | a document full of "results" that nobody measured | only numbers from runs with an ID |
| Moving the gate after measuring | the criterion is adjusted when the numbers miss it | an ADR, plus thresholds frozen before the next run; the `evaluation` check reads thresholds from the base branch (section 7) |
| Decisions made on the fly | style, telemetry or remote control switched on by default without an ADR | an ADR before default behaviour is implemented |
| Premature architecture | plugins, cloud and multi-tenancy before the first user | a budget of 1 PR in 4–5, the "what we will not do" list |
| Heavy default installation | an enterprise stack on weak target hardware | a "time to first value" gate and stated hardware requirements |
| Changing identity in the container | unsigned commits, blocked merges | never override the identity |
| Upgrades without tests | idempotent SQL at startup instead of migrations; an upgrade test only after a dozen releases | schema versions from the first line of data, an N-1 upgrade test from the first release |
| Context poisoning | a thread implements a stale or rejected ADR, or cites superseded decisions | thread start from the current register and roadmap, limited thread length, a handoff note |
| Shared model blind spot | the author and the reviewer (even from different model families) miss the same authorisation or secrets bug | a negative test from a third party, the human checklist on `security` PRs, the authorisation matrix in CI |
| Process overload | the owner cannot keep up with reading artifacts, and decisions keep slipping | minimal mode (5.6), memory compaction, deciding only on ADRs, merges and the monthly backlog selection |
| Source of truth in the chat | the HLD or decisions live only in project knowledge or chat history, and vanish when the chat is deleted | HLD, Plan, register and roadmap in shared files from Day 0, a backup of the folder |
| A PR edits its own check | a change to a workflow or review script weakens the check that judges that same PR | review from the base branch; the owner always reviews `.github/` and CI scripts (CODEOWNERS) |
| Uncontrolled review costs | every PR reviewed by a strong model with nobody knowing the cost, or a silent switch-off once credit runs out | a separate workspace with a limit, a cheap model, token and cost output, switching off only explicitly (6.5) |
| Long-lived keys in CI | API keys and passwords in secrets with no rotation, available to several jobs | identity federation (OIDC) as the target; until then one job, the narrowest scope, rotation |
| Changelog conflicts | parallel PRs compete for `[Unreleased]`, conflicts are resolved by hand, entries get lost | fragments in `changelog.d/`, merged at release |
| Approval from AI | a thread adopts a change because the external reviewer or a PR reviewer wrote "you can adopt this" | only the owner's explicit "yes"; a review is input (principle 1) |
| Two agent identities | the bot opens the PR, but pushes and commits go under the owner's account: unsigned commits, the owner as the last pusher, a blocked merge, an agent with admin rights | one agent identity, the owner's credentials outside the agent's environment, a test PR (3.1) |
| Ruleset without a migration | after a new rule is switched on, open PRs can be neither approved nor merged; they have to be reopened or the rule switched off temporarily | introducing a ruleset as a migration (3.2) |
| Review overrules the owner | AI review keeps repeating a high-severity finding about the owner's conscious decision; the only way out is to switch the review off | acknowledged risk with a link to an ADR (6.4) |
| Global kill switch | the review is switched off for every PR because of one PR; the switch stays on | switching off for a single PR, a global switch with a warning and a deadline (6.4) |
| A test that cannot fail | a negative test counts a crash as a rejection; nobody has checked that the tests catch bugs | checking the specific rejection, a mutation check (section 7) |
| Calculation change without evaluation | a PR changes a window, threshold or method and passes with unit tests written by the same model | an `analysis` label enforced by paths, an `evaluation` check from the base branch, an output-equivalence test (section 7) |
| The owner as last pusher | the owner merges tests into the PR branch or uses "Update branch"; the last-push rule then blocks their approval | a reviewable bot push, merge order, a `last-pusher` check (6.3) |
| Colliding migration numbers | two parallel PRs add a migration with the same number; the error shows only at upgrade, or numbers are rewritten by hand in several places | a number reservation at thread start, a `migrations` check against the current base as a safeguard (section 9) |
| Copied ruleset | a new repository requires checks that do not exist in it (blocking everything), or a required check from any source | a ruleset following the repository's workflows, source Actions, a test PR (3.2) |
| Endless review | every push triggers a round with new minor findings; the owner reads five rounds | a round budget, high findings always block, kept findings with a reason (6.4) |
| Disclosed gap | a strict xfail in the public repository reveals a high-severity finding before the fix | coordinated disclosure (section 8) |
| Floating methodology | the project reads the methodology from `main` or the latest version; its rules change without a decision, and work in progress follows rules it did not start with | a pinned version, upgrade only after a gap analysis and with the owner's consent (14.2) |
| Methodology without adoption | a new methodology version introduces enforced rules, but no mechanism runs in the project and threads cite the rules as enforced | an adoption record rule → status for every version, a metric of plans past their date (14.1, 15) |
| xfail markers across sessions | a fix gets ahead of the test merge, XPASS(strict) fails the test PR's CI, followed by messages and more rounds | marker order and ownership (section 7) |
| Absence of evidence as evidence | "I found no path" as the reason to accept a risk or lower a severity | evidence for an accepted risk by class of finding (section 8) |
| State from memory | an answer about a repository, release or deployment from the conversation context or memory; the inaccuracy is written to memory and spreads | verify in the current source with a link, otherwise "estimate, unverified"; state in memory with a date and source (13.1) |
| Out-of-scope idea implemented without an ADR | a thread extends its task with its own idea and changes behaviour without a decision | record it in the idea backlog, selection by the owner only (4.5, 5.3) |
| Idea only in the chat | an idea stays in a conversation or handoff note and gets lost | an idea backlog in the shared files (4.5) |

## 14. External reviews

- **When:** a full review by a different model for major architectural decisions, the concept and the methodology. A **minimal review** before Gate β and Gate 1.0: a brief following 17.7, sent to a new chat (a different project or a different model), plus the owner's own review.
- **Where:** always a new chat with no history of earlier reviews; otherwise the reviewer ends up judging its own conclusions.
- **How:** a self-contained brief, since the reviewer has no access to the project. It covers the purpose, goals and constraints, architecture, current state, decisions, gates, numbers, risks, the author's own review and questions, and leaves out internal details.
- The reviewer returns a verdict per point (accept, revise or reject) and answers the questions. The author then writes a **follow-up** covering:
  - where the two agree;
  - where they differ, with a synthesis;
  - what is already in progress;
  - proposed changes, each with severity, cost and a measure.

  The owner decides, and the outcome is recorded as an ADR. **The reviewer's verdict is not approval:** not even "accept" or "you can adopt this" in a review replaces the owner's explicit "yes", and until then the thread changes nothing.
- The reviewer is a different model from the author, and for major matters ideally also a person.

### 14.1 Changes to the methodology itself
Proposals for change are kept in the idea backlog with the type `methodology` (4.5); they can be submitted at any time, the backlog only records them.

**When to propose a change** (at least one of these):
1. **A recurring problem:** the same kind of error, delay or risk has shown up in several threads or PRs, and the existing rules did not cover it.
2. **A new anti-pattern:** a failure mode with a practical impact that is not in section 13.2.
3. **A change in tools or constraints:** a new capability or limitation in Claude, GitHub, CI or the model provider that changes costs, security or throughput.
4. **After an external review or a gate:** as part of the follow-up to a review of the concept or methodology, and after Gate β and Gate 1.0 close.
5. **The owner asks:** a rule gets in the way or is missing.

**Version numbering** (MAJOR.MINOR.PATCH; the owner decides the level, the author proposes it; a doubt raised by anyone, whether the author, the check or the owner, means the higher level). Product versioning is covered separately in section 10.

| Level | When | Procedure |
|---|---|---|
| **MAJOR** (X.0.0) | a closed list only: a rule reversed (what complied so far is now a breach); a rule or section that can be referenced removed or merged; sections renumbered (except section 18 and the change log, which change with every version); the core that cannot be switched off weakened or narrowed; the wording of a principle changed; the licence of an already published version changed. For a weakened core, MAJOR is a chosen signal, not an incompatibility. | the full procedure below; an adoption record that converts statuses and references |
| **MINOR** (x.Y.0) | any other change of meaning: a new rule, mechanism, template, anti-pattern or metric, a new principle at the end of the list, a new subsection without renumbering the others; **relaxing** a rule (what complied so far still complies) and **tightening** one (existing compliance may not be enough; the project records the status as manual or planned); **extending the core that cannot be switched off**, always with an explicit note "extends the core that cannot be switched off" in section 18 and in the adoption record (new core items only with the status in place or manual) | the full procedure below |
| **PATCH** (x.y.Z) | no change to the rules or their meaning: typos, grammar, style, links, formatting, a corrected number or date in an illustrative example; a mismatch between the Czech and English versions only when the correct wording follows from section 18 or the brief of the accepted version (the change-log line then names the rule and the language, for example "EN 6.4 aligned with CZ"). Limits, time limits, thresholds and counts in rules (for example 400 lines, 24 hours, the round budget, 5 a month) are never a PATCH. | a PR with both language versions; a session other than the author receives the diff without the author's reasoning and records the result in the PR with a list of the changed sentences ("no change in meaning", otherwise MINOR); the owner's merge is the acceptance; no external review, archiving or adoption record; a new number in the header, a line in the change log and in `CHANGELOG.md` |

- The file name carries only MAJOR.MINOR; a PATCH edits the file in place, and the full version is in the header and the change log. At a MINOR or MAJOR, the latest PATCH of the line moves to `archive/` (its header names it). Every accepted version has an annotated, signed tag `vX.Y.Z` on its merge commit in the repository (created and pushed by the owner).
- A change only to the README, `CHANGELOG.md`, the licence file without a change of licence, or the repository structure does not change the version (they are not the text of the methodology).
- References ("MOST X.Y", "MOST 6.1") need only MAJOR.MINOR; without the PATCH they mean the latest PATCH of the X.Y line, and within a project its pinned version (14.2). "PRCAT 1.0–1.4" denotes the same versions 1.0.0–1.4.0 under the earlier name and remains valid in adoption records and references. **The adoption record states the full version X.Y.Z** (or the tag) it was based on.
- The external review of a MINOR or MAJOR also receives the cumulative diff since the `vX.Y.0` tag of the previous line (all its PATCHes), to catch meaning that drifted in small steps.
- Draft wording carries the suffix `-draft.N` (for example `1.5.0-draft.1`); N increases with each wording handed to external review or copy-editing. A draft is not merged into `main`, which holds accepted versions only; the suffix is removed on acceptance. For public comments, the owner may mark a draft with a signed tag `vX.Y.Z-draft.N` on a commit of the draft branch (a GitHub pre-release stating the deadline and where to comment); such a tag is never a version to pin.

**How (MAJOR and MINOR):** a short brief (problem → proposed change → impact on the owner → alternatives) → an external review in a new chat, ideally in the reviewer's own project → adoption only after the owner's explicit "yes" → an entry in the change log (version, date, status, changes) and the previous version archived.

**Required outputs of every new MAJOR or MINOR version for the methodology's author:**
- a file with MAJOR.MINOR in its name (for example `<name>-v<X.Y>.md`); the previous version moves to `archive/` unchanged; the history of changes in the methodology's `CHANGELOG.md`;
- a Czech and an English version with the same section structure and the same content (the English version is created or updated in the same change, not later);
- both language versions go through **stylistic copy-editing** (clarity, terminology, consistent style, grammar), ideally by a session other than the author of the changes; copy-editing must not change the content or the scope of the message and must not reduce the information in the text (it adds and removes nothing); it is recorded as done in the change log.

**Required output for a project that uses the methodology – the adoption record:**
- The default status of every rule is **applies**. The record (an ADR) for each MAJOR or MINOR version the project moves to (14.2) states the full version X.Y.Z and lists only the **difference from the version pinned so far** (a PATCH needs no adoption record); statuses carry over. A rule is every item in the version's changes (section 18) and every rule with "Enforcement". Scope follows the phase: items that 5.6 defers "until Gate β" have the status "from Gate β".
- Statuses: **in place** (the mechanism runs) / **manual** (applies; threads and the owner apply it) / **planned with a date** (manual until then) / **not adopted, and why**. Only the owner may decide "not adopted" (an ADR or their message), never a thread.
- **A core that cannot be switched off** cannot be marked "not adopted", not even by the owner; only a new version of the methodology changes it: principles 1, 3, 5, 6 and 12 (a pinned version, upgrade only after a gap analysis and with the owner's consent, 14.2); irreversible steps only on the owner's direct instruction; one agent identity; a `security` PR is not merged without the checklist; for `security` PRs and CI changes the review fails closed during an outage, and only the owner may switch it off for a single PR, with the fallback (full checklist, 24-hour delay, 6.4).
- Threads cite a rule with the status "manual" or "planned" as applying, not as enforced by a mechanism. The methodology sets only the obligation and the form of the record; its content and the mechanisms are the project's implementation.

**What not to do:** do not change the methodology for a one-off problem that can be solved within the project (an ADR, a checklist, a one-off script), and do not change it on the fly in an implementation thread. Record the lesson from the thread in project memory and propose it separately.

### 14.2 Pinned version and upgrading the methodology in a project
The methodology is alive and keeps getting new versions, but a project in progress follows the one version it chose until the owner approves a move.

- **Traceable versions (a required output of the methodology's author):** before the first tag, tag protection for `v*` is switched on in the repository (no deletion or overwrite; only the owner creates tags). Every accepted version has a signed tag `vX.Y.Z` (14.1); a tag created by mistake is not moved, the fix is a new PATCH. The files of MAJOR and MINOR versions stay in `archive/`; a specific PATCH can be found only through its tag. A version without a tag can be pinned only by commit SHA. `main` holds the latest accepted version, not the version of any particular project. Older lines are not fixed (no backports); the author marks a version with a known defect in a rule in `CHANGELOG.md` and the README ("warning: …, fixed in X.Y.Z").
- **Pinning (the project):** a project has exactly one **pinned version** X.Y.Z, recorded in the project instructions (17.1) and in the adoption record and identified by its number and tag (or SHA); the repository URL is only an aid. Threads read the methodology from the tag of the pinned version. A copy in the shared files is optional, read-only, and has a SHA-256 hash in the adoption record that a thread checks at start; an edited copy is a "floating methodology" (13.2). Within a project, a reference to "MOST X.Y" means its pinned version. A rule that the pinned version does not contain does not apply to the project; a newer version is only a proposal for it (idea backlog, type `methodology`). The project may adopt a single rule from a newer version early through its own ADR, as a project rule; the pinned version does not change.
- **Transition (a project not yet pinned):** its pinned version is the last version it has an adoption record for (for versions 1.0–1.4, X.Y = X.Y.0). The project records it in its instructions **before a newer version appears in `main`** and reads it from the tag or from `archive/`.
- **Upgrade** (also across several versions at once), only in this order and in a separate thread (not an implementation thread):
  1. **Gap analysis:** the input is the diff of the texts `vA..vB` and section 18 of every skipped version. A table: item | what the new version requires | state of the project with evidence (file:line, check, PR; verified in a current source, 13.1) | compliant / gap / new | proposed adoption-record status | cost and impact on WIP. "Compliant" without evidence counts as a gap. Items of the core that cannot be switched off and MAJOR changes (conversion of statuses and references) are listed separately and checked by a session other than the author of the analysis.
  2. **Resolution:** every gap gets an adoption-record status (in place / manual / planned with a date / not adopted; core items only in place or manual) or a separate task with a date. If a core item cannot be met, the upgrade does not happen; the owner decides on a task that removes the obstacle, or the project stays on its pinned version.
  3. **The owner's consent** to the analysis and the resolution: an adoption record (ADR) with the full target version and the date on which mechanisms switch over. Only then does the pin change in the project instructions and the adoption record. Until then, the previous version applies in full.
- **PATCH of the same X.Y line:** a shortened analysis: the thread checks that every skipped PATCH has a recorded "no change in meaning" check in its PR and that the change log names no fix of a Czech/English mismatch in the language the project uses (otherwise a full analysis). The owner consents by a message, recorded as a line in the adoption record.
- **Two versions at once:** the process rules of a task in progress (a thread, a series of PRs) follow the version it started with, until the end of the series or the date in the adoption record at the latest (by default 14 days after the pin changes). Mechanisms (CI checks, rulesets, templates, the review script) switch over once, on the date in the adoption record, for all tasks. The thread brief and the handover note (17.10) state the pinned version.

## 15. Process metrics

| Metric | Target |
|---|---|
| Share of `value` PRs before Gate β | ≥ 60 % |
| Median PR size (excluding tests) | < 400 lines |
| Green main | ≥ 95 % of the time |
| Security findings caught before merge / after release | rising / → 0 |
| Authorisation matrix coverage | 100 % of routes and tools |
| Minor releases per week | ≤ 1 |
| ADR status matches code at release | 100 % |
| Time from download to first value (clean installation) | as set by the gate (for example ≤ 15 min) |
| Response to beta issues | ≤ 48 working hours |
| AI review cost per month (and average per PR) | within the workspace limit; watch the trend |
| Changelog conflicts | 0 (fragments) |
| PRs stopped by AI review (and the share of findings that turned out to be real: they led to a fix or the owner recognised them; a false alarm is one rejected with a reason in the PR; the coordinator counts them once a month) | watch the trend; a long run of zero points to a weak reviewer, not to perfect code |
| Acknowledged risks and single-PR review switch-offs (per month), hours with the global switch on | watch the trend; growth means the reviewer or its brief does not match the owner's decisions |
| Mutation check of independent negative tests | 100 % of inserted mutations caught |
| `analysis` PRs with an equivalence test or an evaluation in `docs/evaluation.md` | 100 % |
| AI review rounds per PR (definition in 6.4, counted by the script) | median ≤ 2; watch kept medium findings per month |
| Manual merges over a red AI review (per month) | watch; each with a link to the owner's decision |
| PRs with a size exception | ≤ 1 in 10 PRs |
| Rules in the "planned" status past their date (adoption record) | 0 |
| Ideas in the New status older than 14 days | 0 |
| Actual time of the monthly backlog review | watch; target ≤ 15 min |
| Deferred ideas past their review date | 0 |
| Debt in the New or Assessed status that went through a review without a decision | 0 |
| Accepted debt whose return condition occurred, left out of the next review | 0 |
| Number of active debt entries (entry age is not tracked for debt: conscious deferrals keep it permanently non-zero) | watch the trend; growth over 3 reviews in a row = warning |
| Last backlog review | ≤ 35 days (a warning, not a target: more than 25 active ideas → more aggressive archiving or a cap) |

## 16. Checklists

### 16.1 Day 0 (first thread, 1–2 days)
- [ ] GitHub organisation, organisation owner account, 2FA, Claude GitHub App on the product's repositories only
- [ ] repository (licence decided), rulesets for main and tags, Actions policy, security features, Renovate, CODEOWNERS, PR and issue templates, CONTRIBUTING, SECURITY.md, CHANGELOG, `docs/adr/`
- [ ] the owner's signing key plus an offline backup, tag identity verified with a test tag
- [ ] domain, DNS, Email Routing, least-scope tokens
- [ ] Claude project: instructions (17.1), shared folders (4.4) holding the source of truth (`hld/HLD.md` and `hld/plan.md` as skeletons, the ADR register, the roadmap, this methodology), memory (index plus area files); nothing only in the chat
- [ ] CI skeleton: lint, types, tests, import contracts, scan, build, AI review as a check (script from the base branch, fail closed, an off switch)
- [ ] CODEOWNERS: the owner is required on `.github/` and the CI scripts
- [ ] AI review: a separate workspace with a monthly limit, a cheap model, token and cost output
- [ ] `changelog.d/` fragments and their merge in `release prepare`
- [ ] CI secrets: a list, their scope and rotation (identity federation is a target after the beta)
- [ ] a backup of the shared folder (an export, or a private repository for internal documents) in place, with one restore tried
- [ ] a bot account for thread PRs, or a conscious decision that owner review of CI changes is a process rule only
- [ ] one agent identity: no owner credentials in the agent's environment; a test PR from a thread verifies the author, committer, pusher and signature (Verified)
- [ ] rulesets switched on before the first thread PR exists, or the change made following the migration procedure (3.2)
- [ ] every repository: required checks following its workflows, source GitHub Actions, a test PR; an overview of rulesets in the project files
- [ ] tests: `xfail_strict = true`; a private place for undisclosed findings
- [ ] a note on the environment: limits of the agent's write channel (3.1)
- [ ] migration mechanism and schema version table in place before the first table; the upgrade test job ready and required from the first tag
- [ ] first ADRs: goal and positioning, licence, stack, security principles, what we will not do
- [ ] idea backlog (4.5) and the date of the first monthly review; reservation register for migration numbers and the RESERVED status in the ADR register (section 9)
- [ ] the pinned methodology version X.Y.Z in the project instructions and an adoption record for it, within the scope of minimal mode (14.1, 14.2, 5.6)

**By Gate β (mechanisms; the adoption record tracks their status, manual until in place):**
- [ ] AI review: acknowledging a risk and switching off for a single PR by the owner only (verified through the API), a global switch with a warning and a deadline; the round budget and its output in the review script
- [ ] `last-pusher` (where the platform allows it, verified with a test PR) and `migrations` checks
- [ ] xfail marker lint
- [ ] for products with analytics: `.github/analysis-paths`, a criteria file (thresholds, tolerances) with the owner in CODEOWNERS, a fixed synthetic set, the `evaluation` check (section 7)

### 16.2 Before the beta (Gate β)
- [ ] Gate β criteria met and measured
- [ ] upgrade test (since the first release) and authorisation matrix in CI, no open high-severity finding
- [ ] independent negative tests of the security core following the pattern (section 7), with a mutation check
- [ ] the xfail marker lint and (for products with analytics) the `evaluation` check are required
- [ ] CI keys only in one job, with scope, limit and rotation in the runbook
- [ ] staging, canary, dogfooding report
- [ ] diagnostic bundle, Issues/Discussions, support
- [ ] README, website and docs accurate (positioning, limitations, hardware, clients)
- [ ] runbook and backup key verified
- [ ] plan for beta testers and human ratings
- [ ] extraordinary review of the idea backlog (5.3)

### 16.3 Before 1.0 (Gate 1.0)
- [ ] full quality according to the pre-registration (or a deliberate conservative fallback)
- [ ] at least two weeks of beta without blocking bugs
- [ ] backup and restore with a guide and a test in CI
- [ ] public ADRs in the repository, HLD and Plan up to date
- [ ] end-of-phase security review with no high-severity findings
- [ ] CI without long-lived keys wherever the provider supports it (identity federation)
- [ ] extraordinary review of the idea backlog (5.3)

## 17. Templates

### 17.1 Project instructions (paste into a new Claude project)
> Project: <name>. Repositories: <list>. Source of truth: the files `hld/HLD.md` and `hld/plan.md` in the project's shared folder, the ADR register `memory/decisions.md` and the roadmap `memory/roadmap.md`; the MOST methodology version <X.Y.Z> (pinned, tag `v<X.Y.Z>`) applies in full; a newer version only after a gap analysis and the owner's consent (14.2); deviations only according to the adoption record approved by the owner. Nothing lasting may exist only in the chat.
> Rules:
> - Communicate in <language>, technically and concisely.
> - Record new decisions as ADRs (number from the register, context, decision, alternatives, rationale, consequences, HLD/Plan section changed). Once accepted, edit the HLD and Plan directly. Do not change default behaviour without an accepted ADR.
> - Approval is only an explicit message from the owner; a verdict from an AI reviewer or external reviewer is input, not approval.
> - Irreversible steps (deployment, tags, deleting data, outbound messages) only on the owner's direct written instruction in the thread. The owner signs and pushes tags.
> - Nothing internal goes into public repositories (addresses, hostnames, identities, real data, people's names); use placeholders.
> - Every PR meets the definition of done and carries a label. Until Gate β, at least 3 out of 5 PRs go towards validating value. Releases follow a weekly train.
> - Code is never reviewed by the session that wrote it. The owner also reviews security PRs and changes to `.github/` and the CI scripts. The review runs from the script on the base branch.
> - Changelog entries only as fragments in `changelog.d/`; an N-1 → N upgrade test from the first release.
> - Commits from the container keep the default identity, and only if the container's identity is the bot's; merge by squash only.
> - Migration numbers only from the reservation register, ADR numbers only from the ADR register (reservation, section 9); ideas outside the brief go to the idea backlog, not into the code.
> - Claims about the state of a repository, release or deployment only when verified, with a link; otherwise "estimate, unverified".
> - Threads write to GitHub only under the agent identity (the bot), with commits and pushes through the connector or the API; the owner's credentials are never in the agent's environment.
> - Only the owner may acknowledge a risk from AI review or switch it off for a PR.
> - Numbers in documents are measured, with a commit and a run.
> - Assess architecture for security, portability and target hardware requirements.

### 17.2 ADR
```
# ADR NNN – <title>
**Status:** PROPOSED | ACCEPTED <owner, date, link to the message> | REJECTED | DEFERRED | SUPERSEDED BY ADR MMM
**Changes:** HLD – <section>; Plan – <section>. Related: ADR …
## Context
## Decision
## Alternatives  (table: option | why not)
## Rationale
## Consequences
## Changes to the HLD / Plan (made by the thread after acceptance)
## External review (input, not approval)
## Open questions
```

### 17.3 PR template
```
## What and why
## ADR
- [ ] ADR NNN, status updated in the register and the file (or: no ADR, because …)
## Definition of done
- [ ] fragment in changelog.d/ (+ an upgrade fragment if behaviour or schema changes)
- [ ] positive and negative tests; for schema changes, migration + upgrade test
- [ ] security impact: yes/no – why
- [ ] docs / README / website updated (or a task filed for the release)
- [ ] nothing internal in the diff
- [ ] changes .github/ or CI scripts: yes/no (yes = owner review)
- [ ] acknowledged AI review risks: none / link to the ADR (acknowledged by the owner only); evidence for an accepted risk under section 8
- [ ] changes a calculation (analysis label): no / yes – equivalence test or evaluation run ID in docs/evaluation.md
- [ ] write deviation (a route other than the connector): no / yes – what and why
## Review findings kept (finding, why kept, follow-up PR if any)
## Size exception (only above 400 lines excluding tests as defined in 6.1: line count, why it cannot be split, which parts the review must read together)
## Label: value | analysis | gate-beta | security | infra | docs
```

### 17.4 Security PR checklist (owner)
**Part A.** Single-model mode: all 7 points (about 10 minutes). Two-model mode, with the second model as a required AI check: points 1, 2, 5 and 7 (about 5 minutes). Use the full checklist for any new network path, new role or new source of secrets. **Part B (conditional, about 2–5 minutes)** applies in both modes whenever the PR has kept review findings or accepted risks. No `security` PR is merged without the checklist.

1. Does a missing identity, header or role end in rejection (fail closed)?
2. Is the role checked on the server for every new route, action and tool?
3. Has a secret been added to a service that does not need it (especially an internet-facing one)?
4. Has outbound network access or a new port been added?
5. Is there a negative test (a forbidden case returns a rejection)?
6. Is the action written to the audit log, with nothing secret logged?
7. Is the change in the changelog (a security fragment) and in docs/security.md?

**Part B – kept findings and accepted risks:** read the kept review findings (6.4). For every accepted risk, including a lowered severity and an acknowledged risk, check the evidence under section 8 for the class of the finding (for confidentiality, integrity, authorisation and secrets: the list of places, a test or grant for each, pinning by a test; for deferred scope: evidence of limited impact). Without it, do not accept the risk.

### 17.5 AI review brief (for the review session)
> You are an independent reviewer. You receive the PR diff, the related ADR and a checklist. You do not have the author's reasoning. Look for reasons not to merge the PR: correctness bugs, fail-open behaviour, missing role checks, leaked secrets, new network paths, missing negative tests, deviations from the ADR, broken upgrades, and claims in the docs that the code does not deliver. For each finding, give its severity (high/medium/low), file:line, a concrete failure scenario and a proposed fix. Do not invent anything. List uncertainties separately under "to verify", not as findings. Give every finding a class (confidentiality, integrity, authorisation, secrets, availability, other). Accept an accepted risk or a lowered severity in the PR (the author's decision, not a difference from your earlier rating) only with evidence under section 8; otherwise report it as a finding. For a PR above 400 lines, assess the "Size exception" section. If you find nothing of high severity, say so explicitly: "no high-severity findings".

### 17.6 Gate (outline)
```
Gate <name>: (1) installation and time to value … (2) quality: metric, threshold, sample, interval, who decides … (3) performance/memory on hardware … (4) upgrade … (5) security … (6) communication of limitations …
Pre-registration: <file, commit>. What happens if it fails: the limits of a fix to the method (what may change and what may not – thresholds never), the number of attempts, who decides, the options (a fix within the limits with a new measurement, a postponement, a change of scope).
```

### 17.7 Brief for the external reviewer (outline)
Brief for the reviewer · the product in one sentence · goals and constraints · market · architecture and stack · security · quality and numbers (with runs) · decisions (accepted/proposed) · phases and gates · roadmap · risks · the author's own review · questions. End the brief with: "Your verdict is input for the owner, not approval."

### 17.8 Weekly dogfooding report
```
Week <from–to>, version <x.y.z>, installation <description without internal details>
Processing: lag p50/p95, job failures, job durations
Data: size, growth per day, retention
Resources: peak RAM, CPU, free disk
Product: output counts (findings…), change since last week, what was useful/not useful
Incidents and regressions → issues
```

### 17.9 Runbook (outline)
Releasing step by step · signing keys (location, backup, recovery, rotation) · accounts and ownership (GitHub organisation, registry, domain, Cloudflare, email) · tokens (scope, location, rotation) · security incidents (contact, advisory, fix, disclosure) · restoring an installation from backup · contacts.

### 17.10 Handoff note (end of thread)
```
Goal: … | Status: done / in progress (PR …) | Based on: ADR register as of <date>, latest ADR NNN
Decisions made in this thread: … (ADR / owner's message)
Open items and next step: …
Links: PRs, ADRs, files
```

### 17.11 Independent negative test brief (for a third session)
> You are an independent tester. You did not write the code, and you have neither the author's reasoning nor their tests. You receive the requirement (ADR, description of behaviour, checklist) and a list of entry points. Write negative tests that run the real entry point against a fake environment and cover every path that must end in a rejection, as well as the permitted exceptions. For a rejection, check the specific deliberate rejection, not just a non-zero exit code. Record gaps between the requirement and the behaviour as strict xfail with a finding ID and a description, verify with `--runxfail` that each fails for the right reason, and fix nothing. Do not put a high-severity finding that a public test would reveal into the public repository: put its description and the test in the project's private storage and tell the owner. Then run a mutation check: insert at least 10 deliberate bugs into a copy of the code so that every fail-closed path has at least one (fail closed → fail open, a dropped condition, a swapped code, a missing path check), and verify that the tests catch each one; attach the mutation script. After your PR is merged, the author of a fix removes the xfail marker in the same commit as the fix; only you change the tests' expectations, and if your thread is no longer active, the owner decides (section 7). Output: a PR to the author's branch, the number of tests, the xfails with descriptions, the list of mutations with results, and what you did not verify.

### 17.12 Idea backlog: entry and review brief
Entry (below the summary table ID | title | type | status | value/cost | review by):
```
## IDEA-NNN <short title> — <status>
- Author and date: owner / thread <link> / external reviewer / tester · YYYY-MM-DD
- Type: product | website | process | methodology | debt
- Problem or opportunity (1–3 sentences, not a solution): …
- Possible solution (optional): …
- Affected ADRs and area: …
- Value (owner): H / M / L – link to the goal or gate, one sentence (for debt: impact H / M / L)
- (debt only) Evidence: file and extent, PR, incident, measurement; how often the code changes
- (debt only) Return condition: gate, date or trigger (required for Accepted debt)
- Cost (owner): S (≤ 1 PR) / M (2–4 PRs) / L (> 4 PRs or a new ADR with external review)
- Coordinator's estimate (optional, always labelled "AI estimate, not a decision"): a range, for example S–M
- Conflicts and risks: security, "what we will not do", WIP, hardware requirements
- Earliest: now / after Gate β / after Gate 1.0
- Status and decision: <status> · date · who · reason / link to the ADR
- Review by: YYYY-MM-DD (required for Deferred) · number of deferrals: 0/1/2
```
Brief for the monthly review (coordinator):
```
Idea backlog review <date> · active: <count> · New > 14 days: <count> · Deferred past date: <count>
Candidates (at most 5):
IDEA-NNN <title> · facts: problem, conflicts, affected ADRs, earliest
  AI estimate (not a decision): value …, cost … · recommendation: select / defer until … / reject · impact on WIP: …
Owner's decision: <recorded by the owner> · value, cost, status
```

## 18. Changes in version 1.5.0 (since 1.4.0)
The history of earlier versions is in the methodology's `CHANGELOG.md`; the changes in version 1.4.0 are in section 18 of its text (`archive/`). Source: the owner's proposals and the idea backlog (2026-12-02); maintenance debt after external review (revise, incorporated).
1. **MAJOR.MINOR.PATCH version numbering** (14.1, glossary, change log). MAJOR by a closed list, other changes of meaning MINOR (relaxing and tightening, extending the core with a mandatory note); a shortened procedure for a PATCH without external review or an adoption record, with a check that does not see the author's reasoning, no normative numbers and limited fixes of Czech/English mismatches; the cumulative PATCH diff goes to the review of the next MINOR; the file name carries only MAJOR.MINOR; a signed `vX.Y.Z` tag; "MOST X.Y" means the latest PATCH, the adoption record states the full version; the `-draft.N` suffix, a draft is not merged. Versions 1.0–1.4 converted to 1.0.0–1.4.0 (all were MINOR; 1.4, the first published version, set the licence for the first time rather than changing it). Why: two numbers did not distinguish a typo fix from a rule change, so every fix either needed the full 14.1 procedure or was made without a number; versions could not be found in git.
2. **Maintenance debt in the idea backlog** (4.5, 5.3, 15, 17.12): the type `debt` with a boundary test (security / bug / idea / debt), the status Accepted debt with a return condition instead of expiring into Rejected, at most 2 debt entries among the review candidates, an owner budget for small debt with an ordering rule, inflow from kept medium review findings, metrics without entry age. Why: debt had no place to be collected or decided and was scattered across review documents, the plan and PR bodies; letting debt expire would only hide the risk. Introduced on the owner's explicit decision before project experience; its effect will be checked by the metrics in section 15. No new PR label and no CI enforcement (the backlog lives in the shared files).
3. **The name MOST** (title, introduction, glossary, 14.1, 17.1, README, CHANGELOG): from version 1.5.0 the methodology is called MOST – Measured Oversight with Structured Traceability; the earlier name PRCAT applies to versions 1.0–1.4 and references to them do not change. The rules do not change with the name. Why: the owner's decision; the name captures the core of the methodology (measured human oversight and traceable decisions).
4. **Pinned version and upgrading the methodology in a project** (new principle 12, new 14.2, the core that cannot be switched off, adoption record, glossary, 13.2, 16.1, 17.1, "How to use it"): every version stays traceable for good (signed tag, archive, tags are never deleted); a project has one pinned version and reads the methodology from it, not from `main`; upgrade only after a gap analysis, resolution and the owner's consent; a task in progress is finished under its original version. **Extends the core that cannot be switched off** (principle 12). Transition for projects not yet pinned: the pinned version is the last version with an adoption record (14.2). Why: the owner's proposal; the methodology keeps getting new versions, and a project reading it from `main` would change its rules mid-work without a decision.
5. **Editorial:** the Czech text now names the directory of earlier versions `archive/` (previously `archiv/`).
