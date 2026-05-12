export const config = {
	server: {
		port: parseInt(process.env.PORT || "3000", 10),
	},

	rateLimit: {
		windowMs: parseInt(process.env.RATE_LIMIT_WINDOW_MS || "900000", 10), // 15 minutes
		max: parseInt(process.env.RATE_LIMIT_MAX_REQUESTS || "200", 10),
	},

	pagination: {
		defaultLimit: parseInt(process.env.PAGINATION_DEFAULT_LIMIT || "50", 10),
		minLimit: parseInt(process.env.PAGINATION_MIN_LIMIT || "1", 10),
		maxLimit: parseInt(process.env.PAGINATION_MAX_LIMIT || "500", 10),
	},

	database: {
		connectionLimit: parseInt(process.env.DB_CONNECTION_LIMIT || "10", 10),
		queueLimit: parseInt(process.env.DB_QUEUE_LIMIT || "0", 10),
	},
} as const
