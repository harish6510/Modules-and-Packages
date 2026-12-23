import secrets

otp = secrets.randbelow(900000) + 100000

print("Generated OTP:", otp)
