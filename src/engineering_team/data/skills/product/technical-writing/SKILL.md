---
name: technical-writing
description: "Technical documentation expertise with templates for specs, ADRs, API docs, system overviews, READMEs, and onboarding guides. Includes writing principles, file placement conventions, and document templates."
---

# Technical Writing

## Quick Reference

| Resource | Description | Location |
|----------|-------------|----------|
| Writing Principles | Core principles, anti-patterns, audience analysis | [writing-principles.md](references/writing-principles.md) |
| Tech Spec Template | Architecture, components, data flow, error handling | [tech-spec-template.md](references/tech-spec-template.md) |
| ADR Template | Status, context, decision, alternatives, consequences | [adr-template.md](references/adr-template.md) |
| API Doc Template | Endpoints, authentication, request/response schemas | [api-doc-template.md](references/api-doc-template.md) |
| System Overview Template | Architecture diagram, components, tech stack, data flow | [system-overview-template.md](references/system-overview-template.md) |
| README Template | Quick start, architecture, project structure, development | [readme-template.md](references/readme-template.md) |
| Onboarding Guide Template | Setup, key concepts, codebase tour, common workflows | [onboarding-guide-template.md](references/onboarding-guide-template.md) |
| ADR Index Template | Starter template for docs/adr/README.md | [adr-index-template.md](assets/adr-index-template.md) |

## Writing Principles

### Accuracy Over Completeness
Document what exists, not what you wish existed. A short, accurate document is more valuable than a comprehensive one with guesses. If you're unsure about something, verify it in the code before writing it down.

### Concrete Over Abstract
**Bad:** "The service handles authentication."
**Good:** "The `AuthService` in `src/auth/service.ts` validates JWT tokens using the `jsonwebtoken` library. Tokens are verified against the public key stored in `config/keys/public.pem`."

Specificity makes documentation useful. Abstract descriptions could apply to any project — concrete descriptions help the reader understand *this* project.

### Structure for Scanning
Readers don't read documentation linearly. They scan for the section they need, read it, and leave. Optimize for this:
- Use descriptive headings that tell readers what's in each section
- Lead with the most important information in each section
- Use tables for structured data (endpoints, configuration, comparisons)
- Use bullet points for lists, not paragraphs
- Use code blocks for anything that appears in code

### Show Don't Tell
Use Mermaid diagrams for:
- System architecture and component relationships
- Request flows and sequence interactions
- Data models and entity relationships
- State machines and lifecycle transitions

A well-labeled diagram communicates structure faster than prose.

### Write for the Midnight Reader
Your reader is a developer at 11 PM, debugging a production issue or trying to understand unfamiliar code. They are stressed, possibly unfamiliar with the system, and looking for a specific answer. Write for them:
- Put the answer first, context second
- Use consistent terminology — don't alternate between synonyms
- Include code examples they can copy
- Link to related documents rather than repeating information

### Documentation as Code
- Documentation lives in version control alongside the code it describes
- Use Markdown — it renders on GitHub, in IDEs, and in documentation tools
- Stale documentation is a bug — treat it with the same urgency as a failing test
- Review documentation in pull requests when the documented behavior changes

## Document Types Overview

| Type | Audience | When to Write |
|------|----------|---------------|
| Technical Spec | Developers implementing a feature | Before building a new feature or system |
| ADR | Future developers and architects | When making a significant architectural or technology decision |
| API Documentation | API consumers (internal or external) | When creating or modifying API endpoints |
| System Overview | New team members, architects reviewing the system | When a system exists but has no high-level documentation |
| README | Anyone encountering the project for the first time | Every project should have one; update when setup changes |
| Onboarding Guide | New developers joining the team | When the team is growing or onboarding is taking too long |

## File Placement Conventions

```
project-root/
├── README.md                          # Project README (always at root)
├── docs/
│   ├── overview.md                    # System overview
│   ├── onboarding.md                  # Onboarding guide
│   ├── specs/
│   │   └── [feature]-spec.md          # Technical specifications
│   ├── api/
│   │   └── [service]-api.md           # API documentation
│   └── adr/
│       ├── README.md                  # ADR index (use asset template)
│       ├── 001-[decision].md          # First decision
│       ├── 002-[decision].md          # Second decision
│       └── ...
```

### Conventions
- Use lowercase, hyphen-separated file names: `user-auth-spec.md` not `UserAuthSpec.md`
- ADRs are numbered sequentially starting at `001`
- Keep `README.md` at the project root — don't move it into `docs/`
- Create the `docs/` directory only when you have content for it — don't create empty directory structures
- If the project already has a documentation convention, follow it instead of this one
