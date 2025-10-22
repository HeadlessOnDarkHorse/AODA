import argparse
import json
import asyncio
from axe_scanner import run_axe_scan
from ibm_scanner import run_ibm_scan
from pa11y_scanner import run_pa11y_scan
from consolidator import consolidate_results

async def main():
    parser = argparse.ArgumentParser(description='Perform accessibility scans.')
    parser.add_argument('url', help='The URL to scan.')
    args = parser.parse_args()

    url = args.url
    axe_results_path = 'axe_results.json'
    ibm_results_path = 'ibm_results.json'
    pa11y_results_path = 'pa11y_results.json'
    consolidated_results_path = 'consolidated_results.json'

    # Run scans
    try:
        print(f"Scanning {url} with Axe...")
        await run_axe_scan(url)
        print("Axe scan complete.")
    except Exception as e:
        print(f"Error running Axe scan: {e}")

    try:
        print(f"Scanning {url} with IBM Equal Access...")
        await run_ibm_scan(url)
        print("IBM scan complete.")
    except Exception as e:
        print(f"Error running IBM scan: {e}")

    try:
        print(f"Scanning {url} with pa11y...")
        run_pa11y_scan(url)
        print("pa11y scan complete.")
    except Exception as e:
        print(f"Error running pa11y scan: {e}")

    # Consolidate results
    try:
        print("Consolidating results...")
        consolidated = consolidate_results(axe_results_path, ibm_results_path, pa11y_results_path)
        with open(consolidated_results_path, 'w') as f:
            json.dump(consolidated, f, indent=2)
        print(f"Consolidated {len(consolidated)} issues into {consolidated_results_path}")
    except FileNotFoundError as e:
        print(f"Error consolidating results: {e}. One or more scanner results files may be missing.")
    except Exception as e:
        print(f"Error consolidating results: {e}")

if __name__ == '__main__':
    asyncio.run(main())
