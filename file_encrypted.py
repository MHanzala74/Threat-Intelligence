from cryptography.fernet import Fernet

key = Fernet.generate_key()
f = Fernet(key)

with open("data.txt", "rb") as file:
    encrypted_data = f.encrypt(file.read())

with open("data_encrypted.txt", "wb") as file:
    file.write(encrypted_data)