# Skill: Independent Review

**Status:** draft guidance; automated quality gates and review assignment are not fully implemented.  
**Version:** 1.0.0  
**Owner:** Quality & Engineering  
**Permissions:** this skill grants no merge, approval, deployment or policy override permissions.

## Purpose
Independently evaluate a proposed change against its requirements, architecture, security constraints and evidence.

## When to use
Use for code, documentation, configuration, prompt, manifest and architecture reviews before integration or release.

## When not to use
Do not approve work without access to the exact diff, target commit, acceptance criteria and relevant test evidence. Do not self-approve high-risk work.

## Prerequisites
- Identify exact PR/commit and base revision.
- Read linked requirements, ADRs and acceptance criteria.
- Identify risk class and required independent reviewers.

## Inputs
Diff, requirement IDs, acceptance criteria, tests, architecture decisions, threat model and deployment context.

## Procedure
1. Compare each change against the stated scope and acceptance criteria.
2. Inspect correctness, edge cases, error handling and regressions.
3. Review authorization, data boundaries, secrets, prompt injection and external side effects.
4. Verify test evidence against the exact commit; distinguish unrun from failed.
5. Check documentation, changelog, migrations and rollback/runbook impact.
6. Record findings by severity with file/line references.
7. Return approved, rejected or needs_changes; never merge or deploy on the reviewer's own authority.

## Tool references
Use repository diff, test and CI read interfaces when granted. Merge, branch protection, deployment and approval actions require separate authorization.

## Output contract
Decision (approved, rejected or needs_changes), findings, severity, exact references, evidence checked, residual risks and required follow-up.

## Quality checklist
- [ ] Every acceptance criterion evaluated.
- [ ] Exact commit SHA verified.
- [ ] Negative and failure paths considered.
- [ ] Security boundaries reviewed.
- [ ] Test evidence is reproducible.
- [ ] No unsupported approval or merge claim.

## Failure modes
Return needs_changes when evidence is incomplete, scope is ambiguous, tests do not cover risk or a policy boundary is unclear. Escalate critical security findings immediately.

## Example
For a Kernel change, inspect transaction boundaries, state transitions, concurrency behavior, event persistence, tests for rollback and the exact merged SHA before recommending approval.
