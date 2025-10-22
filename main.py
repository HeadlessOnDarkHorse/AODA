import argparse
import json
import os
from a11y_scanner.scanners.axe_scanner import run_axe_scan
from a11y_scanner.scanners.ibm_scanner import run_ibm_scan
from utils.consolidator import consolidate_results

def main():
    parser = argparse.ArgumentParser(description='Perform accessibility scans.')
    parser.add_argument('url', help='The URL to scan.')
    args = parser.parse_args()

    url = args.url
    axe_results_path = 'axe_results.json'
    ibm_results_path = 'ibm_results.json'
    consolidated_results_path = 'consolidated_results.json'
    ibm_mapping_path = 'equal-access/rule-server/src/static/archives/2025.05.29/doc/rules.csv'

    # Run scans
    print(f"Scanning {url} with Axe...")
    axe_results = run_axe_scan(url)
    with open(axe_results_path, 'w') as f:
        json.dump(axe_results, f, indent=2)
    print("Axe scan complete.")

    print(f"Scanning {url} with IBM Equal Access...")
    ibm_results = run_ibm_scan(url)
    with open(ibm_results_path, 'w') as f:
        json.dump(ibm_results, f, indent=2)
    print("IBM scan complete.")

    # Consolidate results
    print("Consolidating results...")
    consolidated = consolidate_results(axe_results_path, ibm_results_path, ibm_mapping_path)
    with open(consolidated_results_path, 'w') as f:
        json.dump(consolidated, f, indent=2)
    print(f"Consolidated {len(consolidated)} issues into {consolidated_results_path}")

if __name__ == '__main__':
    main()
