import subprocess
import json
import argparse

def run_pa11y_scan(url: str, file_path: str):
    """
    Runs a pa11y accessibility scan on the given URL.

    Args:
        url (str): The URL to scan.
        file_path (str): The path to save the results to.
    """
    # Run the pa11y command
    command = ['npx', 'pa11y', '--reporter', 'json', url]
    result = subprocess.run(command, capture_output=True, text=True)

    # pa11y might return a non-zero exit code if there are errors,
    # but we still want to get the results.
    # It prints non-json text to stderr, so we only read stdout.
    try:
        results = json.loads(result.stdout)
        with open(file_path, 'w') as f:
            json.dump(results, f, indent=2)
    except json.JSONDecodeError:
        print("Error decoding JSON from pa11y:")
        print(result.stdout)
        print(result.stderr)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('url')
    args = parser.parse_args()

    run_pa11y_scan(args.url, 'pa11y_results.json')
