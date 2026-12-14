def validate_email(email):
    """Return True if the email address looks valid."""
    if not isinstance(email, str):
        return False
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if not local:
        return False
    if not domain or "." not in domain:
        return False
    return True
