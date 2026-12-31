import streamlit as st
import mysql.connector
from mysql.connector import pooling

@st.cache_resource
def get_pool():
    cfg = st.secrets["mysql"]
    return pooling.MySQLConnectionPool(
        pool_name="smart_campus_pool", pool_size=5,
        host=cfg["host"], port=int(cfg.get("port",3306)),
        user=cfg["user"], password=cfg["password"],
        database=cfg.get("database","smart_campus_db"),
        autocommit=False
    )

def query(sql, params=(), fetch="all"):
    conn = get_pool().get_connection()
    try:
        cur=conn.cursor(dictionary=True)
        cur.execute(sql,params)
        result=cur.fetchall() if fetch=="all" else (cur.fetchone() if fetch=="one" else cur.lastrowid)
        conn.commit()
        return result
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
        conn.close()

def execute(sql, params=()):
    return query(sql,params,fetch="none")
