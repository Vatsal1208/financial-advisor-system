# creates two tables users and transactionsdata

from sqlalchemy import text
from database import engine

users_table = """
CREATE TABLE IF NOT EXISTS users (
id INT AUTO_INCREMENT PRIMARY KEY,
username VARCHAR(50) NOT NULL UNIQUE,
password VARCHAR(255) NOT NULL,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""

entries_table = """
CREATE TABLE IF NOT EXISTS TransactionsData (
id INT AUTO_INCREMENT PRIMARY KEY,
user_id INT NOT NULL,
date VARCHAR(10) NOT NULL,
amount DOUBLE NOT NULL,
kind VARCHAR(16) NOT NULL,
note VARCHAR(255) DEFAULT '',
FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
"""

with engine.begin() as conn:
    conn.execute(text(users_table))
    conn.execute(text(entries_table))
    print("✅ Tables 'users' and 'entries' created successfully with foreign key!")
