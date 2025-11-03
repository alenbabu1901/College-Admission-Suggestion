import sqlite3
import os

# Get the path to the DB folder relative to the codes directory
db_path = os.path.join(os.path.dirname(__file__), '..', 'DB', 'db1.db')
conn = sqlite3.connect(db_path)

cursor = conn.cursor()
cursor.execute('select * from college')

for x in cursor:
     print(x)
 
conn.close()
