# Skill: Mission and Task Planning

**Status:** draft guidance; Kernel DAG validation and plan versioning are not yet complete.  
**Version:** 1.0.0  
**Owner:** Agent Platform  
**Permissions:** this skill grants no task creation, assignment or dispatch permissions.

## Purpose
Convert an approved mission objective into a clear, reviewable task plan with explicit dependencies and acceptance criteria.

## When to use
Use when a mission has a defined objective, constraints, budget, owner and expected outcome.

## When not to use
Do not plan from ambiguous objectives, missing approvals, unknown data classification or constraints that make the work unsafe or infeasible.

## Prerequisites
- Read mission and project snapshots.
- Identify scope, deadlines, budget, risk and allowed capabilities.
- Know the available agent/tool catalog; do not infer permission from capability.

## Inputs
Mission objective, project context, constraints, available capabilities, budget, deadlines and acceptance requirements.

## Procedure
1. Identify milestones and independently verifiable outcomes.
2. Break work into atomic tasks with one primary result each.
3. Specify title, purpose, role, inputs, outputs, priority, risk and acceptance criteria.
4. Add dependencies only when a real prerequisite exists.
5. Check the proposed graph for direct and indirect cycles.
6. Identify review/security tasks and human approvals.
7. Estimate effort and cost as estimates, label uncertainty and include contingency.
8. Return a deterministic proposal; do not persist or dispatch it.

## Tool references
Read-only project/mission and catalog interfaces when granted. Kernel is the only authority for validating and persisting the plan.

## Output contract
Structured plan with task IDs/temporary keys, dependencies, role/capability requirements, acceptance criteria, estimates, risks and unresolved decisions.

## Quality checklist
- [ ] Every task has observable acceptance criteria.
- [ ] No dependency cycle exists in the proposed graph.
- [ ] Inputs and outputs are explicit.
- [ ] Security and review work are included.
- [ ] Budget and assumptions are visible.
- [ ] No unauthorized dispatch or state mutation.

## Failure modes
Stop and ask for clarification when the objective conflicts with constraints, dependencies cannot be resolved or a cycle cannot be removed without changing scope.

## Example
For a documentation portal feature, create tasks for requirements, content changes, anchor/navigation tests, CI checks and independent review; make the build task depend on implementation and tests.
