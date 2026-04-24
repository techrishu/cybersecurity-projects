import re

def check_phishing(url):
    score = 0
    reasons = []

    # 1. Check for IP address in URL
    if re.match(r"http[s]?://\d+\.\d+\.\d+\.\d+", url):
        score += 1
        reasons.append("URL contains IP address instead of domain")

    # 2. Check for '@' symbol
    if "@" in url:
        score += 1
        reasons.append("URL contains '@' symbol (redirect attack)")

    # 3. Check URL length
    if len(url) > 75:
        score += 1
        reasons.append("URL is too long (suspicious)")

    # 4. Check for multiple '//' after protocol
    if url.count("//") > 1:
        score += 1
        reasons.append("Multiple '//' found (possible redirection)")

    # 5. Check for '-' in domain
    if "-" in url:
        score += 1
        reasons.append("Hyphen '-' in domain (common in phishing)")

    # 6. Check for HTTPS
    if not url.startswith("https://"):
        score += 1
        reasons.append("Not using HTTPS (insecure connection)")

    # Result
    if score >= 4:
        return "Phishing Website ❌", reasons
    elif score >= 2:
        return "Suspicious Website ⚠️", reasons
    else:
        return "Safe Website ✅", reasons


# Main program
if __name__ == "__main__":
    print("=== Phishing URL Detector ===")
    user_url = input("Enter URL: ")

    result, reasons = check_phishing(user_url)

    print("\nResult:", result)
    if reasons:
        print("\nReasons:")
        for r in reasons:
            print("-", r)