# Architecture Decision Records

This directory contains Architecture Decision Records (ADRs) for the project.

## What is an ADR?

An ADR captures a significant architectural or technical decision along with its context and consequences. ADRs are numbered sequentially and never deleted — superseded decisions are marked as such.

## Decisions

| Number | Title | Status | Date |
|--------|-------|--------|------|
| [001](001-example-decision.md) | [Decision title] | Accepted | YYYY-MM-DD |

## Creating a New ADR

1. Find the next available number (check the table above)
2. Create `NNN-short-title.md` using the [ADR template](../../templates/adr-template.md)
3. Add an entry to the table above
4. Submit with the pull request that implements the decision

## Conventions

- **Numbering:** Sequential, zero-padded to 3 digits (001, 002, ...)
- **File names:** `NNN-short-kebab-case-title.md`
- **Status values:** Proposed, Accepted, Superseded by ADR-NNN, Deprecated
- **Never delete:** Superseded ADRs are kept for historical context
- **One decision per ADR:** If a decision has multiple parts, consider splitting into separate ADRs
