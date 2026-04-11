# Test Catalog

## Feature Coverage Matrix

| Feature | Unit | Integration | E2E | Accessibility | Status |
|---------|------|-------------|-----|---------------|--------|
| Navigation (NavBar) | 📅 | 📅 | 📅 | 📅 | Not Started |
| Footer | 📅 | 📅 | 📅 | 📅 | Not Started |
| Home Page | 📅 | 📅 | 📅 | 📅 | Not Started |
| Visualization: By Region | 📅 | 📅 | 📅 | 📅 | Not Started |
| Visualization: By Demographics | 📅 | 📅 | 📅 | 📅 | Not Started |
| Visualization: By Substances | 📅 | 📅 | 📅 | 📅 | Not Started |
| API: Fatalities List | 📅 | 📅 | 📅 | N/A | Not Started |
| API: Fatality by ID | 📅 | 📅 | 📅 | N/A | Not Started |
| API: Regions Data | 📅 | 📅 | 📅 | N/A | Not Started |
| API: Substances Data | 📅 | 📅 | 📅 | N/A | Not Started |

## Coverage Goals

| Type | Target | Current | Notes |
|------|--------|---------|-------|
| Unit (Frontend) | 80% | TBD | Focus on business logic |
| Unit (Backend) | 70% | TBD | Service layer tests |
| Integration | 60% | TBD | API contract tests |
| E2E | Critical flows | TBD | Main user journeys |

## Test Inventory

### Frontend Component Tests

#### Layout Components
- [ ] `NavBar.svelte` - Navigation behavior
- [ ] `Footer.svelte` - Footer content and links
- [ ] `NavVisButtons.svelte` - Visualization navigation

#### Page Components
- [ ] `+page.svelte` (Home) - Main page layout
- [ ] `about/+page.svelte` - About page
- [ ] `vis/by-US-region/+page.svelte` - Regional visualization
- [ ] `vis/by-demographics/+page.svelte` - Demographics visualization
- [ ] `vis/by-substances/+page.svelte` - Substances visualization
- [ ] `sverdle/+page.svelte` - Game page

#### API Client Tests
- [ ] `api.ts` - API helper functions
- [ ] `types.ts` - Type guards and validation

### Backend API Tests

#### Controllers
- [ ] `fatalities.controller.ts`
  - [ ] `listFatalities` - Returns fatalities array
  - [ ] `getFatalityById` - Returns single fatality
  - [ ] `getFatalityById` - Returns 404 for non-existent ID
  - [ ] `getFatalityById` - Returns 400 for invalid ID

#### Services
- [ ] `fatalities.service.ts`
  - [ ] `getAll` - Database query
  - [ ] `getById` - Database query with parameter

#### Routes
- [ ] `fatalities.route.ts` - Route mounting
- [ ] `regions.ts` - Regions endpoint
- [ ] `substances.ts` - Substances endpoint

### Database Tests
- [ ] Connection pool behavior
- [ ] Stored procedures
- [ ] Data integrity constraints

### ELT Pipeline Tests
- [ ] Data cleaning functions
- [ ] Data transformation logic
- [ ] Data loading validation

## User Flow Tests

See `user-flows/` for detailed user journey test scenarios.
