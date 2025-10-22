import subprocess
import json
import argparse

def run_pa11y_scan(url):
    """
    Runs a pa11y accessibility scan on the given URL.

    Args:
        url (str): The URL to scan.
    """
    command = ['./node_modules/.bin/pa11y', '--reporter', 'json', url]
    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode == 0 or result.returncode == 2:
        # pa11y returns 2 if there are accessibility issues, which we still want to process
        with open('pa11y_results.json', 'w') as f:
            json.dump(json.loads(result.stdout), f, indent=2)
    else:
        print(f"Error running pa11y: {result.stderr}")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('url')
    args = parser.parse_args()
    run_pa11y_scan(args.url)
