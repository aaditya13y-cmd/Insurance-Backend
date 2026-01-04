

from app.auth import hash_password,verify_password,create_access_token,verify_token

print("Testing Password Hashing...")

password="MySecure123"
hashed=hash_password(password)
print(f"orignal password:{password}")
print(f"hashed password:{hashed}")
print(f"Length:{len(hashed)} characters")
print()

print("Testing password Verification")
is_correct=verify_password("MySecure123",hashed)
print(f"Correct password:{is_correct}")


is_wrong=verify_password("WrongPassword",hashed)
print(f"Wrong password:{is_wrong}")
print()


print("testing salt randomness")
hash1=hash_password("SamePassword123")
hash2=hash_password("SamePassword123")
print(f"Hash 1: {hash1}")
print(f"Hash 2: {hash2}")
print(f"Are they same? {hash1 == hash2}")  
print("Different hashes for same password (good for security)")
print()


print("testing JWT token")
token_data={"user_id":123,"role":"admin"}
token=create_access_token(token_data)
print(f"token created:{token[:50]}")
print(f"token length:{len(token)} characters")
print()

print("testing token verification...")
decoded=verify_token(token)
print(f"User ID from token:{decoded.user_id}")
print(f"Role from token:{decoded.role}")
print()

print("testing invalid token")
try:
    verify_token("invalid.token.here")
    print("should have failed")

except Exception as e:
    print(f"Correctly rejected invalid token:{e.detail}")







