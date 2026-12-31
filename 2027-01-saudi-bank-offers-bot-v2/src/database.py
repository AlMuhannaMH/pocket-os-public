import hashlib
import os
import sqlite3
from config import DB_PATH


def init_db():
    db_dir = os.path.dirname(DB_PATH)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS seen_offers (
            offer_hash TEXT PRIMARY KEY,
            bank_id TEXT,
            formatted_text TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


def generate_hash(bank_id: str, raw_identifier: str) -> str:
    payload = f"{bank_id}:{raw_identifier.strip().lower()}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def is_offer_seen(offer_hash: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM seen_offers WHERE offer_hash = ?", (offer_hash,))
    exists = cursor.fetchone() is not None
    conn.close()
    return exists


def mark_offer_seen(offer_hash: str, bank_id: str, formatted_text: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR IGNORE INTO seen_offers (offer_hash, bank_id, formatted_text) VALUES (?, ?, ?)",
        (offer_hash, bank_id, formatted_text),
    )
    conn.commit()
    conn.close()
