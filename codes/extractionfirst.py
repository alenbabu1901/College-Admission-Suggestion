import csv
import sqlite3
import os

# Get the path to the data folder and DB folder relative to the codes directory
data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'main1.csv')
with open(data_path, 'r') as file:
   
    reader = csv.reader(file)

    # Get the path to the DB folder relative to the codes directory
    db_path = os.path.join(os.path.dirname(__file__), '..', 'DB', 'db1.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    sno1=1
    x1=0
    for row in reader:
        print(x1)
        col1 = row[0]
        col2 = row[1]
        col3 = row[2]
        col4 = row[3]
        col5 = row[4]
        col6 = row[5]
        col7 = row[6]
        #col8 = row[7]
        sql = "INSERT OR REPLACE INTO college (sno, ccode, cname ,loc,coname, nirf,hos,apg,co1,co2,co3,co4,co5,y1,y2,y3,y4,y5) VALUES ( ?,?,?,?,?,?, ?, ?,?, ?, ?, ?, ?,?,?,?,?,?)"
        cursor.execute(sql, (sno1,col1,col2,col3,col4,col5,col6,col7,0,0,0,0,0,2017,2018,2019,2021,2022))
        sno1 = sno1+1
        conn.commit()
        x1=x1+1
    
    
    conn.close()
print("Main extraction done.")