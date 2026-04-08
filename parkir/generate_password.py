import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

print("Password Hashes:")
print(f"admin123: {hash_password('admin123')}")
print(f"petugas123: {hash_password('petugas123')}")
print(f"owner123: {hash_password('owner123')}")
