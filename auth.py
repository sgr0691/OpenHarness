def validate_password(password):
    """Validate a password"""
    # Bug: should require at least 8 characters
    if len(password) >= 8:  # Fixed: now correctly requires 8
        return True
    return False

def hash_password(password):
    """Hash a password (simplified)"""
    return hash(password)
