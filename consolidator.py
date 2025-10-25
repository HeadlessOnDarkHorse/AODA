import json
import csv
import execjs

def xpath_to_css(xpath):
    """
    Converts an XPath to a CSS selector using the xpath-to-css library.

    Args:
        xpath (str): The XPath to convert.

    Returns:
        str: The CSS selector.
    """
    try:
        context = execjs.compile("""
            const xpathToCss = require('xpath-to-css');
            function convert(xpath) {
                return xpathToCss(xpath);
            }
        """)
        return context.call("convert", xpath)
    except Exception as e:
        print(f"Could not convert XPath to CSS selector: {xpath} - {e}")
        return xpath

def consolidate_results(axe_results_path, ibm_results_path, pa11y_results_path):
    """
    Consolidates accessibility scan results from Axe, IBM, and pa11y scanners.
    Args:
        axe_results_path (str): The path to the Axe results JSON file.
        ibm_results_path (str): The path to the IBM results JSON file.
        pa11y_results_path (str): The path to the pa11y results JSON file.
    Returns:
        list: A list of consolidated accessibility issues.
    """
    with open(axe_results_path, 'r') as f:
        axe_results = json.load(f)

    with open(ibm_results_path, 'r') as f:
        ibm_results = json.load(f)

    with open(pa11y_results_path, 'r') as f:
        pa11y_results = json.load(f)

    consolidated_issues = []
    issue_keys = set()

    # Process Axe results
    for violation in axe_results.get('violations', []):
        for node in violation.get('nodes', []):
            selector = node.get('target')[0]
            issue_key = (violation.get('id'), selector)
            if issue_key not in issue_keys:
                issue = {
                    'ruleId': violation.get('id'),
                    'wcag': violation.get('tags'),
                    'description': violation.get('description'),
                    'helpUrl': violation.get('helpUrl'),
                    'html': node.get('html'),
                    'selector': selector,
                    'impact': violation.get('impact'),
                    'scanners': ['Axe']
                }
                consolidated_issues.append(issue)
                issue_keys.add(issue_key)

    # Process IBM results
    for result in ibm_results.get('results', []):
        if result.get('value', [None, 'PASS'])[1] != 'PASS':
            rule_id = result.get('ruleId')
            selector = xpath_to_css(result.get('path').get('dom'))
            issue_key = (rule_id, selector)
            if issue_key not in issue_keys:
                issue = {
                    'ruleId': rule_id,
                    'wcag': [],
                    'description': result.get('message'),
                    'helpUrl': None,
                    'html': result.get('snippet'),
                    'selector': selector,
                    'impact': result.get('value')[0],
                    'scanners': ['IBM']
                }
                consolidated_issues.append(issue)
                issue_keys.add(issue_key)
            else:
                # Add scanner to existing issue
                for existing_issue in consolidated_issues:
                    if (existing_issue['ruleId'], existing_issue['selector']) == issue_key:
                        if 'IBM' not in existing_issue['scanners']:
                            existing_issue['scanners'].append('IBM')
                        break

    # Process pa11y results
    for result in pa11y_results:
        selector = result.get('selector')
        issue_key = (result.get('code'), selector)
        if issue_key not in issue_keys:
            issue = {
                'ruleId': result.get('code'),
                'wcag': [],
                'description': result.get('message'),
                'helpUrl': None,
                'html': result.get('context'),
                'selector': selector,
                'impact': result.get('type'),
                'scanners': ['pa11y']
            }
            consolidated_issues.append(issue)
            issue_keys.add(issue_key)
        else:
            # Add scanner to existing issue
            for existing_issue in consolidated_issues:
                if (existing_issue['ruleId'], existing_issue['selector']) == issue_key:
                    if 'pa11y' not in existing_issue['scanners']:
                        existing_issue['scanners'].append('pa11y')
                    break

    return consolidated_issues

if __name__ == '__main__':
    consolidated = consolidate_results('axe_results.json', 'ibm_results.json', 'pa11y_results.json')
    with open('consolidated_results.json', 'w') as f:
        json.dump(consolidated, f, indent=2)

    print(f"Consolidated {len(consolidated)} issues into consolidated_results.json")
