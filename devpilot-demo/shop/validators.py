def validate_email(email):
    """Return True if the email address looks valid."""
    if email.count("@") != 1:
        return False
    local_part, domain = email.split("@")
    if not local_part:
        return False
    if not domain or "." not in domain:
        return False
    return True
