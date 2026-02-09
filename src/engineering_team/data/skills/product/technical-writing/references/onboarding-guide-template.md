# Onboarding Guide Template

Use this template when creating a guide for new developers joining a team or project. An onboarding guide answers: "How do I set up my environment, understand the codebase, and start contributing?"

## Writing Effective Onboarding Guides

- Test the guide by following it on a clean machine — every step must work
- Include exact commands, not "install the dependencies"
- Call out common gotchas and platform-specific issues
- Point to *where* to learn things, not just *what* to learn

---

# [Project Name] — Onboarding Guide

## Welcome

[One paragraph: what this project is, what the team works on, and what a new developer's first few weeks will look like.]

## Environment Setup

### Prerequisites

Ensure you have the following installed:

| Tool | Version | Installation |
|------|---------|-------------|
| [Tool 1] | [version]+ | [install command or link] |
| [Tool 2] | [version]+ | [install command or link] |
| [Tool 3] | [version]+ | [install command or link] |

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd <project-name>
```

### Step 2: Install Dependencies

```bash
[exact install command]
```

### Step 3: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and set the following values:

| Variable | Where to Get It |
|----------|----------------|
| `DATABASE_URL` | [How to get this value] |
| `API_KEY` | [How to get this value] |

### Step 4: Set Up the Database

```bash
[database setup commands]
```

### Step 5: Verify Everything Works

```bash
[command to run the application]
[command to run the tests]
```

You should see [expected output description]. If you encounter issues, see [Troubleshooting](#troubleshooting).

## Architecture Overview

[Brief architecture description — 3-5 sentences summarizing how the system is structured. Include a diagram.]

```mermaid
graph TB
    A[Component A] --> B[Component B]
    B --> C[Component C]
```

For full architecture details, see [docs/overview.md](docs/overview.md).

## Key Concepts

[Define the domain-specific terms and concepts a new developer needs to know. These are things that aren't obvious from reading the code.]

| Concept | Definition |
|---------|-----------|
| [Term 1] | [What it means in this project] |
| [Term 2] | [What it means in this project] |
| [Term 3] | [What it means in this project] |

## Codebase Tour

Start by reading these files to understand how the system works:

| Order | File/Directory | What You'll Learn |
|-------|---------------|-------------------|
| 1 | `src/[entry-point]` | How the application starts up |
| 2 | `src/[routes or handlers]` | How requests are handled |
| 3 | `src/[models or schema]` | The data model |
| 4 | `src/[core logic]` | The main business logic |
| 5 | `tests/[example test]` | How tests are structured |

## Common Workflows

### Making a Code Change

```bash
# Create a branch
git checkout -b feature/your-feature

# Make changes, then run tests
[test command]

# Commit and push
git add -A
git commit -m "Description of change"
git push -u origin feature/your-feature
```

Then open a pull request on [GitHub/GitLab/etc.].

### Running Specific Tests

```bash
# Run a single test file
[command to run one test file]

# Run tests matching a pattern
[command to run tests by pattern]
```

### Debugging

[Describe how to debug: how to attach a debugger, where to find logs, how to enable verbose logging.]

```bash
[debug command]
```

## Troubleshooting

### [Common Issue 1]
**Symptom:** [What the developer sees]
**Cause:** [Why it happens]
**Fix:** [Exact steps to resolve]

### [Common Issue 2]
**Symptom:** [What the developer sees]
**Cause:** [Why it happens]
**Fix:** [Exact steps to resolve]

## Getting Help

- **Documentation:** [Link to docs folder or wiki]
- **Team channel:** [Slack/Teams channel name]
- **Code owners:** [Who to ask about what]
