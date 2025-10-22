import json
from playwright.sync_api import sync_playwright

def run_axe_scan(url):
    """
    Launches a browser, navigates to the given URL, injects the Axe-core
    script, and runs an accessibility scan.

    Args:
        url (str): The URL of the page to scan.

    Returns:
        dict: A dictionary containing the Axe scan results.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)

        # Inject the Axe-core script
        page.add_script_tag(url="https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.4.1/axe.min.js")

        # Run the Axe scan
        results = page.evaluate("axe.run()")

        browser.close()

        return results

if __name__ == '__main__':
    # Example usage:
    test_url = "https://www.google.com"
    scan_results = run_axe_scan(test_url)
    print(json.dumps(scan_results, indent=2))
