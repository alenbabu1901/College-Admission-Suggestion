import numpy as np
from sklearn.ensemble import RandomForestRegressor
import sqlite3
import os

# Get the path to the DB folder relative to the ml final models directory
db_path = os.path.join(os.path.dirname(__file__), '..', 'DB', 'db1.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

a=0
m=1
x1=1
count1=0

table_name = 'college'
cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
result = cursor.fetchone()
count = result[0]
count1=int(count)

for a in range(count1):
 print(x1)
 cursor.execute("SELECT sno,y1, co1, y2, co2, y3, co3, y4, co4, y5, co5 FROM college where sno = "+str(x1)+";")
 data = cursor.fetchone()
 sno0,y01, co01, y02, co02, y03, co03, y04, co04, y05, co05 = data
 past_ranks = np.array([[y01,co01], [y02,co02], [y03,co03], [y04,co04],[y05,co05]])
 target_year = 2023
 X = past_ranks[:, 0].reshape(-1, 1)
 y = past_ranks[:, 1]
 model = RandomForestRegressor()
 model.fit(X, y)
 predicted_rank = model.predict([[target_year]])
 p = predicted_rank[0]  # Extract the first (and only) element from the array
 q = int(p)
 cursor.execute ("UPDATE college SET rf = "+str(q)+" where sno = "+str(x1)+";")
 x1=x1+1
 conn.commit()
conn.close()
print("Random Forest Prediction Done")