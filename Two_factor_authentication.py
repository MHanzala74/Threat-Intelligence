import pyotp

secret = pyotp.random_base32()
totp = pyotp.TOTP(secret)

print("OTP:", totp.now())