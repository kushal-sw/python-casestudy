from datetime import datetime
from typing import Tuple

ADMIN_PASSWORD = "1234567890"

class EmailValidator:
    def __init__(self):
        # Load approved domains from file
        with open("domains.txt", "r") as f:
            self.approved_domains = {d.strip().lower() for d in f.readlines() if d.strip()}
        self.registered_emails = set()
        self.users = []  # stores (email, timestamp)

    def is_valid_domain(self, email: str) -> bool:
        domain = email.split('@')[-1].lower().strip()
        return domain in self.approved_domains

    def check_duplicate(self, email: str) -> Tuple[bool, str]:
        if email.lower() in self.registered_emails:
            return False, "User registration failed because email already registered!"
        return True, ""

    def register_email(self, email: str) -> str:
        email = email.strip().lower()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if not self.is_valid_domain(email):
            self.write_log(f"[{timestamp}] FAILED - invalid domain {email}")
            return "User registration failed due to invalid domain."

        is_unique, message = self.check_duplicate(email)
        if not is_unique:
            self.write_log(f"[{timestamp}] FAILED - duplicate email {email}")
            return message

        self.registered_emails.add(email)
        self.users.append((email, timestamp))

        self.write_log(f"[{timestamp}] SUCCESS - {email} registered")
        return "User registration successful."

    def write_log(self, log_message: str):
        with open("registration_log.txt", "a") as f:
            f.write(log_message + "\n")

def main():
    validator = EmailValidator()

    while True:
        print("\n============================")
        print(" USER REGISTRATION SYSTEM")
        print("============================")
        print("1. Register User")
        print("2. Admin View")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            email = input("Enter your email for registration: ")
            result = validator.register_email(email)
            print(result)

        elif choice == "2":
            password = input("Enter admin password: ")

            if password != ADMIN_PASSWORD:
                print("Access denied! Incorrect admin password.")
                continue

            print("\n------ ADMIN DASHBOARD ------")

            print(f"Total registered users: {len(validator.registered_emails)}")

            domain_count = {}
            for email in validator.registered_emails:
                domain = email.split('@')[1]
                domain_count[domain] = domain_count.get(domain, 0) + 1

            print("\nRegistrations by domain:")
            for domain, count in domain_count.items():
                print(f"{domain}: {count}")

            print("\nRecent activity logs:")
            try:
                with open("registration_log.txt", "r") as f:
                    logs = f.readlines()[-5:]
                    for log in logs:
                        print(log.strip())
            except FileNotFoundError:
                print("No logs available.")

        elif choice == "3":
            print("Thank you for using the system. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()