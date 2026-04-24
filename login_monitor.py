import time

# Dummy credentials
USERNAME = "techrisu"
PASSWORD = "rec@123"

# Max attempts
MAX_ATTEMPTS = 3

def login_system():
    attempts = 0

    while attempts < MAX_ATTEMPTS:
        user = input("Enter username: ")
        pwd = input("Enter password: ")

        if user == USERNAME and pwd == PASSWORD:
            print("\nLogin Successful ✅")
            return
        else:
            attempts += 1
            print(f"\nLogin Failed ❌ (Attempt {attempts}/{MAX_ATTEMPTS})")

    print("\nToo many failed attempts! Account temporarily locked 🔒")
    time.sleep(5)
    print("Try again later.")


if __name__ == "__main__":
    print("=== Login Attempt Monitor ===")
    login_system()