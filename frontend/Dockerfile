FROM oven/bun:latest AS builder

WORKDIR /app

# Install dependencies
COPY package.json package-lock.json ./
RUN bun install

# Copy source and build config
COPY . .

# Build the frontend
RUN bun run build

# Production stage
FROM oven/bun:latest

WORKDIR /app

# Copy built files from builder
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/src/server.js ./src/server.js

# Expose production port
EXPOSE 3000

# Run production server
CMD ["bun", "run", "src/server.js"]