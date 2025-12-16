from email_utils import log_validation, extract_domain

class EmailValidator:
    def __init__(self):
        # Load approved domains - strip whitespace properly
        with open("domains.txt", "r") as f:
            self.approved_domains = [d.strip().lower() for d in f.readlines() if d.strip()]

        # Load already registered emails (if file exists)
        try:
            with open("valid_emails.txt", "r") as f:
                self.registered_emails = [e.strip().lower() for e in f.readlines() if e.strip()]
        except FileNotFoundError:
            self.registered_emails = []

    @log_validation
    def validate_format(self, email):
        email = email.lower().strip()
        # 1. Exactly one '@'
        if email.count("@") != 1:
            return False, "Invalid email format!"

        # 2. At least one '.' after '@'
        parts = email.split("@")
        if "." not in parts[1]:
            return False, "Invalid email format!"

        # 3. No spaces
        if " " in email:
            return False, "Invalid email format!"

        return True, ""

    @log_validation
    def check_domain(self, email):
        domain = extract_domain(email).lower().strip()
        if domain not in self.approved_domains:
            return False, f"Domain not approved! Got: '{domain}', Approved: {self.approved_domains}"
        return True, ""

    @log_validation
    def check_duplicate(self, email):
        if email in self.registered_emails:
            return False, "Email already registered!"
        return True, ""

    def register_email(self, email):
        # Step 1: format validation
        ok, msg = self.validate_format(email)
        if not ok:
            return msg

        # Step 2: domain check
        ok, msg = self.check_domain(email)
        if not ok:
            return msg

        # Step 3: duplicate check
        ok, msg = self.check_duplicate(email)
        if not ok:
            return msg

        # Step 4: save to file and in-memory list
        with open("valid_emails.txt", "a") as f:
            f.write(email + "\n")

        self.registered_emails.append(email)

        return "Email successfully registered!"