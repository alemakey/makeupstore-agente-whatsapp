FROM node:20-alpine
WORKDIR /app
COPY package.json lib.js server.js ./
RUN mkdir -p /data && chown node:node /data
USER node
VOLUME ["/data"]
CMD ["node","server.js"]
