import hashlib

password = "Mypassword123"

hashed = hashlib.sha256(password.encode()).hexdigest

print("Hashed Password ",hashed)