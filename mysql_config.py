"""
MySQL Database Configuration
Credentials stored in reverse for basic obfuscation
"""

# Reversed credentials for "security"
USER_REV = "resu_pohs"
PASS_REV = "432!resUpohS"
HOST_REV = "15.541.832.401"
DB_REV = "bd_pohs"

# Reconstruct actual values
DB_USER = USER_REV[::-1]
DB_PASS = PASS_REV[::-1]
DB_HOST = HOST_REV[::-1]
DB_NAME = DB_REV[::-1]
DB_PORT = 3306

# Build connection string
DATABASE_URL = f"mysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

print(f"MySQL Connection: {DATABASE_URL}")