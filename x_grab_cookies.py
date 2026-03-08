"""
Grab X/Twitter cookies from your browser manually.
1. Log in to x.com in your browser
2. Open DevTools (F12) > Application > Cookies > https://x.com
3. Copy the values for auth_token and ct0
4. Paste them when prompted

Saves cookies in twikit-compatible format to x_cookies.json.
No external dependencies required.
"""
import json
import sys

COOKIES_FILE = "x_cookies.json"


def main():
    print("=== X Cookie Grabber ===")
    print()
    print("In your browser:")
    print("  1. Go to x.com and make sure you're logged in")
    print("  2. Press F12 to open DevTools")
    print("  3. Go to Application tab > Cookies > https://x.com")
    print("  4. Find and copy the values below")
    print()

    auth_token = input("auth_token: ").strip()
    ct0 = input("ct0: ").strip()

    if not auth_token or not ct0:
        print("Both auth_token and ct0 are required.")
        sys.exit(1)

    cookie_dict = {
        "auth_token": auth_token,
        "ct0": ct0,
    }

    with open(COOKIES_FILE, "w", encoding="utf-8") as f:
        json.dump(cookie_dict, f)

    print(f"\nSaved cookies to {COOKIES_FILE}")


if __name__ == "__main__":
    main()
