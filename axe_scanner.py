import asyncio
import json
from playwright.async_api import async_playwright
import argparse

async def run_axe_scan(url):
    """
    Runs an Axe accessibility scan on the given URL.

    Args:
        url (str): The URL to scan.
    """
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(url)

        # Inject the Axe script
        await page.add_script_tag(path='node_modules/axe-core/axe.min.js')

        # Run the scanner
        results = await page.evaluate('axe.run()')

        await browser.close()

        with open('axe_results.json', 'w') as f:
            json.dump(results, f, indent=2)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('url')
    args = parser.parse_args()
    asyncio.run(run_axe_scan(args.url))
