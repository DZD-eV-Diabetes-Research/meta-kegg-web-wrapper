#!/bin/bash
# bun install && bun run build &&
docker run -it --user $(id -u):$(id -g) -v ./frontend:/app oven/bun:1.3.14 /bin/sh -c "cd /app && bun install --frozen-lockfile && bunx nuxi generate"
# wrong file linke because it was made in docker
rm ./frontend/dist
ln -s .output/public ./frontend/dist
