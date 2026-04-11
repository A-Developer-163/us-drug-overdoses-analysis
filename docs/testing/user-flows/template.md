# User Flow Test Template

## Flow Name

**Description**: Brief description of this user journey

**User Story**: As a [type of user], I want to [action], so that [benefit]

**Priority**: High / Medium / Low

---

## Preconditions

- [ ] User is on [starting page]
- [ ] User has [required permissions/access]
- [ ] [Other conditions]

## Steps

| Step | Action | Expected Result | Status |
|------|--------|-----------------|--------|
| 1 | [User action] | [System response] | 📅 |
| 2 | [User action] | [System response] | 📅 |
| 3 | [User action] | [System response] | 📅 |

## Alternative Paths

### Path A: [Description]
1. [User action]
2. [Expected result]

### Path B: [Description]
1. [User action]
2. [Expected result]

## Error Scenarios

| Scenario | Expected Behavior | Status |
|----------|------------------|--------|
| [Error condition] | [Error message/handling] | 📅 |
| [Error condition] | [Error message/handling] | 📅 |

## Acceptance Criteria

- [ ] [Criteria 1]
- [ ] [Criteria 2]
- [ ] [Criteria 3]

## Test Implementation

### E2E Test (Playwright)
```typescript
// Location: app/tests/e2e/
test('[flow-name]', async ({ page }) => {
  // Test implementation
});
```

### Integration Tests
```typescript
// Location: app/tests/integration/
// or server/tests/integration/
```

## Notes

- Additional context or considerations
- Links to related tickets/docs
- blockers or dependencies
