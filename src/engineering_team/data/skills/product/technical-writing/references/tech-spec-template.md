# Technical Specification Template

Use this template when documenting a feature or system before (or during) implementation. A tech spec answers: "What are we building, how does it work, and what are the edge cases?"

---

# [Feature Name] — Technical Specification

## Overview
[One to two sentences: what this feature does and why it exists.]

## Background
[Context that a reader needs to understand the feature. What problem does it solve? What prompted this work? Link to relevant ADRs or prior discussions.]

## Architecture

[High-level Mermaid diagram showing how this feature fits into the system.]

```mermaid
graph TB
    subgraph Existing System
        A[Component A]
        B[Component B]
    end

    subgraph New Feature
        C[New Component]
        D[New Component]
    end

    A --> C
    C --> D
    D --> B
```

## Component Details

### [Component Name]
- **Location:** `src/path/to/component`
- **Responsibility:** [What this component does]
- **Inputs:** [What it receives]
- **Outputs:** [What it produces]
- **Dependencies:** [What it relies on]

### [Component Name]
[Repeat for each component.]

## Data Flow

[Sequence diagram showing how data moves through the system for the primary use case.]

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Service
    participant Database

    Client->>API: Request
    API->>Service: Process
    Service->>Database: Query
    Database-->>Service: Result
    Service-->>API: Response
    API-->>Client: Response
```

## Data Model

[ER diagram or table definitions for any new or modified data structures.]

```mermaid
erDiagram
    EntityA {
        string id PK
        string name
        datetime created_at
    }

    EntityB {
        string id PK
        string entity_a_id FK
        string value
    }

    EntityA ||--o{ EntityB : has
```

### Field Definitions

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | string (UUID) | Yes | Unique identifier |
| `name` | string | Yes | Display name, max 255 characters |
| `created_at` | datetime | Yes | ISO 8601 timestamp, set on creation |

## API Endpoints

[If the feature exposes or modifies API endpoints.]

### `POST /resource`
- **Description:** [What this endpoint does]
- **Authentication:** [Required auth method]
- **Request Body:**
  ```json
  {
    "field": "value"
  }
  ```
- **Response (201):**
  ```json
  {
    "id": "uuid",
    "field": "value",
    "created_at": "2025-01-01T00:00:00Z"
  }
  ```
- **Errors:**
  | Status | Code | Description |
  |--------|------|-------------|
  | 400 | `VALIDATION_ERROR` | Missing or invalid fields |
  | 409 | `ALREADY_EXISTS` | Resource with this identifier already exists |

## Error Handling

| Scenario | Behavior | User Impact |
|----------|----------|-------------|
| [Error scenario] | [How the system handles it] | [What the user sees] |
| Database unavailable | Retry 3 times with exponential backoff, then return 503 | "Service temporarily unavailable" message |

## Configuration

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `FEATURE_ENABLED` | boolean | `false` | Feature flag to enable/disable |
| `MAX_RETRIES` | integer | `3` | Number of retry attempts on failure |

## Known Limitations

- [Limitation 1 and why it exists]
- [Limitation 2 and any planned follow-up work]

## Open Questions

- [ ] [Question that needs to be resolved before or during implementation]
- [ ] [Another open question]
