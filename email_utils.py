import re

def extract_domain(email):
    """Extract the domain from an email address."""
    return email.split("@")[1]

def log_validation(func):
    """Decorator to log validation attempts."""
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        email = args[1] if len(args) > 1 else "unknown"
        status = "PASS" if result[0] else "FAIL"
        print(f"[{func.__name__}] {email} -> {status}")
        return result
    return wrapper