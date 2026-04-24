import requests

def check_website(url):
    print(f"\nChecking website: {url}\n")

    try:
        response = requests.get(url, timeout=5)

        # Status Code Check
        print("Status Code:", response.status_code)

        # HTTPS Check
        if url.startswith("https://"):
            print("Secure Connection (HTTPS) ✅")
        else:
            print("Not Secure (HTTP) ❌")

        # Headers Check
        print("\nSecurity Headers:")

        headers = response.headers

        if "Content-Security-Policy" in headers:
            print("CSP Header Present ✅")
        else:
            print("CSP Header Missing ❌")

        if "X-Frame-Options" in headers:
            print("X-Frame-Options Present ✅")
        else:
            print("X-Frame-Options Missing ❌")

        if "Strict-Transport-Security" in headers:
            print("HSTS Enabled ✅")
        else:
            print("HSTS Missing ❌")

    except requests.exceptions.RequestException:
        print("Error: Unable to reach the website ❌")


if __name__ == "__main__":
    print("=== Website Security Checker ===")
    url = input("Enter website URL (with http/https): ")
    check_website(url)