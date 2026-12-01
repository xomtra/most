# AI-Assisted Software Development Methodology (Claude, GitHub, Cloudflare)

Version 1.2, 2026-11-29 (ACCEPTED by the owner on 2026-11-29 00:11 CET after external review and stylistic copy-editing). This is a general methodology for new greenfield projects in which Claude writes most of the code, tests and documentation, and a single product owner (or a small team) makes the decisions. It draws on one real project (an open-source data platform shipping about 110 PRs a week) and on two rounds of independent review. It contains nothing project-specific.

**Change log**

| Version | Date | Status | Changes |
|---|---|---|---|
| 1.2 | 2026-11-29 | ACCEPTED by the owner on 2026-11-29 after external review (reviewer: accept with changes, incorporated) and stylistic copy-editing of the Czech and English versions | seven lessons from practice: source of truth in shared files from day one; AI review scripts run from the base branch, and the owner always reviews CI changes; controlling AI review costs (6.5); CI without stored keys through identity federation as the target; changelog as fragments; N-1 upgrade test from the first release; an AI reviewer's verdict is not the owner's approval. After review: fail open with a prominent warning instead of a block on non-security PRs when the limit runs out or the API fails, criteria for a stronger model, a bot account for thread PRs, folder backup on Day 0, identity federation after the beta. New section 14.1: when and how to change the methodology (versioned file, Czech and English versions, stylistic copy-editing). Details in section 18.1 |
| 1.1 | 2026-11-28 | after external review; positive verdict from the reviewer | fresh context, thread length and handoff note, minimal mode (5.6), two review modes, AI review fallback, memory cap, WIP measured on merged PRs (details in section 18) |
| 1.0 | 2026-11-28 | first version | principles, roles, Day 0, documents, planning, PR cycle, testing, security, migrations, release, operations, templates |

Earlier versions are kept in `archive/`. A version applies once the owner explicitly accepts it; a positive verdict from the external reviewer is not enough (principle 1).

**How to use it:** save this file to the shared files of a new Claude project (for example `methodology/`), and optionally to project knowledge too. Paste the text from section 17.1 into the project instructions. The first thread works through the Day 0 checklist (section 16.1) and sets up the document skeleton (section 4) **in the shared files**, not in the chat.

**The core lesson behind it:** AI can write code faster than you can verify its value, its security and whether it upgrades safely. The mistakes a model makes in code tend to reappear in its own tests and reviews. The methodology therefore rests on four safeguards:
- **fresh context:** every thread starts from the current state, not from what a long conversation remembers;
- **disciplined priorities:** value before infrastructure;
- **independent checks:** a different session, a different model, and a human for security;
- **operational readiness from the start:** migrations, upgrades and diagnostics.

**Two review modes:** the methodology works with a single model and with a second model from a different family. Where the process differs, the text says so (sections 6.4 and 17.4). The **minimal mode** for a project's first weeks is described in section 5.6.

---

## 1. Principles

1. **Humans decide, AI prepares.** Every decision that changes the goal, architecture, security or licence, or that cannot be undone, is written up as an ADR and needs an explicit "yes" from the owner. A proposal from another AI session is not approval, and neither is an AI reviewer's verdict: "you can adopt this" or "accepted" in a review is input for the owner, not their "yes".
2. **Value before infrastructure.** Until it is proven that the product is useful to its users, work that tests that value takes priority (the WIP rule, section 5.3).
3. **Independent checks.** Code is never reviewed in the session that wrote it. A human also reviews every security change against a checklist.
4. **Measurable gates.** Each phase ends with a gate whose verifiable criteria are set in advance (pre-registration). A gate is not moved after measurement without a new ADR.
5. **Truthfulness and verifiability.** The website, README, UI and documentation claim only what holds in the latest release. Numbers are measured, never estimated, and link to a run and a commit. AI-generated claims about code, libraries, APIs or the state of the project count as unverified until a test, a source, another session or the owner confirms them.
6. **Secure defaults.** Fail closed, least privilege, secrets only where they are needed, and nothing leaves the system without consent (telemetry is opt-in).
7. **Upgrades are the critical path.** Schema versions, migrations and an upgrade test exist from the first line of persistent data.
8. **Small steps, steady rhythm.** Small PRs, a release train, a canary. Fast code generation is no reason to release fast.
9. **One source of truth for everything, in files from day one.** Decision status lives in the ADR register, the plan in the roadmap, facts in project memory, the architecture in the HLD and Plan. All of these are files in the project's shared folder (or in a repository), never only the contents of a chat or of project knowledge, which can be deleted. Anything finished or superseded goes to the archive.
10. **What we will not do** matters as much as what we will. The list is kept explicitly and changes only through an ADR.
11. **Fresh context.** Every thread starts from its brief and the current state (ADR register, roadmap, memory, HLD and Plan), not from what a long conversation "remembers". Long threads are closed (section 2).

## 2. Roles

| Role | Who | Responsibilities |
|---|---|---|
| **Product owner** | human | goals, priorities, approving ADRs and gates, merging, signing tags, deployment and anything irreversible; targeted review of security PRs |
| **Coordinator** | Claude (project chat) | splits work into threads, watches the roadmap and WIP, summarises results, maintains memory |
| **Thread (worker)** | Claude (one session per task) | one task = one thread = one branch; code, tests, docs, PR; updates ADR status and the roadmap at the end |
| **Reviewer** | a different Claude session, ideally a different model | adversarial PR review ("find a reason not to merge this"), security checklist |
| **External reviewer** | a different AI model (or a person) | independent assessment of the concept, roadmap, methodology and gates, based on a self-contained brief |
| **Beta testers, raters** | people | feedback and human ratings for the usefulness gates |

Rules:
- A thread may not approve itself or another thread. Approval is only a message from the owner, or their choice on a decision card. A positive verdict from an external reviewer or a PR reviewer is input; the thread adopts nothing until the owner explicitly says "yes" to the specific change.
- Irreversible steps (production, deployment, tags, deleting data, outbound messages) happen only on the owner's direct written instruction in the thread, for example "deploy".
- The owner signs and pushes release tags from their own machine. AI never pushes a tag.
- **Thread length:** one task, at most one series of dependent PRs (A, B, C), and at most about two working days. The thread closes once its last PR is merged. Further work starts in a new thread with a **handoff note** (goal, status, decisions, open items, links to PRs and ADRs). Do the same when a conversation is visibly losing track (repeating mistakes, citing superseded decisions) or is nearing automatic context compaction.
- A PR is always reviewed by a session other than its author; in two-model mode, primarily by the second model.
- Reviews of the concept, gates and methodology never take place in the same Claude project or in the same chat as earlier reviews. Send a self-contained brief to a new chat, ideally with a different model.

## 3. Tools and setup (Day 0)

### 3.1 Accounts and identity
- **A GitHub organisation** for the product, not a personal account. The organisation owner is a dedicated product account (for example `<product>-admin`), separate from the personal account. 2FA is mandatory for everyone.
- **Product identity:** a `support@<domain>` address (Cloudflare Email Routing) and the brand name. If that is the intent, code and docs contain no personal details of the author and no references to other companies.
- **Signing:** an SSH signing key for tags on the organisation owner's account, a **backup key kept offline**, and a recovery procedure in the runbook. Commits from Claude cloud containers are signed with the container's key: **never override `user.name`/`user.email`** in the container, otherwise the signature fails (`unknown_key`) and the ruleset blocks the merge.
- **Claude ↔ GitHub:** install the Claude GitHub App only on the product's repositories, and connect an account with the permissions the threads need and no more.
- **A bot account for thread PRs (recommended):** threads open PRs under a separate account (for example `<product>-bot`), not the owner's. Only then does required owner review through CODEOWNERS work (GitHub does not let anyone approve their own PR), and the history shows what the AI wrote.

### 3.2 Repository
- Make it public from the start if the product is open source: rulesets, secret scanning with push protection and CodeQL are then free. Settle the licence **before the first external users** and do not change it afterwards; relicensing after a community has formed damages trust.
- **Ruleset `protect-main`:**
  - a PR is required;
  - required status checks: lint, tests, contract tests, scan, build and **AI review**. Until AI review runs as an Action or App (at most 7 days after the repository is created), it is replaced by the owner's checklist recorded in the PR;
  - signed commits, no force pushes or deletions, linear history;
  - **squash merge only**.
- Turn on mandatory approval by a second person only when a second person exists; with one account opening and approving PRs it would block every merge. AI review as a check plus targeted owner review takes its place (section 6.4).
- **A tag ruleset** (owner only), immutable releases, and a `release` environment restricted to `v*` tags.
- **Actions:** only GitHub's own actions, verified creators and an allowlist. Pin every action to a SHA, keep `GITHUB_TOKEN` read-only, and require approval of workflows from external contributors.
- **CI without stored keys (target state after the beta, by Gate 1.0 at the latest):** CI reaches the cloud, the registry and signing through short-lived OIDC tokens (Workload Identity Federation, keyless signing). A long-lived key in a secret is only an interim step, and then: in a single job and environment, never available to forks, with the narrowest scope, a spending or usage limit and a rotation date in the runbook. For every secret, the runbook records whether and when federation will replace it (depending on what the provider supports).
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
| Threat model | `docs/security.md` + internal analysis | STRIDE, findings with severity, what has been resolved |
| Evaluation methodology | `docs/evaluation.md` | for products with analytics or AI output: metrics, pre-registration, results with commit and run |
| Runbook | internal | releases, keys, accounts, rotation, incidents, recovery |

### 4.2 ADRs
- **One number sequence across all of the project's repositories.** Statuses: PROPOSED → ACCEPTED / REJECTED / DEFERRED / SUPERSEDED (with a link to the replacement). An implementation without an accepted ADR does not become default behaviour.
- Template in section 17.2: context, decision, alternatives, rationale, consequences, **HLD/Plan sections changed**. Once the owner accepts it, the thread edits those sections in `hld/` directly and notes in the ADR what it changed.
- An ADR becomes ACCEPTED only through an explicit message from the owner. A positive verdict from the external reviewer is recorded in the ADR as input ("reviewer: accept with changes"); it does not change the status.
- Every PR that implements an ADR updates its status in the register (definition of done). At release time the register is checked against the code.
- Do not use provisional numbers while drafting, as they collide; assign the number when the ADR is written down.
- Publish ADRs (`docs/adr/`, in English, with no internal details) by the start of the beta at the latest. Until then, the internal register and an up-to-date README are enough.

### 4.3 Open questions
Every proposal document ends with numbered open questions. When a decision is made, the list is updated and the answer recorded in the ADR.

### 4.4 Shared project files
```
hld/              HLD.md, plan.md (the source of truth)
memory/           README (index), roadmap.md, decisions.md, history.md, areas/…
<topic>/          ADRs and supporting material for the topic (measurements, scripts, images)
roadmap/          roadmap revisions, gates, reviews
archive/          finished and superseded files (README with reasons), dead ends
uploads/          the owner's files (do not touch)
```
Rules:
- Active memory (index plus area files) stays under ~15 KB, with the index under ~8 KB. Larger projects change the cap through an ADR.
- New files go into subfolders.
- Delete review screenshots after the merge, since they can be regenerated.
- **Compact once a month or at the end of each phase:** superseded ADRs and documents move to the archive, the HLD keeps only the current state, and long-lived documents get "Status as of …" headers.
- The owner may mark any document "obsolete – do not use", and threads then stop reading it.

## 5. Planning

### 5.1 Phases and iterations
- Phase 1 is always **the smallest product that demonstrates value**, together with a way to measure that value. Infrastructure for scaling, cloud and plugins comes only after the value is proven, unless security demands it sooner.
- Each iteration has deliverables and an estimate in weeks; each phase has a gate.

### 5.2 Gates
- Criteria are **measurable, set in advance and achievable**. Statistical criteria state the sample size, the interval and who decides. If no choice of parameters can meet a criterion, the criterion is wrong, not the code. It changes only through a new ADR with a rationale, and the new thresholds are frozen before the next run.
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

### 5.4 What we will not do
An explicit list in the Plan and the roadmap, valid until Gate 1.0. Examples:
- a cloud version, an appliance, extra editions and distribution channels;
- a plugin architecture, localisation of the admin interface;
- new APIs or tools before Gate β;
- changes to AI behaviour outside the security core.

It changes only through an ADR.

### 5.5 Market and positioning
Before the beta, do a short market survey (verified sources, dated) and write an ADR on positioning: what the product is, what it is not, and what it runs alongside. The website, README and announcements follow it.

### 5.6 Minimal mode (first 4–6 weeks or until the first release)
To keep the process from overwhelming a single person, only a mandatory core applies at the start:

| Required from Day 0 | Deferred until Gate β (or the first external user) |
|---|---|
| project instructions, ADR register, roadmap, memory (index) | weekly dogfooding report |
| ADRs only for goal, positioning, licence, stack, security principles, data schema and default behaviour (always covering telemetry, remote control and default roles) | staging and canary, a release train with a `beta` channel |
| PR template with DoD, AI review, checklist on `security` PRs | diagnostic bundle, support, the full runbook |
| CI: lint, types, tests, authorisation matrix, scan; migrations with schema versioning; N-1 → N upgrade test from the second release | restore test, fuzzing, benchmarks on hardware |
| source of truth (HLD, Plan, register, roadmap) in shared files; AI review with a cost limit | identity federation in CI instead of keys (a target after the beta, by Gate 1.0 at the latest; until then a key in one job with a limit and rotation) |
| HLD and Plan as a short skeleton (1–3 pages) | reviews other than for major architecture and gates |

The owner approves only ADRs and merges; threads maintain everything else. Moving beyond minimal mode is a Gate β item.

## 6. Development cycle

### 6.1 From task to PR
1. The owner assigns a task. The coordinator hands it to a thread, and the thread gets a title that names its goal.
2. **Thread start:** load the current ADR register, roadmap, memory and the relevant parts of the HLD and Plan. The checklist states which state the thread starts from (date, latest ADR). Superseded and rejected ADRs are never implemented.
3. The thread posts a checklist of steps and creates a `claude/<thread>` branch. Tests derived from the ADR come first (mandatory for security and migrations), then the implementation.
4. **Small PRs:** aim for under 400 lines excluding tests, one thing per PR. A large change becomes a series of PRs in a clear order (A, B, C). If the thread is losing track or nearing context compaction, finish the PR with a smaller scope and continue in a new thread with a handoff note (section 2).
5. The PR follows the template (section 17.3), with the **definition of done** filled in and a label (`value`, `gate-beta`, `security`, `infra`, `docs`).
6. CI is green. A red main blocks every merge except the fix.
7. **AI review** by a different session runs as a status check. A `security` PR also gets an **owner review against the checklist** (section 17.4).
8. The owner squash-merges, or the thread does so on the owner's explicit instruction in the thread (approval from a reviewer or the external reviewer does not count).
9. The thread updates ADR status, the roadmap and memory, and closes only once the PR is merged.

### 6.2 Definition of done (every PR)
- ADR status in the register and in the ADR file matches the code;
- a changelog entry as **a separate fragment** (`changelog.d/<PR number or branch>.<type>.md`, type added/changed/fixed/security/upgrade) rather than an edit to `CHANGELOG.md`, so parallel PRs never compete for the same lines. `release prepare` merges the fragments into `CHANGELOG.md` (section 10). Behaviour or schema changes add an upgrade fragment (the upgrade note);
- tests: positive and negative; forbidden cases for security changes; migrations and an upgrade test for schema changes;
- security impact: yes/no and why;
- affected documentation (docs, README, website) is updated, or a website task is filed for the release;
- no secrets, internal addresses or personal data in the repository.

### 6.3 Commits and branches
- Signed commits with the container's default identity, and English commit messages in the form "area: what and why".
- No force pushes to other people's branches. When a push is rejected, merge the remote branch rather than rebasing.

### 6.4 Independent review
- **AI review:** a separate session with an adversarial brief and none of the author's context. It gets the diff, the ADR and the checklist, but not the author's reasoning, and is ideally a different model. It outputs findings with severity and location, and the check fails on any high-severity finding.
- **The review runs from the base branch.** The review script, its brief, its dependencies (a lock file) and the workflow that can see the key run from the target branch (`main`), never from the PR's code. A PR therefore cannot weaken its own review or read the key. The PR text and the diff go to the model as data (in separate fenced blocks), and the model's output is escaped in the comment and annotations. The PR that introduces the review fails its own review by design; the owner reviews it.
- **The owner always reviews CI changes.** A PR that changes `.github/` (workflows, templates, CODEOWNERS), the review or release scripts, or the rules of the checks is reviewed by the owner whatever its label, just like a `security` PR; otherwise an author could edit the checks that watch it. Enforcement: thread PRs are opened by a bot account (section 3.1) and CODEOWNERS requires owner review on these paths. When threads open PRs under the owner's account, this cannot be enforced technically (a confirmation in the PR could be written by the thread itself), so it is a process rule and the owner works through checklist 17.4 as for a `security` PR.
- **Fail closed, and switch off only explicitly.** A missing key, an answer outside the schema or a high-severity finding always fails the check. When the limit runs out, the API fails or the review times out, the check fails for `security` PRs and for PRs that change `.github/` or the CI scripts; other PRs pass **with a prominent warning** (a neutral or warning state and a comment saying "review did not run – limit/outage") so one exhausted credit does not stop documentation and ordinary PRs. The review can be turned off only by an explicit switch (a repository variable such as `REVIEW_OFF=true`) that the owner sets and that shows in the log. In both cases the fallback below applies.
- **Human review of `security` PRs** uses checklist 17.4:
  - in single-model mode, the full seven points (about 10 minutes);
  - in two-model mode, a short version (points 1, 2, 5 and 7, about 5 minutes);
  - the full version still applies whenever a PR adds a new network path, a new role or a new source of secrets.
- **An independent negative test:** every `security` PR has at least one negative test not written by the code's author (a third session or the owner).
- **No `security` PR is merged without the checklist.** If the owner puts it off, the PR waits; there is no "merge now, check later".
- **Fallback when AI review is unavailable, technically broken or switched off by the owner:**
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
| Golden tests | reproducible results (same IDs and scores) across refactoring | PRs that change calculations |
| Property/fuzz | query parser, filters, guards | ongoing |
| Performance | benchmark on target hardware (CPU, peak memory) | PRs that change calculations, releases |
| Quality evaluation | synthetic data with known ground truth, public datasets (downloaded from a manifest, never in the repository), pre-registration, human ratings | nightly runs, calibration rounds |

Rules:
- Tests are written by a different session from the implementation, or at least before it, from the ADR. Tests that the author writes after implementing get the same AI review as code, which checks whether they test the requirements or merely the implementation.
- Nightly runs store metrics only (as an artifact with the commit), and numbers in documentation come only from there.
- Lessons from real-world operation become regression scenarios.
- **Upgrade test from the first release.** As soon as 0.1.0 is out, CI has a job that takes the highest stable tag as N-1 (not a hand-picked version). Before the first release, a clean installation and migrations from an empty database are enough. Putting it off "until there are more versions" means writing it later on top of a dozen untested upgrade paths.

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
- **Security claims** in `docs/security.md` match the code exactly ("what we guarantee and what we don't"). Planned features are never described as done.
- AI output: a fixed core of rules in code (what the model must never do), user settings stored locally only, and nothing injected into the prompt remotely.

## 9. Data, schemas and migrations (from day one)

- A schema version table for every database or component. **Migrations live in one place**, are numbered and forward-only, and run with a single command in an init step before the services start, under an advisory lock.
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
- **Runbook and continuity:** releasing without the main machine, recovering keys and accounts, rotating tokens, handling incidents, and an offline backup signing key. The test: "ship a release without your own Mac or PC".
- **Bus factor:** CONTRIBUTING, architecture in the docs, and "good first issues" by the start of the beta.

## 12. Website, documentation and communication

- The README and website state the **positioning, supported platforms and clients, hardware requirements and known limitations** (a *Known limitations* section). They are updated with every release that changes any of these (a task in the release PR).
- Docs are in English (plus localisations as the audience requires), with step-by-step guides verified on a clean installation.
- Screenshots and examples use synthetic data only and are labelled as examples.
- Internal documents (analyses, home lab details, market research) never go into public repositories.

## 13. Working rules for AI

### 13.1 Do
- A thread's brief states the goal, the context, what is out of scope and the expected output. One thread = one task.
- A thread starts with a checklist and ends by updating ADR status, the roadmap and memory.
- Write security and migration tests from the ADR before the implementation.
- Numbers in documents come only from measurements with a commit and a run; label estimates as estimates.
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
| Moving the gate after measuring | the criterion is adjusted when the numbers miss it | an ADR, plus thresholds frozen before the next run |
| Decisions made on the fly | style, telemetry or remote control switched on by default without an ADR | an ADR before default behaviour is implemented |
| Premature architecture | plugins, cloud and multi-tenancy before the first user | a budget of 1 PR in 4–5, the "what we will not do" list |
| Heavy default installation | an enterprise stack on home hardware | a "time to first value" gate and stated hardware requirements |
| Changing identity in the container | unsigned commits, blocked merges | never override the identity |
| Upgrades without tests | idempotent SQL at startup instead of migrations; an upgrade test only after a dozen releases | schema versions from the first line of data, an N-1 upgrade test from the first release |
| Context poisoning | a thread implements a stale or rejected ADR, or cites superseded decisions | thread start from the current register and roadmap, limited thread length, a handoff note |
| Shared model blind spot | the author and the reviewer (even from different model families) miss the same authorisation or secrets bug | a negative test from a third party, the human checklist on `security` PRs, the authorisation matrix in CI |
| Process overload | the owner cannot keep up with reading artifacts, and decisions keep slipping | minimal mode (5.6), memory compaction, approving only ADRs and merges |
| Source of truth in the chat | the HLD or decisions live only in project knowledge or chat history, and vanish when the chat is deleted | HLD, Plan, register and roadmap in shared files from Day 0, a backup of the folder |
| A PR edits its own check | a change to a workflow or review script weakens the check that judges that same PR | review from the base branch; the owner always reviews `.github/` and CI scripts (CODEOWNERS) |
| Uncontrolled review costs | every PR reviewed by a strong model with nobody knowing the cost, or a silent switch-off once credit runs out | a separate workspace with a limit, a cheap model, token and cost output, switching off only explicitly (6.5) |
| Long-lived keys in CI | API keys and passwords in secrets with no rotation, available to several jobs | identity federation (OIDC) as the target; until then one job, the narrowest scope, rotation |
| Changelog conflicts | parallel PRs compete for `[Unreleased]`, conflicts are resolved by hand, entries get lost | fragments in `changelog.d/`, merged at release |
| Approval from AI | a thread adopts a change because the external reviewer or a PR reviewer wrote "you can adopt this" | only the owner's explicit "yes"; a review is input (principle 1) |

## 14. External reviews

- **When:** a full review by a different model for major architectural decisions, the concept and the methodology. A **minimal review** before Gate β and Gate 1.0: a brief following 17.7, sent to a new chat (a different project or a different model), plus the owner's own review.
- **Where:** always a new chat with no history of earlier reviews; otherwise the reviewer ends up judging its own conclusions.
- **How:** a self-contained brief, since the reviewer has no access to the project. It covers the purpose, goals and constraints, architecture, current state, decisions, gates, numbers, risks, the author's own review and questions, and leaves out internal details.
- The reviewer returns a verdict per point (accept, amend or reject) and answers the questions. The author then writes a **follow-up** covering:
  - where the two agree;
  - where they differ, with a synthesis;
  - what is already in progress;
  - proposed changes, each with severity, cost and a measure.

  The owner decides, and the outcome is recorded as an ADR. **The reviewer's verdict is not approval:** not even "accept" or "you can adopt this" in a review replaces the owner's explicit "yes", and until then the thread changes nothing.
- The reviewer is a different model from the author, and for major matters ideally also a person.

### 14.1 Changes to the methodology itself
**When to propose a change** (at least one of these):
1. **A recurring problem:** the same kind of error, delay or risk has shown up in several threads or PRs, and the existing rules did not cover it.
2. **A new anti-pattern:** a failure mode with a practical impact that is not in section 13.2.
3. **A change in tools or constraints:** a new capability or limitation in Claude, GitHub, CI or the model provider that changes costs, security or throughput.
4. **After an external review or a gate:** as part of the follow-up to a review of the concept or methodology, and after Gate β and Gate 1.0 close.
5. **The owner asks:** a rule gets in the way or is missing.

**How:** a short brief (problem → proposed change → impact on the owner → alternatives) → an external review in a new chat, ideally in the reviewer's own project → adoption only after the owner's explicit "yes" → an entry in the change log (version, date, status, changes) and the previous version archived.

**Required outputs of every new version:**
- a file with the version number in its name (for example `ai-assisted-development-methodology-v1.3.md`); the previous version moves to `archive/` unchanged;
- a Czech and an English version with the same section structure and the same content (the English version is created or updated in the same change, not later);
- both language versions go through **stylistic copy-editing** (clarity, terminology, consistent style, grammar), ideally by a session other than the author of the changes; copy-editing must not change the content or the scope of the message and must not reduce the information in the text (it adds and removes nothing) and is recorded as done in the change log.

**What not to do:** do not change the methodology for a one-off problem that can be solved within the project (an ADR, a checklist, a one-off script), and do not change it on the fly in an implementation thread. Record the lesson from the thread in project memory and propose it separately.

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
| PRs stopped by AI review (and the share of confirmed findings) | watch the trend; a long run of zero points to a weak reviewer, not to perfect code |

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
- [ ] migration mechanism and schema version table in place before the first table; the upgrade test job ready and required from the first tag
- [ ] first ADRs: goal and positioning, licence, stack, security principles, what we will not do

### 16.2 Before the beta (Gate β)
- [ ] Gate β criteria met and measured
- [ ] upgrade test (since the first release) and authorisation matrix in CI, no open high-severity finding
- [ ] CI keys only in one job, with scope, limit and rotation in the runbook
- [ ] staging, canary, dogfooding report
- [ ] diagnostic bundle, Issues/Discussions, support
- [ ] README, website and docs accurate (positioning, limitations, hardware, clients)
- [ ] runbook and backup key verified
- [ ] plan for beta testers and human ratings

### 16.3 Before 1.0 (Gate 1.0)
- [ ] full quality according to the pre-registration (or a deliberate conservative fallback)
- [ ] at least two weeks of beta without blocking bugs
- [ ] backup and restore with a guide and a test in CI
- [ ] public ADRs in the repository, HLD and Plan up to date
- [ ] end-of-phase security review with no high-severity findings
- [ ] CI without long-lived keys wherever the provider supports it (identity federation)

## 17. Templates

### 17.1 Project instructions (paste into a new Claude project)
> Project: <name>. Repositories: <list>. Source of truth: the files `hld/HLD.md` and `hld/plan.md` in the project's shared folder, the ADR register `memory/decisions.md` and the roadmap `memory/roadmap.md`; the "AI-Assisted Software Development Methodology" (in the shared files) governs the whole process. Nothing lasting may exist only in the chat.
> Rules:
> - Communicate in <language>, technically and concisely.
> - Record new decisions as ADRs (number from the register, context, decision, alternatives, rationale, consequences, HLD/Plan section changed). Once accepted, edit the HLD and Plan directly. Do not change default behaviour without an accepted ADR.
> - Approval is only an explicit message from the owner; a verdict from an AI reviewer or external reviewer is input, not approval.
> - Irreversible steps (deployment, tags, deleting data, outbound messages) only on the owner's direct written instruction in the thread. The owner signs and pushes tags.
> - Nothing internal goes into public repositories (addresses, hostnames, identities, real data, people's names); use placeholders.
> - Every PR meets the definition of done and carries a label. Until Gate β, at least 3 out of 5 PRs go towards validating value. Releases follow a weekly train.
> - Code is never reviewed by the session that wrote it. The owner also reviews security PRs and changes to `.github/` and the CI scripts. The review runs from the script on the base branch.
> - Changelog entries only as fragments in `changelog.d/`; an N-1 → N upgrade test from the first release.
> - Commits from the container keep the default identity; merge by squash only.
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
## Label: value | gate-beta | security | infra | docs
```

### 17.4 Security PR checklist (owner)
Single-model mode: all 7 points (about 10 minutes). Two-model mode, with the second model as a required AI check: points 1, 2, 5 and 7 (about 5 minutes). Use the full checklist for any new network path, new role or new source of secrets. No `security` PR is merged without the checklist.

1. Does a missing identity, header or role end in rejection (fail closed)?
2. Is the role checked on the server for every new route, action and tool?
3. Has a secret been added to a service that does not need it (especially an internet-facing one)?
4. Has outbound network access or a new port been added?
5. Is there a negative test (a forbidden case returns a rejection)?
6. Is the action written to the audit log, with nothing secret logged?
7. Is the change in the changelog (a security fragment) and in docs/security.md?

### 17.5 AI review brief (for the review session)
> You are an independent reviewer. You receive the PR diff, the related ADR and a checklist. You do not have the author's reasoning. Look for reasons not to merge the PR: correctness bugs, fail-open behaviour, missing role checks, leaked secrets, new network paths, missing negative tests, deviations from the ADR, broken upgrades, and claims in the docs that the code does not deliver. For each finding, give its severity (high/medium/low), file:line, a concrete failure scenario and a proposed fix. Do not invent anything. List uncertainties separately under "to verify", not as findings. If you find nothing of high severity, say so explicitly: "no high-severity findings".

### 17.6 Gate (outline)
```
Gate <name>: (1) installation and time to value … (2) quality: metric, threshold, sample, interval, who decides … (3) performance/memory on hardware … (4) upgrade … (5) security … (6) communication of limitations …
Pre-registration: <file, commit>. What happens if it fails: <fallback>.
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

## 18. Changes since earlier versions

### 18.1 Version 1.2 (since 1.1)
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

### 18.2 Version 1.1 (since 1.0, after the review of 2026-11-28)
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
