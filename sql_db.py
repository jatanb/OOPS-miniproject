import sqlite3

con=sqlite3.connect('ChatBook.db')

cur=con.cursor()

cur.execute("""
create table if not exist chatbook(
username text primary key,
password integer not null
)
""")