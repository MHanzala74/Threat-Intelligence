from cryptography.fernet import Fernet

# Key generate
key = Fernet.generate_key()
cipher = Fernet(key)

data = b"My Secret Data"
encrypted = cipher.encrypt(data)

print("Encrypted:", encrypted)

# Decrypt
decrypted = cipher.decrypt(encrypted)
print("Decrypted:", decrypted)