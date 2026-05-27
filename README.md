## Project Overview

This is a full-stack data visualisation app for analyzing US accidental drug death.

**Data Source**: https://catalog.data.gov/dataset/accidental-drug-related-deaths-2012-2024


### Frontend
- **Framework**: SvelteKit (Svelte 5)
- **Visualization**: D3.js
- **Language**: TypeScript
- **Build Tool**: Vite

### Backend
- **Framework**: Express.js
- **Database**: MySQL 8.0
- **Language**: TypeScript
- **Testing**: Vitest
- **API Pattern**: Route-Controller-Service (RCS)

### Elt and analysis Pipeline
- **Language**: Python 3
- **Processing**: Jupyter Notebooks

### Deployment

- **Containerization**: Docker & Docker Compose


## Quick Start

### Using Docker

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd US-drug-death-data-visualisation
   ```

2. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

3. **Start all services**
   ```bash
   sudo docker compose up -d
   ```

4. **Access the application**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:3000
   - Database: localhost:3306

### Manual Development Setup

#### Prerequisites
- Node.js 18+
- MySQL 8.0
- Python 3.10+

#### Frontend Setup
```bash
cd app
npm install
npm run dev
```

#### Backend Setup
```bash
cd server
npm install

# Setup database
cd src/bash && ./run_sql.sh

# Start development server
npm run dev
```

#### Database Initialization

Database scripts must be executed in order from `server/sql/`:
1. `01_create_database_load_initial_data.sql` - Create database and load initial data
2. `02_schema.sql` - Define tables and relationships
3. `03_create_indexes.sql` - Create indexes
4. `04_populate_tables.sql` - Populate tables with data
5. `05_create_research_question_queries.sql` - Create pre-built queries

## API Endpoints

All endpoints are prefixed with `/api/v1/`.

### Fatalities
- `GET /fatalities` - List fatalities with (optional) pagination
- Query params: `page`, `limit`, `sort`, `order`
- `GET /fatalities/:id` - Get specific fatality by ID

### Dashboard
- `GET /regions` - Dashboard data aggregated by region
- `GET /substances` - Dashboard data aggregated by substance

### API Response Format

**Success:**
```json
{
  "success": true,
  "data": { ... }
}
```

**Paginated Response:**
```json
{
  "success": true,
  "data": [...],
  "pagination": {
    "page": 1,
    "limit": 50,
    "total": 10000,
    "totalPages": 200,
    "hasNext": true,
    "hasPrev": false
  }
}
```

**Error:**
```json
{
  "success": false,
  "message": "Error description"
}
```


## License

This project is licensed under the terms of the MIT license.
