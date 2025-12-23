import express from 'express'
import dotenv from 'dotenv'
import morgan from 'morgan';
import logger from './logger';
// load in the environment variables
dotenv.config();

const app = express();
const port = process.env.PORT;

const stream = {
  write: (message) => logger.info(message.trim())
};

// Middleware
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(morgan('dev'));
app.use(morgan('combined', { stream }));

// Error handling middleware

// Routes
app.get("/", (req, res) => {
  res.json({ message: "ok" });
});

// logger checks
app.get('/health', (req, res) => {
  logger.info('Health check route hit');
  res.send('OK');
});

app.get('/error', (req, res) => {
  logger.error('Something went wrong');
  res.status(500).send('Error');
})

// Start sever
app.listen(port, () => {
  console.log(`Server listening at http://localhost:${port}`);})
