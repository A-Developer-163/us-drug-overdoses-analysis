# Build SvelteKit frontend
FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./
COPY svelte.config.js vite.config.js ./
RUN npm ci
COPY src/ src/
COPY static/ static/
RUN npm run build

# Production image
FROM node:20-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci --omit=dev

COPY --from=builder /app/build ./build

RUN addgroup -g 1001 -S nodejs && \
    adduser -S nodejs -u 1001 && \
    chown -R nodejs:nodejs /app

USER nodejs

EXPOSE 3000

ENV HOST="0.0.0.0"
ENV PORT="3000"

CMD ["node", "build/index.js"]
