from database import execute_query
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


passwords = {
    'admin': 'admin123',
    'petugas': 'petugas123',
    'owner': 'owner123'
}

print("Updating passwords...")
for username, password in passwords.items():
    hashed = hash_password(password)
    query = "UPDATE tb_user SET password = %s WHERE username = %s"
    result = execute_query(query, (hashed, username))
    print(f"Updated {username}: {result} row(s) affected")

print("\nVerifying users:")
query = "SELECT id_user, nama_lengkap, username, role, status_aktif FROM tb_user"
users = execute_query(query, fetch=True)
for user in users:
    print(f"  - {user['username']} ({user['role']}): {user['nama_lengkap']}")

print("\nPassword update complete!")
print("\nLogin credentials:")
print("  Admin: admin / admin123")
print("  Petugas: petugas / petugas123")
print("  Owner: owner / owner123")
