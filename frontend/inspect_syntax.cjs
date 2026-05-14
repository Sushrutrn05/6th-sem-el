const fs = require('fs');
const text = fs.readFileSync('src/components/PredictionTerminal.jsx', 'utf8');
const lines = text.split(/\r?\n/);
console.log('line count', lines.length);
for (let i = 220; i < 360 && i < lines.length; i++) {
  console.log(`${i+1}: ${lines[i]}`);
}
