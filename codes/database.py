import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), '..', 'DB', 'db1.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS college (
                    sno INTEGER ,
                    ccode varchar(5),
                    cname varchar(300),
                    loc varchar(30),
                    coname varchar(300),
                    apg varchar(1),
                    hos varchar(3),
                    nirf INTEGER,
                    y1 INTEGER , 
                    co1 INTEGER,
                    y2 INTEGER, 
                    co2 INTEGER,
                    y3 INTEGER , 
                    co3 INTEGER,
                    y4 INTEGER , 
                    co4 INTEGER,
                    y5 INTEGER , 
                    co5 INTEGER,
                    yfin INTEGER,
                    lr INTEGER,
                    mlp INTEGER,
                    pr INTEGER,
                    rf INTEGER,
                    svr INTEGER,
                    link varchar(200)
                )''')
conn.commit()

print("Table Created")
conn.close()
