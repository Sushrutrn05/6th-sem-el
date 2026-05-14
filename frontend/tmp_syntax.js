const fs = require('fs');
const text = fs.readFileSync('src/components/PredictionTerminal.jsx', 'utf8');
const lines = text.split(/\r?\n/);
for (let i = 0; i < lines.length; i++) {
  if (lines[i].includes('<') && lines[i].includes('>') && lines[i].includes('className')) {
    // print candidate lines
  }
}
console.log('line count', lines.length);
for (let i = 430; i < 500 && i < lines.length; i++) {
  console.log(`${i+1}: ${lines[i]}`);
}
