# Task Tracking

This directory tracks project work across sprints, features, and bugs.

## Directory Structure

```
tasks/
├── sprints/       # Sprint planning and retrospectives
├── features/      # Feature-specific task lists
└── bugs/          # Bug reports and tracking
```

## Sprint Organization

Each sprint gets its own markdown file: `sprints/YYYY-MM-DD.md`

### Sprint Template

```markdown
# Sprint [Name] - [Dates]

## Goals
1. [Primary goal]
2. [Secondary goal]
3. [Stretch goal]

## Tasks

### To Do
- [ ] [Task description]
- [ ] [Task description]

### In Progress
- [ ] [Task description] (@assignee)
- [ ] [Task description] (@assignee)

### Completed
- [x] [Task description]
- [x] [Task description]

## Blocked
- [ ] [Task description] - Blocked by [reason]

## Retro
### What Went Well
-

### What Could Be Improved
-

### Action Items
-
```

## Feature Task Organization

Each major feature gets its own file: `features/[feature-name].md`

### Feature Template

```markdown
# [Feature Name]

## Overview
[Brief description of the feature]

## User Story
As a [type of user], I want to [action], so that [benefit]

## Tasks

### Backend
- [ ] Design database schema
- [ ] Implement API endpoints
- [ ] Write tests
- [ ] Document API

### Frontend
- [ ] Design UI components
- [ ] Implement state management
- [ ] Connect to API
- [ ] Write tests

### Testing
- [ ] Unit tests
- [ ] Integration tests
- [ ] E2E tests

### Documentation
- [ ] Update CLAUDE.md
- [ ] Update API documentation

## Dependencies
- [Dependency 1]
- [Dependency 2]

## Status
Planning | In Progress | In Review | Complete
```

## Bug Tracking

Bugs are tracked as individual files: `bugs/[bug-id]-[short-description].md`

### Bug Template

```markdown
# [Bug ID] - [Short Description]

**Severity**: Critical / High / Medium / Low

## Description
[Detailed description of the bug]

## Steps to Reproduce
1. [Step 1]
2. [Step 2]
3. [Step 3]

## Expected Behavior
[What should happen]

## Actual Behavior
[What actually happens]

## Environment
- Browser: [Browser + version]
- OS: [Operating system]
- Device: [Desktop/Mobile/Tablet]

## Screenshots
[Attach if applicable]

## Logs/Error Messages
```
[Paste logs here]
```

## Possible Solution
[If known, describe potential fix]

## Assignee
[@username]

## Status
Open | In Progress | In Review | Resolved
```

## Task Status Legend

| Status | Description |
|--------|-------------|
| 📅 Planning | Task is being planned |
| 🚧 In Progress | Currently being worked on |
| ✅ Complete | Task is done |
| 🚫 Blocked | Task cannot proceed |
| ❌ Cancelled | Task will not be done |

## Current Sprint

**Active Sprint**: See `sprints/` directory for the current sprint file.
