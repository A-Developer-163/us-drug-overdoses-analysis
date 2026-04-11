# API Documentation

This directory contains documentation for all API endpoints in the project.

## Base URL

**Development**: `http://localhost:3000/api/v1`

**Production**: `https://[your-domain]/api/v1`

## Response Format

All API responses follow a consistent envelope format:

### Success Response
```json
{
  "success": true,
  "data": { ... }
}
```

### Error Response
```json
{
  "success": false,
  "message": "Error description"
}
```

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request succeeded |
| 400 | Bad Request - Invalid input |
| 404 | Not Found - Resource not found |
| 500 | Internal Server Error - Server error |

## Authentication

*Currently: No authentication required*

*Future: Add authentication documentation here*

## Rate Limiting

*Currently: No rate limiting*

*Future: Add rate limiting documentation here*

## Endpoints

### Fatalities

#### List All Fatalities
```http
GET /api/v1/fatalities
```

**Response**: Array of fatality objects

**Example**:
```json
{
  "success": true,
  "data": [
    {
      "fatality_id": 1,
      "age": 45,
      "race_name": "White",
      "ethnicity_name": "Non-Hispanic",
      "sex": "Male"
    }
  ]
}
```

#### Get Fatality by ID
```http
GET /api/v1/fatalities/:id
```

**Parameters**:
- `id` (number) - Fatality ID

**Response**: Single fatality object

**Example**:
```json
{
  "success": true,
  "data": {
    "fatality_id": 1,
    "age": 45,
    "race_name": "White",
    "ethnicity_name": "Non-Hispanic",
    "sex": "Male"
  }
}
```

**Error Response** (404):
```json
{
  "success": false,
  "message": "Fatality not found"
}
```

**Error Response** (400):
```json
{
  "success": false,
  "message": "Invalid id parameter"
}
```

### Regions

#### Get Regional Data
```http
GET /api/v1/regions
```

**Response**: Regional statistics

### Substances

#### Get Substance Data
```http
GET /api/v1/substances
```

**Response**: Substance statistics

## Data Models

### DrugFatality
```typescript
interface DrugFatality {
  fatality_id: number
  age: number | null
  race_name: string | null
  ethnicity_name: string | null
  sex: 'Female' | 'Male' | null
}
```

### FatalityLocation
```typescript
interface FatalityLocation {
  fatality_id: number
  residence_city_name: string | null
  injury_city_name: string | null
  death_city_name: string | null
}
```

### FatalitySubstance
```typescript
interface FatalitySubstance {
  fatality_id: number
  substance_id: number
  substance_name: string
}
```

## Error Handling

All errors return a consistent format:

```json
{
  "success": false,
  "message": "Human-readable error message"
}
```

### Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| Database Error | Server cannot connect to database | Check server logs |
| Invalid id parameter | Non-numeric ID provided | Use numeric ID |
| Fatality not found | ID doesn't exist | Verify ID exists |

## Versioning

Current version: `v1`

Breaking changes will increment the version number (e.g., `/api/v2/`)

## Testing

Use the provided API client in `app/src/lib/api.ts`:

```typescript
import { fetchFatalities, fetchFatality } from '$lib/api'

// Get all fatalities
const fatalities = await fetchFatalities()

// Get single fatality
const fatality = await fetchFatality(1)
```

## Changelog

### v1.0.0 (Current)
- Initial API release
- Fatalities endpoints
- Regions endpoint
- Substances endpoint
