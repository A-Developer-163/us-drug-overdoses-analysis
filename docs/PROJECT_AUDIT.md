# Project Audit Report

**Date**: 2026-04-10  
**Project**: US Drug Death Data Visualization  
**Branch**: `feature/sql-database-creation`

---

## Executive Summary

This audit identified **18 issues** across critical, code quality, type safety, database, and security categories. The most pressing concerns are non-functional visualization pages, broken API endpoints (`/regions`, `/substances`), and type mismatches that could cause runtime errors.

---

## Critical Issues

### 1. Duplicate/Non-functional Route Files
**Severity**: HIGH  
**Location**: `server/src/routes/v1/regions.ts`, `server/src/routes/v1/substances.ts`

**Issue**: Both `regions.ts` and `substances.ts` are copies of the old fatalities route. They query the `drug_fatalities` table instead of their intended data sources.

**Evidence**:
```typescript
// regions.ts line 12 - INCORRECT
const [rows] = await pool.query<FatalityLocation[]>(
    "SELECT * FROM drug_fatalities",  // Should query location data
)
```

**Impact**: These endpoints return incorrect data, breaking the frontend visualizations.

---

### 2. Routes Not Mounted
**Severity**: HIGH  
**Location**: `server/src/routes/api.ts`

**Issue**: Only the `fatalities` router is mounted. The `regions` and `substances` routers exist but are not exposed via the API.

**Current State**:
```typescript
router.use("/fatalities", fatalitiesRouter)
// Missing: router.use("/regions", regionsRouter)
// Missing: router.use("/substances", substancesRouter)
```

**Impact**: `/api/v1/regions` and `/api/v1/substances` endpoints return 404.

---

### 3. Incomplete Visualization Pages
**Severity**: HIGH  
**Location**: 
- `app/src/routes/vis/by-US-region/+page.svelte`
- `app/src/routes/vis/by-demographics/+page.svelte`
- `app/src/routes/vis/by-substances/+page.svelte`

**Issue**: All three visualization pages contain default Svelte template content instead of actual data visualizations.

**Evidence**: The pages show generic SvelteKit boilerplate text like "This is a SvelteKit app" instead of charts or data displays.

**Impact**: Core user-facing features are completely non-functional.

---

## Code Quality Issues

### 4. Unused Middleware
**Severity**: MEDIUM  
**Location**: `server/src/middleware/asyncHandler.ts`, `server/src/middleware/errorHandler.ts`

**Issue**: These middleware utilities are defined but never imported or used. Controllers manually wrap everything in try/catch blocks.

**Impact**: Code duplication, inconsistent error handling patterns across the codebase.

**Recommendation**: Either use the middleware consistently or remove the files.

---

### 5. Console.log in Production Code
**Severity**: LOW  
**Location**: `server/src/index.ts:35`

**Issue**:
```typescript
console.log(`Server running on http://localhost:${PORT}`)
```

**Impact**: ESLint warning (`no-console: 'warn'`), not suitable for production logging.

**Recommendation**: Use a proper logging library like `winston` or `pino`.

---

### 6. Unnecessary Custom Middleware
**Severity**: LOW  
**Location**: `server/src/index.ts:14-26`

**Issue**: Custom middleware overrides `res.json` solely to set UTF-8 charset, which Express does by default.

**Impact**: Unnecessary complexity, potential for bugs.

**Recommendation**: Remove this middleware.

---

## Type Safety Issues

### 7. Type Mismatches Between Frontend/Backend
**Severity**: MEDIUM  
**Location**: `server/src/types.ts` vs `app/src/lib/types.ts`

**Issue**: Backend types extend `RowDataPacket` from mysql2, but frontend types don't. This means types aren't truly shared despite similar structures.

**Backend**:
```typescript
export interface DrugFatality extends RowDataPacket {
    fatality_id: number
    // ...
}
```

**Frontend**:
```typescript
export interface DrugFatality {
    fatality_id: number
    // ...
}
```

**Impact**: Cannot safely share types between frontend and backend.

---

### 8. Sex Enum Mismatch
**Severity**: MEDIUM  
**Location**: `server/sql/02_schema.sql:90` vs `server/src/types.ts:3`

**Issue**: SQL schema defines 4 values but TypeScript only allows 2.

**SQL**:
```sql
sex ENUM('Female', 'Male', 'Other', 'Unknown') DEFAULT 'Unknown'
```

**TypeScript**:
```typescript
type SexType = 'Female' | 'Male';
```

**Impact**: Database records with 'Other' or 'Unknown' will cause type errors or runtime issues.

---

## Database Issues

### 9. SQL File Naming Typo
**Severity**: LOW  
**Location**: `server/sql/01_ceate_database_load_initial_data.sql`

**Issue**: Filename has "ceate" instead of "create".

**Impact**: Unprofessional appearance, confusion for developers.

---

### 10. Incomplete Location Data Population
**Severity**: MEDIUM  
**Location**: `server/sql/04_populate_tables.sql:251-256`

**Issue**: Schema defines county foreign keys in `fatality_locations` but the populate script only inserts city IDs, not county IDs.

**Schema**:
```sql
residence_county_id INT UNSIGNED,
injury_county_id INT UNSIGNED,
death_county_id INT UNSIGNED,
```

**Populate Script**: Only populates `residence_city_id`, `injury_city_id`, `death_city_id`.

**Impact**: County data cannot be queried despite being in the schema.

---

## Git/Repository Issues

### 11. Untracked Files
**Severity**: LOW  
**Location**: Project root

**Issue**: Many important files are untracked:
- `.claude/` directory
- `.gitignore` (should be committed!)
- `docs/` directory
- `elt-pipeline/` directory

**Impact**: These files won't be available to other developers.

**Recommendation**: Commit these files or add appropriate `.gitignore` entries.

---

### 12. Modified Pre-commit Hook
**Severity**: LOW  
**Location**: `app/.husky/pre-commit`

**Issue**: File shows as modified in git status. Current content: `npx lint-staged`

**Note**: This appears correct but should be committed.

---

## Configuration Issues

### 13. Duplicate Research Questions
**Severity**: LOW  
**Location**: `app/src/routes/+page.svelte:11-12`

**Issue**: Homepage has two "Dummy 1" entries in the research questions list.

**Impact**: Unprofessional, suggests incomplete work.

---

## Security/Best Practices

### 14. No CORS Configuration
**Severity**: MEDIUM  
**Location**: `server/src/index.ts`

**Issue**: The `cors` package is installed but not configured.

**Impact**: Frontend may not be able to call backend in production due to CORS restrictions.

**Recommendation**:
```typescript
import cors from 'cors'
app.use(cors({
    origin: process.env.FRONTEND_URL || 'http://localhost:5173'
}))
```

---

### 15. No Rate Limiting
**Severity**: MEDIUM  
**Location**: `server/src/index.ts`

**Issue**: No rate limiting middleware configured.

**Impact**: API is vulnerable to abuse and denial-of-service attacks.

**Recommendation**: Add `express-rate-limit` middleware.

---

### 16. Missing Environment Variable Validation
**Severity**: MEDIUM  
**Location**: `server/src/index.ts`

**Issue**: No validation that required environment variables exist before starting the server.

**Impact**: Server may crash with unclear errors if env vars are missing.

**Recommendation**: Add validation at startup:
```typescript
const requiredEnvVars = ['DB_HOST', 'DB_PORT', 'DB_USER', 'DB_PASSWORD', 'DB_NAME'];
requiredEnvVars.forEach(varName => {
    if (!process.env[varName]) {
        throw new Error(`Missing required environment variable: ${varName}`);
    }
});
```

---

## Architecture/Organization

### 17. Inconsistent API Pattern Usage
**Severity**: LOW  
**Location**: `server/src/routes/v1/`

**Issue**: The project documents a Route-Controller-Service (RCS) pattern, but `regions.ts` and `substances.ts` embed database queries directly instead of using services.

**Impact**: Inconsistent code organization, harder to maintain.

---

## Summary Statistics

| Category | Count |
|----------|-------|
| Critical | 3 |
| Code Quality | 3 |
| Type Safety | 2 |
| Database | 2 |
| Git/Repository | 2 |
| Configuration | 1 |
| Security | 3 |
| Architecture | 1 |
| **Total** | **17** |

---

## Recommended Action Plan

### Phase 1: Critical Fixes (Week 1)
1. Fix `regions.ts` and `substances.ts` routes to query correct data
2. Mount all routers in `api.ts`
3. Implement actual visualization pages
4. Fix Sex enum type mismatch

### Phase 2: Code Quality (Week 2)
5. Either use existing middleware consistently or remove it
6. Replace `console.log` with proper logging
7. Remove unnecessary UTF-8 charset middleware
8. Complete county data population in SQL scripts

### Phase 3: Security & Hardening (Week 3)
9. Add CORS configuration
10. Add rate limiting
11. Add environment variable validation
12. Fix SQL filename typo

### Phase 4: Cleanup (Week 4)
13. Commit or gitignore untracked files
14. Fix duplicate research questions on homepage
15. Unify types between frontend/backend
16. Ensure consistent RCS pattern usage

---

## Additional Notes

- The ELT pipeline directory exists but was not audited as it's outside the main application code
- SQL stored procedures exist in `server/sql/procedures/` but were not reviewed in this audit
- The project uses Husky + lint-staged for pre-commit hooks (correctly configured)
- Both Prettier and ESLint are configured with different settings for app vs server (intentional)
