# System Overview Template

Use this template when documenting an existing system or subsystem at a high level. A system overview answers: "What does this system do, how is it structured, and how do the pieces fit together?"

---

# [System Name] — System Overview

## Purpose

[Two to three sentences: what this system does, who uses it, and what problem it solves.]

## Architecture

[High-level diagram showing the major components and their relationships.]

```mermaid
graph TB
    subgraph Clients
        Web[Web Application]
        Mobile[Mobile App]
    end

    subgraph API Layer
        Gateway[API Gateway]
        Auth[Authentication]
    end

    subgraph Services
        ServiceA[Service A]
        ServiceB[Service B]
    end

    subgraph Data
        DB[(Primary Database)]
        Cache[(Cache)]
        Queue[Message Queue]
    end

    Web --> Gateway
    Mobile --> Gateway
    Gateway --> Auth
    Gateway --> ServiceA
    Gateway --> ServiceB
    ServiceA --> DB
    ServiceA --> Cache
    ServiceB --> DB
    ServiceB --> Queue
```

## Key Components

| Component | Location | Responsibility |
|-----------|----------|----------------|
| [Component A] | `src/path/to/component-a` | [What it does in one sentence] |
| [Component B] | `src/path/to/component-b` | [What it does in one sentence] |
| [Component C] | `src/path/to/component-c` | [What it does in one sentence] |

### [Component A]

[One to two paragraphs describing this component: what it does, how it works, and any important patterns or conventions it follows.]

Key files:
- `src/path/to/main-file` — [What this file does]
- `src/path/to/config` — [What this file configures]

### [Component B]

[Repeat for each major component.]

## Data Flow

[Sequence diagram showing the primary use case — how a typical request flows through the system.]

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Service
    participant Database
    participant Cache

    User->>API: Request
    API->>Cache: Check cache
    alt Cache hit
        Cache-->>API: Cached result
    else Cache miss
        API->>Service: Process request
        Service->>Database: Query
        Database-->>Service: Result
        Service-->>API: Response
        API->>Cache: Store in cache
    end
    API-->>User: Response
```

## Tech Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| Language | [e.g., TypeScript] | [e.g., 5.3] | [Primary language] |
| Runtime | [e.g., Node.js] | [e.g., 20 LTS] | [Server runtime] |
| Framework | [e.g., Express] | [e.g., 4.18] | [HTTP framework] |
| Database | [e.g., PostgreSQL] | [e.g., 16] | [Primary data store] |
| Cache | [e.g., Redis] | [e.g., 7.2] | [Caching and sessions] |

## External Dependencies

| Dependency | Purpose | Documentation |
|------------|---------|---------------|
| [Service name] | [What it provides] | [Link to docs] |

## Entry Points

| Entry Point | Description |
|-------------|-------------|
| `src/index.ts` | Application bootstrap and server startup |
| `src/routes/` | HTTP route definitions |
| `src/jobs/` | Background job definitions |

## Configuration

| Variable | Description | Required |
|----------|-------------|----------|
| `DATABASE_URL` | PostgreSQL connection string | Yes |
| `REDIS_URL` | Redis connection string | Yes |
| `PORT` | Server port | No (default: 3000) |

## Key Business Rules

[List any important business rules or invariants that are not obvious from the code. These are things that a new developer needs to know to avoid introducing bugs.]

- [Business rule 1 — e.g., "Orders cannot be modified after they are shipped"]
- [Business rule 2 — e.g., "User emails must be unique across all tenants"]
