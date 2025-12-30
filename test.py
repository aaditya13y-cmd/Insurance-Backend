from app.database import engine, Base
from app.models import User, Policy, Claim  # Import all models

# Drop all tables (fresh start)
Base.metadata.drop_all(bind=engine)

# Create all tables
Base.metadata.create_all(bind=engine)

print("✅ All tables created:")
print("   - users")
print("   - policies") 
print("   - claims")