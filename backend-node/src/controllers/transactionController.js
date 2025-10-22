const Transaction = require('../models/Transaction');

//add transaction
exports.addTransaction = async (req, res) => {
    try {
        const { type, category, amount, date } = req.body;

        if (!type || !category || !amount) {
            return res.status(400).json({ message: 'Type, category, and amount are required' });
        }

        const transaction = new Transaction({
            user: req.user.userId, //from auth middleware
            type,
            category,
            amount,
            date: date || Date.now()
        });

        await transaction.save();
        res.status(201).json({ message: 'Transaction added successfully', transaction });
    } catch (error) {
        console.error('Add transaction error:', error);
        res.status(500).json({ message: 'Server error' });
    }
};

//get transactions
exports.getTransactions = async (req, res) => {
    try {
        const transactions = await Transaction.find({ user: req.user.userId }).sort({ date: -1 });
        res.json(transactions);
    } catch (error) {
        console.error('Get transactions error:', error);
        res.status(500).json({ message: 'Server error' });
    }
};