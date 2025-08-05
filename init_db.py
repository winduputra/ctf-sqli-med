import sqlite3

conn = sqlite3.connect('database.db')
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS users")
cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
cur.execute("INSERT INTO users (username, password) VALUES ('alice', 'password1')")
cur.execute("INSERT INTO users (username, password) VALUES ('bob', 'password2')")

cur.execute("DROP TABLE IF EXISTS w0w_y0u_f0und_m3")
cur.execute("CREATE TABLE w0w_y0u_f0und_m3 (id INTEGER PRIMARY KEY, flag TEXT)")
cur.execute("INSERT INTO w0w_y0u_f0und_m3 (flag) VALUES ('flag{you_found_the_hidden_flag}')")

conn.commit()
conn.close()
