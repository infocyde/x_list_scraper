"""
Run the full OSINT tweet pipeline:
  1. Scrape tweets from X list
  2. Convert to markdown
  3. Check for significant developments
"""
import subprocess
import sys


def run_step(script, description):
    print(f"\n{'='*50}")
    print(f"STEP: {description}")
    print(f"{'='*50}")
    result = subprocess.run([sys.executable, script])
    if result.returncode != 0:
        print(f"\nFAILED: {description} (exit code {result.returncode})")
        sys.exit(result.returncode)
    print(f"OK: {description}")


def main():
    run_step("x_list_scraper.py", "Scrape tweets from X list")
    run_step("x_to_markdown.py", "Convert tweets to markdown")
    run_step("check_significant.py", "Check for significant developments")
    print(f"\n{'='*50}")
    print("Pipeline complete.")


if __name__ == "__main__":
    main()
