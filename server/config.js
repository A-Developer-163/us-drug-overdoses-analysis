// where the configuration settings go
import { configDotenv } from "dotenv"

const config = {
    db: 
    {
    // Get configuration files 
    host: 'localhost',
    user: 'your_username',
    password: 'your_password',
    database: 'your_database',
    connectTimeout: 10000
    },
    amountPerPage: 100,
}
module.exports = config