# API Documentation Template

Use this template when documenting REST API endpoints. API docs answer: "How do I call this API, what will it return, and what can go wrong?"

## Writing Effective API Docs

- Document the contract, not the implementation — consumers care about inputs and outputs
- Include realistic example values, not placeholders like "string" or "number"
- Document every error the consumer might encounter, not just the happy path
- Group endpoints by resource, not by HTTP method

---

# [Service/API Name] API Documentation

## Base URL

```
Production: https://api.example.com/v1
Staging:    https://api-staging.example.com/v1
```

## Authentication

[Describe the authentication method.]

All requests require a Bearer token in the `Authorization` header:

```
Authorization: Bearer <token>
```

Tokens are obtained from [describe how to get a token]. Tokens expire after [duration].

## Common Patterns

### Pagination

List endpoints return paginated results:

```json
{
  "data": [...],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 150,
    "total_pages": 8
  }
}
```

Query parameters:
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `page` | integer | `1` | Page number (1-indexed) |
| `per_page` | integer | `20` | Items per page (max 100) |

### Error Responses

All errors follow this format:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable description",
    "details": [
      {
        "field": "email",
        "message": "Must be a valid email address"
      }
    ]
  }
}
```

### Common Error Codes

| HTTP Status | Code | Description |
|-------------|------|-------------|
| 400 | `VALIDATION_ERROR` | Request body or parameters are invalid |
| 401 | `UNAUTHORIZED` | Missing or expired authentication token |
| 403 | `FORBIDDEN` | Valid token but insufficient permissions |
| 404 | `NOT_FOUND` | Resource does not exist |
| 409 | `CONFLICT` | Resource already exists or state conflict |
| 429 | `RATE_LIMITED` | Too many requests, retry after `Retry-After` header |
| 500 | `INTERNAL_ERROR` | Unexpected server error |

### Rate Limiting

Rate limits are returned in response headers:

```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640000000
```

---

## [Resource Name]

### Create [Resource]

`POST /resources`

Creates a new [resource].

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | Yes | Display name (1-255 characters) |
| `email` | string | Yes | Valid email address |
| `role` | string | No | One of: `admin`, `member`, `viewer`. Defaults to `member` |

**Example Request:**

```bash
curl -X POST https://api.example.com/v1/resources \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "role": "admin"
  }'
```

**Response (201 Created):**

```json
{
  "id": "res_abc123",
  "name": "Jane Smith",
  "email": "jane@example.com",
  "role": "admin",
  "created_at": "2025-01-15T10:30:00Z",
  "updated_at": "2025-01-15T10:30:00Z"
}
```

**Errors:**

| Status | Code | Cause |
|--------|------|-------|
| 400 | `VALIDATION_ERROR` | Missing required fields or invalid values |
| 409 | `CONFLICT` | Email already in use |

### List [Resources]

`GET /resources`

Returns a paginated list of [resources].

**Query Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `page` | integer | `1` | Page number |
| `per_page` | integer | `20` | Results per page (max 100) |
| `sort` | string | `created_at` | Sort field: `name`, `created_at`, `updated_at` |
| `order` | string | `desc` | Sort order: `asc`, `desc` |
| `search` | string | — | Filter by name (partial match) |

**Example Request:**

```bash
curl https://api.example.com/v1/resources?page=1&per_page=10&sort=name&order=asc \
  -H "Authorization: Bearer <token>"
```

**Response (200 OK):**

```json
{
  "data": [
    {
      "id": "res_abc123",
      "name": "Jane Smith",
      "email": "jane@example.com",
      "role": "admin",
      "created_at": "2025-01-15T10:30:00Z"
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 1,
    "total_pages": 1
  }
}
```

### Get [Resource]

`GET /resources/:id`

Returns a single [resource] by ID.

**Path Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `id` | string | Resource ID (e.g., `res_abc123`) |

**Response (200 OK):**

```json
{
  "id": "res_abc123",
  "name": "Jane Smith",
  "email": "jane@example.com",
  "role": "admin",
  "created_at": "2025-01-15T10:30:00Z",
  "updated_at": "2025-01-15T10:30:00Z"
}
```

**Errors:**

| Status | Code | Cause |
|--------|------|-------|
| 404 | `NOT_FOUND` | No resource with this ID |

### Update [Resource]

`PATCH /resources/:id`

Updates an existing [resource]. Only include fields that should change.

**Request Body:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | No | New display name |
| `role` | string | No | New role |

**Example Request:**

```bash
curl -X PATCH https://api.example.com/v1/resources/res_abc123 \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "role": "viewer"
  }'
```

**Response (200 OK):**

```json
{
  "id": "res_abc123",
  "name": "Jane Smith",
  "email": "jane@example.com",
  "role": "viewer",
  "created_at": "2025-01-15T10:30:00Z",
  "updated_at": "2025-01-16T14:00:00Z"
}
```

### Delete [Resource]

`DELETE /resources/:id`

Permanently deletes a [resource].

**Response (204 No Content):**

No response body.

**Errors:**

| Status | Code | Cause |
|--------|------|-------|
| 404 | `NOT_FOUND` | No resource with this ID |
