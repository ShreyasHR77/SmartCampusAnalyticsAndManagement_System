import hashlib, hmac, os
import streamlit as st
from db import query

def hash_password(password):
    salt=os.urandom(16)
    digest=hashlib.pbkdf2_hmac("sha256",password.encode(),salt,310000)
    return salt.hex()+":"+digest.hex()

def verify_password(password, stored):
    try:
        salt_hex,digest_hex=stored.split(":",1)
        actual=hashlib.pbkdf2_hmac("sha256",password.encode(),bytes.fromhex(salt_hex),310000)
        return hmac.compare_digest(actual.hex(),digest_hex)
    except (ValueError,TypeError):
        return False

def login(email,password):
    user=query("SELECT id,full_name,email,password_hash,role,is_active FROM users WHERE email=%s",(email.strip().lower(),),fetch="one")
    if user and user["is_active"] and verify_password(password,user["password_hash"]):
        st.session_state.user={k:user[k] for k in ("id","full_name","email","role")}
        return True
    return False

def logout():
    st.session_state.pop("user",None)
    st.rerun()
