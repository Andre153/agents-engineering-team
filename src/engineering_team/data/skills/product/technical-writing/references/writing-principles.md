# Writing Principles for Technical Documentation

## Core Principles

### 1. Accuracy Over Completeness

A short, accurate document is more valuable than a comprehensive one with guesses.

**Before writing any claim, verify it:**
- File paths — do they exist?
- Function names — are they spelled correctly?
- Behavior descriptions — does the code actually do this?
- Configuration values — are the defaults correct?

**Anti-pattern:** Writing "the system probably uses..." or "this should work by..." — if you're not sure, check the code.

### 2. Concrete Over Abstract

Every technical statement should be traceable to specific code.

**Bad:**
> The authentication module validates user credentials and manages sessions.

**Good:**
> `AuthService.validateCredentials()` in `src/auth/service.ts` verifies the email/password against bcrypt hashes stored in the `users` table. On success, it creates a session via `SessionStore.create()` in `src/auth/session.ts`, which stores a signed JWT in an HTTP-only cookie.

The good version tells the reader exactly where to look and what to expect.

### 3. Structure for Scanning

Developers don't read docs linearly. They scan headings, find their section, read it, and leave.

**Optimize for this pattern:**
- **Headings** — descriptive, not clever. "Authentication Flow" not "How We Keep the Bad Guys Out"
- **First sentence** — summarize the section. Readers decide whether to keep reading based on the first line.
- **Tables** — use for any structured data (endpoints, configuration, comparisons)
- **Bullet points** — use for lists of 3+ items
- **Code blocks** — use for anything the reader might copy or reference in code
- **Bold** — use for key terms on first introduction

**Anti-pattern:** Long paragraphs with important details buried in the middle.

### 4. Show Don't Tell

A diagram communicates structure faster than prose.

**Use diagrams for:**
- System architecture (flowchart) — which components exist and how they connect
- Request flows (sequence diagram) — how a request moves through layers
- Data models (ER diagram) — entities and their relationships
- State machines (state diagram) — how entities change state
- Class hierarchies (class diagram) — inheritance and composition

**Don't use diagrams for:**
- Simple lists of items (use a table or bullet list instead)
- One-to-one relationships (just mention it in text)
- Obvious flows (a single function call doesn't need a sequence diagram)

### 5. Write for the Midnight Reader

Imagine your reader is debugging a production issue at 11 PM. They need a specific answer, fast. They don't have time to read background context or philosophical musings about system design.

**What the midnight reader needs:**
- Answer first, context second
- Exact file paths and function names
- Copy-pasteable commands and code examples
- Consistent terminology (don't alternate between "user", "account", and "member" for the same concept)
- Links to related docs instead of duplicated content

**Anti-pattern:** Starting a section with three paragraphs of history before getting to the information the reader needs.

### 6. Documentation as Code

Documentation should be treated like code:
- **Version controlled** — lives in the repository, not in a wiki that drifts
- **Reviewed** — documentation changes in PRs when behavior changes
- **Tested** — commands in the README actually work; file paths in docs actually exist
- **Maintained** — stale docs are bugs, not low-priority cleanup tasks

## Audience Analysis

Before writing, identify who will read the document and what they need:

### Internal Developer (same team)
- **Knows:** The domain, the tech stack, team conventions
- **Needs:** Specific implementation details, edge cases, "why" behind decisions
- **Style:** Can use team jargon and abbreviations, skip basic explanations

### Internal Developer (different team)
- **Knows:** The tech stack broadly, maybe the domain at a high level
- **Needs:** System overview, API contracts, integration guide
- **Style:** Define domain terms, explain conventions, link to detailed docs

### New Team Member
- **Knows:** General software development, maybe the tech stack
- **Needs:** Setup guide, architecture overview, key concepts, where to start reading
- **Style:** No jargon without definition, step-by-step instructions, "codebase tour"

### External API Consumer
- **Knows:** Their own system, HTTP/REST conventions
- **Needs:** Authentication, endpoints, request/response schemas, error handling
- **Style:** Self-contained, no internal implementation details, working examples

## Common Anti-Patterns

### The Wall of Text
**Problem:** Dense paragraphs with no structure.
**Fix:** Break into sections with headings. Use lists and tables. Short paragraphs (3-4 sentences max).

### The Aspirational Doc
**Problem:** Documents what the system *should* do or *will* do, not what it *does*.
**Fix:** Only document current behavior. Use "Open Questions" or "Future Work" sections for planned changes.

### The Copy-Paste README
**Problem:** Generic template with placeholder text left in.
**Fix:** Every section should contain project-specific content or be removed. An empty section is worse than no section.

### The Outdated Reference
**Problem:** File paths, function names, or behavior descriptions that no longer match the code.
**Fix:** Verify references before publishing. Include "Last verified" dates for complex docs. Set up documentation review as part of the PR process.

### The Kitchen Sink
**Problem:** One massive document that covers everything about the system.
**Fix:** Split into focused documents (overview, API, onboarding, etc.) that link to each other. Each document should have a clear audience and purpose.

### The Jargon Minefield
**Problem:** Document assumes the reader knows all domain terms and acronyms.
**Fix:** Define terms on first use. Include a "Key Concepts" section for domain-specific vocabulary.
