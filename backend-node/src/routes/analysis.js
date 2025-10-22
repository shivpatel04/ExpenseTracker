const express = require('express');
const axios = require('axios');
const Transaction = require('../models/Transaction');
const router = express.Router();

//get financial analysis + Ml recommendations
router.get('/', async (req, res) => {
    try {
        const transactions = await Transaction.find({user: req.user.userId});

        let totalIncome = 0;
        let totalExpenses = 0;

        transactions.forEach((t) => {
            if (t.type === 'income') {
                totalIncome += t.amount;
            }else if (t.type === 'expense') {
                totalExpenses += t.amount;
            }
        });

        //prepare input snapshot for ml service
        const mlResponse = await axios.post(process.env.ML_SERVICE_URL, {
            totalIncome,
            totalExpenses,
            age: req.user.age || 25,
            dependents: req.user.dependents || 0,
            riskTolerance: req.user.riskTolerance || 'medium'
        });

        res.json({
            totalIncome,
            totalExpenses,
            savings: totalIncome - totalExpenses,
            recommendations: mlResponse.data
        });
    } catch (error) {
        console.error(error);
        res.status(500).json({error: 'error fetching analysis'});

    }
});

module.exports = router;