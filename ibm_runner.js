const { chromium } = require('playwright');
const { getCompliance } = require('accessibility-checker');
const fs = require('fs');

async function runScan(url, outputPath) {
    const browser = await chromium.launch();
    const context = await browser.newContext();
    const page = await context.newPage();
    await page.goto(url, { waitUntil: 'networkidle' });

    const results = await getCompliance(page, 'IBM_Accessibility');

    fs.writeFileSync(outputPath, JSON.stringify(results, null, 2));

    await browser.close();
}

const url = process.argv[2];
const outputPath = process.argv[3];

runScan(url, outputPath);
