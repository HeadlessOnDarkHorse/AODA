# A11y Scanner

This project is a multi-scanner accessibility testing tool. It uses Axe, IBM Equal Access, and pa11y to scan a single URL and generate a consolidated report.

## How it Works

The scanner is orchestrated by the `main.py` script, which performs the following steps:

1.  **Runs the Axe scanner:** The `axe_scanner.py` script launches a Playwright browser, injects the `axe-core` library, and runs an accessibility scan. The results are saved to `axe_results.json`.
2.  **Runs the IBM Equal Access scanner:** The `ibm_scanner.py` script launches a Playwright browser, injects the IBM Accessibility Checker engine, and runs an accessibility scan. The results are saved to `ibm_results.json`.
3.  **Runs the pa11y scanner:** The `pa11y_scanner.py` script uses a subprocess to run the `pa11y` command-line tool. The results are saved to `pa11y_results.json`.
4.  **Consolidates the results:** The `consolidator.py` script reads the three JSON files, normalizes the data, and de-duplicates the results. The final, consolidated report is saved to `consolidated_results.json`.

## Dependencies

This project has both Python and Node.js dependencies.

### Python

The Python dependencies are listed in the `requirements.txt` file. To install them, run:
```
pip install -r requirements.txt
```
You will also need to install the Playwright browser binaries:
```
playwright install
```

### Node.js

The Node.js dependencies are listed in the `package.json` file. To install them, run:
```
npm install
```

## Usage

To run a scan, use the `main.py` script:
```
python3 main.py <url>
```
For example:
```
python3 main.py https://www.google.com
```

## Output

The consolidated report is saved to `consolidated_results.json`. It is a JSON array of objects, where each object represents a unique accessibility issue. The structure of each object is as follows:

```json
{
  "ruleId": "The ID of the accessibility rule that was violated.",
  "wcag": [
    "An array of WCAG success criteria related to the rule."
  ],
  "description": "A description of the accessibility issue.",
  "helpUrl": "A URL with more information about the rule.",
  "html": "A snippet of the HTML code that contains the issue.",
  "selector": "A CSS selector that identifies the element with the issue.",
  "impact": "The severity of the issue (e.g., 'critical', 'serious', 'moderate', 'minor').",
  "scanners": [
    "An array of the scanners that detected the issue (e.g., 'Axe', 'IBM', 'pa11y')."
  ]
}
```
