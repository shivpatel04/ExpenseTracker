const mongoose = require('mongoose');

const analysisSchema = new mongoose.Schema({
    user: { type: mongoose.Schema.Types.ObjectId, ref: 'User', required: true },
    inputSnapshot: { type: Object, required: true }, //income,expenses 
    output: { type: Object, required: true }, //ml reccommendations
    createdAt: { type: Date, default: Date.now }
});

module.exports = mongoose.model('Analysis', analysisSchema);