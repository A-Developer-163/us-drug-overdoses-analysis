import express from 'express'
import dotenv from 'dotenv' 

dotenv.config()

const connection = mysql.createConnection({
  host: process.env.DB_PASSWORD,
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  database: process.env.DB_USER
})

connection.connect()

connection.query('SELECT 1 + 1 AS solution', (err, rows, fields) => {
  if (err) throw err

  console.log('The solution is: ', rows[0].solution)
})

connection.end()
