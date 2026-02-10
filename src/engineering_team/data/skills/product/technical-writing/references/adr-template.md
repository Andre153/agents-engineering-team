# Architecture Decision Record Template

Use this template when documenting a significant technical or architectural decision. ADRs capture the context, reasoning, and consequences of decisions so future readers understand *why* something was done, not just *what* was done.

## When to Write an ADR

Write an ADR when:
- Choosing between technologies, frameworks, or libraries
- Deciding on an architectural pattern or approach
- Making a trade-off that future developers might question
- Changing a previously documented decision
- Adopting a new convention or standard

## Numbering Convention

ADRs are numbered sequentially: `001-use-postgresql.md`, `002-adopt-event-sourcing.md`, etc. Never reuse a number, even if a decision is superseded.

## Status Values

| Status | Meaning |
|--------|---------|
| **Proposed** | Under discussion, not yet accepted |
| **Accepted** | Decision has been made and is in effect |
| **Superseded by ADR-NNN** | Replaced by a newer decision |
| **Deprecated** | No longer relevant but kept for historical context |

---

# ADR-NNN: [Short Decision Title]

## Status
[Proposed | Accepted | Superseded by ADR-NNN | Deprecated]

## Date
[YYYY-MM-DD]

## Context

[Describe the situation that led to this decision. What problem are you solving? What constraints exist? What forces are at play?]

[Be specific about the technical context — what does the system look like today? What requirements drove this decision?]

## Decision

[State the decision clearly in one or two sentences.]

[Then explain the decision in more detail: what will be built, what approach will be used, what conventions will be followed.]

## Alternatives Considered

### [Alternative 1 Name]
**Description:** [Brief description of this alternative.]

**Pros:**
- [Advantage 1]
- [Advantage 2]

**Cons:**
- [Disadvantage 1]
- [Disadvantage 2]

**Why rejected:** [One sentence explaining why this wasn't chosen.]

### [Alternative 2 Name]
**Description:** [Brief description of this alternative.]

**Pros:**
- [Advantage 1]

**Cons:**
- [Disadvantage 1]

**Why rejected:** [One sentence explaining why this wasn't chosen.]

## Consequences

### Positive
- [Benefit 1 of this decision]
- [Benefit 2 of this decision]

### Negative
- [Trade-off 1 that we accept]
- [Trade-off 2 that we accept]

### Risks
- [Risk 1 and how we'll mitigate it]
- [Risk 2 and how we'll monitor for it]

## References

- [Link to relevant documentation, RFC, or discussion]
- [Link to related ADR if this supersedes or builds on another decision]
