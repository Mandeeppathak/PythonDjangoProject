import os
import secrets

# Generate a secure random secret key
secret_key = secrets.token_hex(16)

print(f"SECRET_KEY=1ecbbf05b24abbc8033862d33c16312f")
print("\nCopy the above line to your .env file")
