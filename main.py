import argparse
import tempfile
import os
import json

from axe_scanner import run_axe_scan
from ibm_scanner import run_ibm_scan
from pa11y_scanner import run_pa11y_scan
from consolidator import consolidate_results

def main():
    parser = argparse.ArgumentParser(description="Run accessibility scans.")
    parser.add_argument("url", help="The URL to scan.")
    args = parser.parse_args()

    with tempfile.TemporaryDirectory() as temp_dir:
        axe_results_path = os.path.join(temp_dir, "axe_results.json")
        ibm_results_path = os.path.join(temp_dir, "ibm_results.json")
        pa11y_results_path = os.path.join(temp_dir, "pa11y_results.json")

        run_axe_scan(args.url, axe_results_path)
        run_ibm_scan(args.url, ibm_results_path)
        run_pa11y_scan(args.url, pa11y_results_path)

        consolidated = consolidate_results(
            axe_results_path,
            ibm_results_path,
            pa11y_results_path,
        )

        with open('consolidated_results.json', 'w') as f:
            json.dump(consolidated, f, indent=2)

        print(f"Consolidated {len(consolidated)} issues into consolidated_results.json")


if __name__ == "__main__":
    main()
