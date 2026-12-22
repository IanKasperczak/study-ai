import os

# Keep the suite on local storage even if .env points at a real database.
os.environ["DATABASE_URL"] = ""
