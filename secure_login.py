import hashlib
stored_hash = hashlib.sha256("admin123".encode()).hexdigest()

user_input = input("Enter password: ")
input_hash = hashlib.sha256(user_input.encode()).hexdigest()

if input_hash == stored_hash:
    print("Login Successful")
else:
    print("Access Denied")