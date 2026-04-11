# Documentation

This directory contains all project documentation organized by purpose.

## Structure

```
docs/
├── README.md              # This file - documentation overview
├── testing/               # Testing documentation
│   ├── test-strategy.md   # Overall testing approach
│   ├── test-catalog.md    # Inventory of all tests
│   ├── test-coverage.md   # Coverage goals and reports
│   └── user-flows/        # User journey test scenarios
├── tasks/                 # Task tracking
│   ├── README.md          # Task tracking overview
│   ├── sprints/           # Sprint planning and retros
│   ├── features/          # Feature-specific task lists
│   └── bugs/              # Bug reports and tracking
└── api/                   # API documentation
    └── README.md          # API endpoints and contracts
```

## Documentation Guidelines

### When to Update Documentation

| Activity | Documentation Update |
|----------|---------------------|
| Add new API endpoint | Update `docs/api/README.md` |
| Write new test | Update `docs/testing/test-catalog.md` |
| Start new sprint | Create `docs/tasks/sprints/YYYY-MM-DD.md` |
| Find new bug | Create `docs/tasks/bugs/[id]-[desc].md` |
| Change project structure | Update `CLAUDE.md` |
| Update coverage | Update `docs/testing/test-coverage.md` |

### Documentation Standards

1. **Keep it current** - Update docs when code changes
2. **Be specific** - Include examples and code snippets
3. **Link related docs** - Cross-reference between files
4. **Use templates** - Follow provided templates for consistency
5. **Version control** - Commit docs with code changes

### Quick Links

- **Project Overview**: See `CLAUDE.md` in root
- **Testing Strategy**: `docs/testing/test-strategy.md`
- **API Reference**: `docs/api/README.md`
- **Current Sprint**: `docs/tasks/sprints/`
- **Claude Instructions**: `.claude/instructions.md`

## Contributing

When contributing to this project:

1. Read relevant documentation before making changes
2. Update documentation as part of your pull request
3. Follow documentation templates
4. Link related documentation in code comments

## Need Help?

- Check `CLAUDE.md` for project context
- See specific documentation directory for your topic
- Review `.claude/instructions.md` for AI assistance guidelines
