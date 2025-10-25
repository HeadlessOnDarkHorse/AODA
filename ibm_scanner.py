import subprocess
import argparse
import os

def run_ibm_scan(url: str, file_path: str):
    """
    Runs an IBM Equal Access accessibility scan on the given URL
    by calling a node script.

    Args:
        url (str): The URL to scan.
        file_path (str): The path to save the results to.
    """
    # Get the absolute path to the runner script
    runner_path = os.path.join(os.path.dirname(__file__), 'ibm_runner.js')

    # Run the IBM runner command
    command = ['node', runner_path, url, file_path]
    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"Error running IBM scan for {url}:")
        print(result.stdout)
        print(result.stderr)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('url')
    args = parser.parse_args()

    run_ibm_scan(args.url, 'ibm_results.json')
