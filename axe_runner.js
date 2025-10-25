const { chromium } = require('playwright');
const AxeBuilder = require('@axe-core/playwright').default;
const fs = require('fs');

async function runScan(url, outputPath) {
    const browser = await chromium.launch();
    const context = await browser.newContext();
    const page = await context.newPage();
    await page.goto(url, { waitUntil: 'networkidle' });

    const accessibilityScanResults = await new AxeBuilder({ page }).analyze();

    fs.writeFileSync(outputPath, JSON.stringify(accessibilityScanResults, null, 2));

    await browser.close();
}

const url = process.argv[2];
const outputPath = process.argv[3];

runScan(url, outputPath);
