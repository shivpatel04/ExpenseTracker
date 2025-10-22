const express = require('express');
const router = express.Router();
const {addTransaction, getTransactions} = require('../controllers/transactionController');
const auth = require("../middleware/auth");

//post //add transaction//incomeexpenses
router.post('/', auth, addTransaction);

//get transactions // fetch user transactions
router.get('/', auth, getTransactions);

module.exports = router;