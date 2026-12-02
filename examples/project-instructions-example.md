# Example: filled-in project instructions (section 17.1)

An illustrative example of the section 17.1 template filled in for a fictional project. It is not part of the methodology text and changes no rule; the binding wording is always section 17.1 of the pinned version. All names, addresses and values are made up (domain `example.com`); take only the structure.

Project "lumen": open-source collection and analysis of data from a home weather station, a single owner, public repositories on GitHub, target hardware Raspberry Pi.

## Text to paste into the project instructions

```
Project: lumen (collection and analysis of home weather station data). Repositories: github.com/example-org/lumen (product), github.com/example-org/website (website), github.com/xomtra/most (methodology, read only). Source of truth: the files hld/HLD.md and hld/plan.md in the project's shared folder, the ADR register memory/decisions.md and the roadmap memory/roadmap.md; the MOST methodology version 1.5.0 (pinned, tag v1.5.0 in github.com/xomtra/most, commit c229ff20474567e2972f32ebc528651154474ba4; read from the tag, not from main) applies in full; a newer version only after a gap analysis and the owner's consent (14.2); deviations only according to the adoption record approved by the owner (ADR 001). Nothing lasting may exist only in the chat.
Rules:
- Communicate in English, technically and concisely.
- Record new decisions as ADRs (number from the register, context, decision, alternatives, rationale, consequences, HLD/Plan section changed). Once accepted, edit the HLD and Plan directly. Do not change default behaviour without an accepted ADR.
- Content hierarchy: an accepted ADR not yet incorporated → HLD → Plan → roadmap; only an accepted ADR brings a substantive change to the HLD and the Plan. Change the roadmap only through the operations in 4.6, with a source; ideas go to the idea backlog memory/ideas.md; run the consistency check after a change.
- Approval is only an explicit message from the owner; a verdict from an AI reviewer or external reviewer is input, not approval.
- Irreversible steps (deployment, tags, deleting data, outbound messages) only on the owner's direct written instruction in the thread. The owner signs and pushes tags.
- The repositories are public: nothing internal (addresses, hostnames, identities, real data, people's names); use placeholders. Contacts only dev@example.com (development) and support@example.com (support).
- Every PR meets the definition of done (17.3) and carries a label. Until Gate β, at least 3 out of 5 PRs go towards validating value (forecast accuracy and usefulness of alerts). Releases follow a weekly train.
- Code is never reviewed by the session that wrote it. The owner also reviews security PRs and changes to .github/ and the CI scripts. The review runs from the script on the base branch.
- Changelog entries only as fragments in changelog.d/; an N-1 → N upgrade test from the first release.
- Commits from the container keep the default identity, and only if the container's identity is the bot lumen-bot; merge by squash only.
- Migration numbers only from the reservation register memory/reservations.md, ADR numbers only from the ADR register (reservation, section 9); ideas outside the brief go to the idea backlog, not into the code.
- Claims about the state of a repository, release or deployment only when verified, with a link; otherwise "estimate, unverified".
- Threads write to GitHub only under the agent identity lumen-bot, with commits and pushes through the connector or the API; the owner's credentials are never in the agent's environment.
- Only the owner may acknowledge a risk from AI review or switch it off for a PR.
- Numbers in documents are measured, with a commit and a run.
- Assess architecture for security, portability and target hardware requirements (Raspberry Pi 4, 4 GB RAM).
```

## What was filled in compared with the template

| Place in the template | Filled in | Note |
|---|---|---|
| `<name>` | name and a one-sentence purpose | the purpose helps threads judge the scope |
| `<list>` | full repository addresses and the role of each | the methodology repository as "read only"; also add it to the project's repositories so threads can read it |
| `<X.Y.Z>`, `v<X.Y.Z>` | `1.5.0`, tag `v1.5.0`, repository address and the tag's commit | the commit makes the pin unambiguous; "read from the tag, not from main" prevents reading a newer version (14.2) |
| adoption record | reference to ADR 001 | in a new project, adopting MOST is usually the first ADR (14.1) |
| `<language>` | English | |
| generic terms | a specific bot, contacts, registers, "value" for Gate β, target hardware | only where the template speaks generally; the meaning of the rules does not change |

The paths to the source-of-truth files and the sentences on the content hierarchy, approval and irreversible steps stay unchanged; the methodology refers to them. Rules the project adopts differently are not changed in the instructions but recorded in the adoption record (14.1).
