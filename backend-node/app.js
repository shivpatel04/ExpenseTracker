const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const authRoutes = require('./src/routes/authRoutes');
const transactionRoutes = require('./src/routes/transactionRoutes');
const analysisRoutes = require('./src/routes/analysis');

const app = express();

// Middleware
app.use(cors());
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

//routes
app.use('/auth', authRoutes);
app.use('/transactions', transactionRoutes);
app.use('/analysis', analysisRoutes);
//test route
app.get('/', (req, res) => {
    res.json({ message: 'Welcome to the expense tracker api!' });
});



module.exports = app;
