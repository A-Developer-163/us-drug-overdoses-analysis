# Test Coverage Report

## Current Coverage

### Frontend (app/)
```bash
# Run coverage report
cd app
npm run test:unit -- --coverage
```

| Metric | Target | Current | Gap |
|--------|--------|---------|-----|
| Statements | 80% | TBD | - |
| Branches | 75% | TBD | - |
| Functions | 80% | TBD | - |
| Lines | 80% | TBD | - |

### Backend (server/)
| Metric | Target | Current | Gap |
|--------|--------|---------|-----|
| Statements | 70% | TBD | - |
| Branches | 65% | TBD | - |
| Functions | 70% | TBD | - |
| Lines | 70% | TBD | - |

### ELT Pipeline (elt-pipeline/)
| Metric | Target | Current | Gap |
|--------|--------|---------|-----|
| Statements | 60% | TBD | - |
| Branches | 55% | TBD | - |
| Functions | 60% | TBD | - |
| Lines | 60% | TBD | - |

## Coverage by Module

### Frontend Modules

| Module | Coverage | Priority | Notes |
|--------|----------|----------|-------|
| `api.ts` | TBD | High | Core API client |
| `components/` | TBD | High | UI components |
| `routes/` | TBD | High | Page logic |

### Backend Modules

| Module | Coverage | Priority | Notes |
|--------|----------|----------|-------|
| `controllers/` | TBD | High | Request handling |
| `services/` | TBD | High | Business logic |
| `routes/` | TBD | Medium | Route definitions |
| `middleware/` | TBD | Medium | Middleware logic |

### ELT Pipeline Modules

| Module | Coverage | Priority | Notes |
|--------|----------|----------|-------|
| Data cleaning | TBD | High | Core pipeline |
| Data loading | TBD | High | Database writes |
| Data validation | TBD | High | Quality checks |

## Coverage Goals Timeline

### Phase 1: Foundation
- [ ] Set up test framework for backend (Vitest)
- [ ] Set up test framework for ELT (pytest)
- [ ] Establish baseline coverage

### Phase 2: Critical Path Coverage
- [ ] Test all API endpoints
- [ ] Test core ELT pipeline functions
- [ ] Test critical UI components

### Phase 3: Comprehensive Coverage
- [ ] Reach 80% coverage on frontend
- [ ] Reach 70% coverage on backend
- [ ] Reach 60% coverage on ELT pipeline

## Coverage Exclusions

### Intentionally Uncovered Code

The following code areas are excluded from coverage targets:

1. **Configuration files** - Static config that doesn't need tests
2. **Type definitions** - TypeScript types don't generate runtime code
3. **Development tools** - Build scripts, linters, etc.
4. **Mock data** - Test fixtures and sample data

### Exclusion Configuration

Add to respective test configs:

```javascript
// vitest.config.js
coverage: {
  exclude: [
    'node_modules/',
    'dist/',
    'build/',
    '*.config.js',
    '*.config.ts',
    '**/*.d.ts',
    '**/types.ts',
  ]
}
```

## Continuous Coverage Monitoring

Recommended: Set up coverage reporting in CI/CD pipeline

```yaml
# Example GitHub Actions step
- name: Run tests with coverage
  run: npm run test:coverage

- name: Upload coverage
  uses: codecov/codecov-action@v3
```

## Last Updated

*This file should be updated after each test run or weekly sprint.*
