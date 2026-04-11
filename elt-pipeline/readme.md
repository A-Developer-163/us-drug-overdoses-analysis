

### Database Setup

1. Open the MySQL terminal.
2. Run the following commands to set up the database schema and user permissions:

source server/src/sql/00_dump.sql
source server/src/sql/06_create_user_and_grant_privileges.sql

> **Note:** Due to `LOAD DATA INFILE` permission restrictions in MySQL, the standard import process had to be adjusted.

### Running the Application

1. Open two separate terminal instances (or split your terminal window).
2. **Terminal 1:** Navigate to the server directory and run:
   ```bash
   cd server
   npm i
   npm run dev
   ```
3. **Terminal 2:** Navigate to the app directory and run:
   ```bash
   cd app
   npm i
   npm run dev
   ```

The web application and server will now be running.

## API Endpoints

The following server routes are available:

- `api/v1/dashboard/demographics`
- `api/v1/dashboard/regions`
- `api/v1/dashboard/substances`



