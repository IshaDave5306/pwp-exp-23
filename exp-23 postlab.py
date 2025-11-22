import re

# Function to validate PAN
def validate_pan(pan):
    pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$'
    return bool(re.match(pattern, pan))

# Function to validate Email
def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

# Main Program (combined)
pan_number = input("Enter PAN card number: ")
email_id = input("Enter email ID: ")

# Validate PAN
if validate_pan(pan_number):
    print("Valid PAN card number.")
else:
    print("Invalid PAN card number.")

# Validate Email
if validate_email(email_id):
    print("Valid email ID.")
else:
    print("Invalid email ID.")
