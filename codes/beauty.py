import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), '..', 'DB', 'db1.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

def calcave(numbers):
    non_zero_numbers = [num for num in numbers if num != 0]
    
    if not non_zero_numbers:
        return None 
    
    total = sum(non_zero_numbers)
    average = total / len(non_zero_numbers)
    ave=int(average)
    return int(ave)

a=0
m=1
x1=1
count1=0
d=0
co11 = 0
co22 = 0
co33 = 0
co44 = 0
co55 = 0


table_name = 'college'
cursor.execute("SELECT sno FROM college ORDER BY sno")
sno_list = cursor.fetchall()

for sno_tuple in sno_list:
 x1 = sno_tuple[0]
 print(x1)
 avg1 =0
 avg =0
 cursor.execute("SELECT sno, co1, co2, co3, co4, co5 FROM college where sno = "+str(x1)+";")
 data = cursor.fetchone()
 
 if data is None:
     print(f"No data found for sno = {x1}")
     continue
     
 sno0, co01, co02, co03, co04, co05 = data
 co01 = co01 if co01 is not None else 0
 co02 = co02 if co02 is not None else 0
 co03 = co03 if co03 is not None else 0
 co04 = co04 if co04 is not None else 0
 co05 = co05 if co05 is not None else 0
 
 list = [co01, co02, co03, co04, co05]
 k= co01+ co02+ co03+ co04+ co05
 if k > 0:
  avg1 = calcave(list)
  av=str(avg1)
  print(av)
  if co01 == 0:
   cursor.execute("UPDATE college SET co1 = "+av+" where sno = "+str(x1)+";")
   conn.commit()
  if co02 == 0:
   cursor.execute("UPDATE college SET co2 = "+av+" where sno = "+str(x1)+";")
   conn.commit()
  if co03 == 0:
   cursor.execute("UPDATE college SET co3 = "+av+" where sno = "+str(x1)+";")
   conn.commit()
  if co04 == 0:
   cursor.execute("UPDATE college SET co4 = "+av+" where sno = "+str(x1)+";")
   conn.commit()
  if co05 == 0:
   cursor.execute("UPDATE college SET co5 = "+av+" where sno = "+str(x1)+";")
   conn.commit() 
 d=0
conn.commit()
print("Beautified")