# README Template

Use this template for project READMEs. A README answers: "What is this, how do I run it, and where do I start?"

## Writing a Good README

- Lead with what the project *does*, not how it's built
- Keep the Quick Start section to under 5 steps — get the reader to a running state fast
- Include actual commands they can copy-paste, not abstract instructions
- Link to detailed docs instead of putting everything in the README

---

# [Project Name]

[One to two sentences describing what this project does and who it's for.]

## Quick Start

```bash
# Clone the repository
git clone <repository-url>
cd <project-name>

# Install dependencies
[package manager install command]

# Set up environment
cp .env.example .env
# Edit .env with your configuration

# Run the application
[start command]
```

The application will be available at `http://localhost:[port]`.

## Architecture

[Brief description of the system architecture — 2-3 sentences maximum.]

```mermaid
graph LR
    Client[Client] --> API[API Server]
    API --> DB[(Database)]
    API --> Cache[(Cache)]
```

For detailed architecture documentation, see [docs/overview.md](docs/overview.md).

## Project Structure

```
src/
├── [directory]/          # [What this directory contains]
├── [directory]/          # [What this directory contains]
├── [directory]/          # [What this directory contains]
└── [entry-point]         # [Application entry point]
```

## Development

### Prerequisites

- [Prerequisite 1] (version X.X+)
- [Prerequisite 2] (version X.X+)

### Running Locally

```bash
[command to start in development mode]
```

### Running Tests

```bash
# Run all tests
[test command]

# Run tests with coverage
[test coverage command]
```

### Linting and Formatting

```bash
[lint command]
[format command]
```

## Configuration

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `DATABASE_URL` | Database connection string | — | Yes |
| `PORT` | Server port | `3000` | No |
| `LOG_LEVEL` | Logging verbosity | `info` | No |

## Deployment

[Brief description of how to deploy, or link to deployment documentation.]

```bash
[deploy command]
```

## Contributing

[Brief contribution guidelines, or link to CONTRIBUTING.md.]

1. Create a branch from `main`
2. Make your changes
3. Run tests: `[test command]`
4. Open a pull request
