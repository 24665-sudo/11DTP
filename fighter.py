import sqlite3

db = sqlite3.connect("11DTP_SQL.db")
cursor = db.cursor()
sql = "SELECT * FROM fighter"
cursor.execute(sql)
results = cursor.fetchall()
print(results)
db.close()