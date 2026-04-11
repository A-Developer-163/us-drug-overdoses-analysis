# Testing Strategy

## Development Approach: TDD (Test-Driven Development)

This project follows **Test-Driven Development**:
1. Write a failing test (RED)
2. Write minimal code to pass (GREEN)
3. Improve the code (REFACTOR)

## Testing Pyramid
       /\
      /E2E\      10% - Critical user flows
     /------\
    /Integration\  30% - API contracts
   /------------\
  /   Unit Tests  \  60% - Business logic
 /----------------\

## Test Commands

### Frontend
```bash
# Watch mode for TDD
cd app
npm run test:unit

# Run tests once
npm run test

# Coverage (add to package.json if needed)
npm run test:unit -- --coverage
```

### Backend
```bash
# Note: Backend tests need to be set up
cd server
npm run test  # Add test script to package.json
```

### ELT Pipeline
```bash
# Note: Python tests need to be set up
cd elt-pipeline
pytest  # Or: python -m pytest
```

## Coverage Targets

| Type | Target | Current | Notes |
|------|--------|---------|-------|
| Unit (Frontend) | 80% | TBD | Vitest + Testing Library |
| Unit (Backend) | 70% | TBD | Need to add test framework |
| Integration | 60% | TBD | API contract tests |
| E2E | Critical flows only | TBD | Playwright configured |

## Test Organization

### Frontend Tests (`app/`)
- Unit tests: Co-located with components (`.spec.ts` or `.test.ts`)
- Integration tests: `tests/integration/`
- E2E tests: `tests/e2e/` (Playwright)

### Backend Tests (`server/`)
- Unit tests: `src/**/*.test.ts` or `tests/unit/`
- Integration tests: `tests/integration/`
- API contract tests: `tests/api/`

### ELT Pipeline Tests (`elt-pipeline/`)
- Unit tests: `tests/unit/`
- Integration tests: `tests/integration/`
- Data validation tests: `tests/data/`

## Current Test Status

### Frontend (app/)
- ✅ Vitest configured
- ✅ Playwright installed
- ⏳ Existing tests to be catalogued
- ⏳ Coverage to be measured

### Backend (server/)
- ✅ TypeScript configured
- ❌ Test framework not set up (add Vitest or Jest)
- ❌ No tests written yet

### ELT Pipeline (elt-pipeline/)
- ❌ pytest not configured
- ❌ No tests written yet

## Next Steps

1. **Backend Testing**: Add Vitest to server/package.json
2. **ELT Testing**: Add pytest to elt-pipeline
3. **Test Catalog**: Document all existing tests in `test-catalog.md`
4. **Coverage**: Set up coverage reporting
5. **CI/CD**: Integrate tests into CI pipeline
