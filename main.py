from dbmini import mysql, sqlite, mongo


# Test SQLite
# print("\n--- Testing SQLite ---")
# conn_sqlite, cur_sqlite = sqlite(":memory:")  # in-memory db
# cur_sqlite.execute("CREATE TABLE test (id INTEGER PRIMARY KEY, name TEXT)")
# cur_sqlite.execute("INSERT INTO test (name) VALUES (?)", ("Alice",))
# conn_sqlite.commit()
# cur_sqlite.execute("SELECT * FROM test")
# print("SQLite rows:", cur_sqlite.fetchall())


# Test MySQL (⚠️ requires running MySQL server)
conn_mysql, cur_mysql = mysql(user="root", password="root",host = "127.0.0.1", port = 3306)
cur_mysql.execute("SELECT VERSION()")
print(cur_mysql.fetchall())
# cur_mysql.execute("SHOW DATABASES")
# print(cur_mysql.fetchall())
# print("MySQL version:", cur_mysql.fetchone())


# # Test MongoDB (⚠️ requires running MongoDB server)
# client, db = mongo("mongodb://azureproject1_properlyas:3a3518196b67a4ab6e4af15d3a110864528c9b31@hiags.h.filess.io:27018/azureproject1_properlyas", "azureproject1_properlyas")
# print("MongoDB collections:", db.list_collection_names())
