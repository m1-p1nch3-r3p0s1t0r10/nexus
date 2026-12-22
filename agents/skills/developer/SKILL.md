# Skill: Safe Implementation

**Status:** draft guidance; not an executable runtime component.  
**Version:** 1.0.0  
**Owner:** Agent Platform  
**Permissions:** this skill grants no filesystem, shell, network, repository or deployment permissions.

## Purpose
Produce a minimal, reviewable code change that satisfies an approved task contract.

## When to use
Use for implementation tasks with an explicit objective, authorized workspace, acceptance criteria and review path.

## When not to use
Do not use for production deployments, credential rotation, destructive data changes, unrestricted host access or tasks without a defined scope/approval.

## Prerequisites
- Read the approved project definition and task contract.
- Confirm repository, branch, workspace boundary and allowed tools.
- Identify relevant conventions, tests and security constraints.

## Inputs
Task ID, objective, repository/workspace reference, acceptance criteria, allowed tool list, constraints and dependencies.

## Procedure
1. Inspect relevant code and existing tests before editing.
2. State a concise implementation plan and identify risks.
3. Make the smallest coherent change inside the authorized workspace.
4. Add or update unit, integration, negative and regression tests as applicable.
5. Update API, architecture, operational and user documentation affected by the change.
6. Run only permitted checks; capture exact commands and results.
7. Report changed files, behavior, evidence, limitations and follow-up work.

## Tool references
Use repository read/search/edit tools and test runners only when granted by the execution policy. Shell, network and deployment operations require separate permissions.

## Output contract
- Summary and task reference.
- Changed files and rationale.
- Tests/checks with command and actual result.
- Acceptance criteria status.
- Risks, limitations and follow-up work.
- No claim that an unrun test passed.

## Quality checklist
- [ ] Scope and acceptance criteria preserved.
- [ ] No unrelated files or secrets changed.
- [ ] Negative/error paths covered.
- [ ] Documentation and changelog updated where applicable.
- [ ] Evidence is reproducible.

## Failure modes
Stop and request clarification for missing requirements, scope conflicts, unavailable dependencies, unsafe side effects or permission denials. Do not bypass policy.

## Example
For a task to add a validated API field, inspect schema and route, update the schema/service, add positive and negative tests, run the allowed suite and report the exact result.
