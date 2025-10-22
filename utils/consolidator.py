import json
import csv

def load_ibm_wcag_mapping(csv_path):
    """
    Loads the IBM rule to WCAG mapping from the rules.csv file.
    Args:
        csv_path (str): The path to the rules.csv file.
    Returns:
        dict: A dictionary mapping IBM rule IDs to a list of WCAG success criteria.
    """
    mapping = {}
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header row
        for row in reader:
            rule_id = row[0].strip('"')
            wcag = [c.strip() for c in row[6].split(',')]
            mapping[rule_id] = wcag
    return mapping

def consolidate_results(axe_results_path, ibm_results_path, ibm_wcag_mapping_path):
    """
    Consolidates accessibility scan results from Axe and IBM scanners.
    Args:
        axe_results_path (str): The path to the Axe results JSON file.
        ibm_results_path (str): The path to the IBM results JSON file.
        ibm_wcag_mapping_path (str): The path to the IBM WCAG mapping CSV file.
    Returns:
        list: A list of consolidated accessibility issues.
    """
    with open(axe_results_path, 'r') as f:
        axe_results = json.load(f)

    with open(ibm_results_path, 'r') as f:
        ibm_results = json.load(f)

    ibm_wcag_mapping = load_ibm_wcag_mapping(ibm_wcag_mapping_path)

    consolidated_issues = []
    issue_keys = set()

    # Process Axe results
    for violation in axe_results.get('violations', []):
        for node in violation.get('nodes', []):
            issue_key = (violation.get('id'), node.get('target')[0])
            if issue_key not in issue_keys:
                issue = {
                    'ruleId': violation.get('id'),
                    'wcag': violation.get('tags'),
                    'description': violation.get('description'),
                    'helpUrl': violation.get('helpUrl'),
                    'html': node.get('html'),
                    'selector': node.get('target')[0],
                    'impact': violation.get('impact'),
                    'scanners': ['Axe']
                }
                consolidated_issues.append(issue)
                issue_keys.add(issue_key)

    # Process IBM results
    for result in ibm_results.get('results', []):
        if result.get('value', [None, 'PASS'])[1] != 'PASS':
            rule_id = result.get('ruleId')
            wcag_sc = ibm_wcag_mapping.get(rule_id)
            if wcag_sc:
                issue_key = (rule_id, result.get('path').get('dom'))
                if issue_key not in issue_keys:
                    issue = {
                        'ruleId': rule_id,
                        'wcag': wcag_sc,
                        'description': result.get('message'),
                        'helpUrl': None,
                        'html': result.get('snippet'),
                        'selector': result.get('path').get('dom'),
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
            else:
                print(f"No WCAG mapping for IBM rule: {rule_id}")

    return consolidated_issues

if __name__ == '__main__':
    ibm_mapping_path = 'equal-access/rule-server/src/static/archives/2025.05.29/doc/rules.csv'
    consolidated = consolidate_results('axe_results.json', 'ibm_results.json', ibm_mapping_path)
    with open('consolidated_results.json', 'w') as f:
        json.dump(consolidated, f, indent=2)

    print(f"Consolidated {len(consolidated)} issues into consolidated_results.json")