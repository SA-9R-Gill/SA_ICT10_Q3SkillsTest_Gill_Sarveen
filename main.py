"""
Account Creation Validation Script
Grade 10 ICT Project - Q3 Skills Test
"""

def validate_username(username):
    """
    Validates if the username meets the requirements.
    
    Requirements:
    - Must contain at least 7 characters
    
    Args:
        username (str): The username to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    if len(username) >= 7:
        return True
    else:
        return False


def validate_password(password):
    """
    Validates if the password meets all requirements.
    
    Requirements:
    - Must contain at least one letter
    - Must contain at least one number
    - Must be at least 10 characters long
    - Must contain . (period) or _ (underscore)
    
    Args:
        password (str): The password to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    # Check if password is at least 10 characters long
    if len(password) < 10:
        return False
    
    # Check if password contains at least one letter
    has_letter = False
    for char in password:
        if char.isalpha():
            has_letter = True
            break
    
    if not has_letter:
        return False
    
    # Check if password contains at least one number
    has_number = False
    for char in password:
        if char.isdigit():
            has_number = True
            break
    
    if not has_number:
        return False
    
    # Check if password contains . or _
    has_special = False
    for char in password:
        if char == '.' or char == '_':
            has_special = True
            break
    
    if not has_special:
        return False
    
    return True


def verify_account_creation(username, password):
    """
    Verifies all required conditions for account creation.
    
    This function checks both username and password requirements.
    
    Args:
        username (str): The username to validate
        password (str): The password to validate
        
    Returns:
        tuple: (bool, str) - (validation result, message)
    """
    # Check username
    if not validate_username(username):
        return False, "Error: Username must be at least 7 characters long."
    
    # Check password length
    if len(password) < 10:
        return False, "Error: Password must be at least 10 characters long."
    
    # Check password has letter
    has_letter = False
    for char in password:
        if char.isalpha():
            has_letter = True
            break
    
    if not has_letter:
        return False, "Error: Password must contain at least one letter."
    
    # Check password has number
    has_number = False
    for char in password:
        if char.isdigit():
            has_number = True
            break
    
    if not has_number:
        return False, "Error: Password must contain at least one number."
    
    # Check password has . or _
    has_special = False
    for char in password:
        if char == '.' or char == '_':
            has_special = True
            break
    
    if not has_special:
        return False, "Error: Password must contain . (period) or _ (underscore)."
    
    return True, "Success! Account created successfully."


# Main program for testing
if __name__ == "__main__":
    print("=" * 50)
    print("ACCOUNT CREATION SYSTEM")
    print("=" * 50)
    print()
    
    # Get user input
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    print()
    print("-" * 50)
    print("VALIDATION RESULTS")
    print("-" * 50)
    
    # Verify account creation
    is_valid, message = verify_account_creation(username, password)
    
    print(message)
    
    if is_valid:
        print()
        print("Account Details:")
        print(f"  Username: {username}")
        print(f"  Password: {'*' * len(password)}")
    
    print()
    print("=" * 50)

