const mongoose = require('mongoose');

const userSchema = new mongoose.Schema({
    name: { type: String, required: true},
    email: { type: String, required: true, unique: true },
    passwordHash: { type: String, required: true },
    age: { type: Number },
    dependants: { type: Number, default: 0 },
    riskTolerance: { type: String, enum: ['low', 'medium', 'high'], default: 'medium' },
}, { timestamps: true });

module.exports = mongoose.model('User', userSchema);