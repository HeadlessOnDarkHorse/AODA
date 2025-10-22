const xpathToCss = require('xpath-to-css');
const xpath = process.argv[2];
console.log(xpathToCss(xpath));
