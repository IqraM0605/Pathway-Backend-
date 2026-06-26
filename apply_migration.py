"""
Apply OTP Timestamp Columns Migration
======================================
This script adds the missing OTP timestamp columns to the PostgreSQL database.
Run this once after deploying the updated User model.

Usage:
    python apply_migration.py
"""

import os
import sys
from sqlalchemy import text, create_engine
from dotenv import load_dotenv

# Load environment variables from .env
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set. Check your .env file.")

# Use pg8000 dialect (already in requirements.txt)
if "postgresql://" in DATABASE_URL:
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+pg8000://")

print(f"🔄 Connecting to database...")
engine = create_engine(DATABASE_URL, future=True)

# SQL migration
MIGRATION_SQL = """
-- Add verification_code_created column
ALTER TABLE users
ADD COLUMN IF NOT EXISTS verification_code_created TIMESTAMP WITH TIME ZONE;

-- Add reset_code_created column
ALTER TABLE users
ADD COLUMN IF NOT EXISTS reset_code_created TIMESTAMP WITH TIME ZONE;
"""

try:
    with engine.connect() as conn:
        # Execute migration
        for statement in MIGRATION_SQL.split(';'):
            statement = statement.strip()
            if statement:
                conn.execute(text(statement))
                print(f"✅ Executed: {statement[:60]}...")
        
        # Commit the transaction
        conn.commit()
    
    print("\n🎉 Migration completed successfully!")
    print("   - Column 'verification_code_created' added to users table")
    print("   - Column 'reset_code_created' added to users table")
    print("\n✅ Your backend is now ready to handle OTP expiry.")
    
except Exception as e:
    print(f"\n❌ Migration failed: {e}")
    print(f"\n📝 Manual fix: Run this SQL directly in your Render database:")
    print(f"\n{MIGRATION_SQL}")
    exit(1)
finally:
    engine.dispose()
