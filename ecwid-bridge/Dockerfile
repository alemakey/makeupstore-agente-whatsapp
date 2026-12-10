FROM node:20-alpine
WORKDIR /app
COPY package.json server.js lib.js ./
USER node
EXPOSE 8787
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s \
  CMD wget -qO- http://127.0.0.1:8787/health || exit 1
CMD ["node", "server.js"]
