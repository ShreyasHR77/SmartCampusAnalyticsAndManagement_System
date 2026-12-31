import getpass
import os
import sys

# Run from the repository root: python scripts/create_admin.py
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from auth import hash_password
from db import query

def main():
    print("Create the first Smart Campus administrator")
    name=input("Full name: ").strip()
    email=input("Email: ").strip().lower()
    password=getpass.getpass("Password (minimum 8 characters): ")
    confirm=getpass.getpass("Confirm password: ")
    if not name or not email or len(password)<8 or password!=confirm:
        raise SystemExit("Invalid details or passwords do not match.")
    query("INSERT INTO users(full_name,email,password_hash,role) VALUES(%s,%s,%s,'admin')",(name,email,hash_password(password)),"none")
    print("Administrator created. You can now sign in.")

if __name__=="__main__":
    main()
