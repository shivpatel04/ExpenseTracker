const http = require('http');
const app = require('./app');
const connectDB = require('./src/db/index');
require('dotenv').config();

const PORT = process.env.PORT || 5050;

connectDB();

const server = http.createServer(app);

server.listen(PORT, () => {
  console.log(`backend is running on port ${PORT}`);
});