from app.schemas import UserCreate

# Test 1: Valid data
try:
    user = UserCreate(
        email="test@example.com",
        password="ValidPass123",
        role="customer"
    )
    print("✅ Test 1 passed: Valid data accepted")
except Exception as e:
    print(f"❌ Test 1 failed: {e}")


# Test 2: Invalid email
try:
    user = UserCreate(
        email="notanemail",  # Invalid!
        password="ValidPass123",
        role="customer"
    )
    print("❌ Test 2 failed: Should reject invalid email")
except Exception as e:
    print(f"✅ Test 2 passed: {e}")


# Test 3: Weak password (no uppercase)
try:
    user = UserCreate(
        email="test@example.com",
        password="weakpass123",  # No uppercase!
        role="customer"
    )
    print("❌ Test 3 failed: Should reject weak password")
except Exception as e:
    print(f"✅ Test 3 passed: {e}")


# Test 4: Invalid role
try:
    user = UserCreate(
        email="test@example.com",
        password="ValidPass123",
        role="hacker"  # Invalid role!
    )
    print("❌ Test 4 failed: Should reject invalid role")
except Exception as e:
    print(f"✅ Test 4 passed: {e}")