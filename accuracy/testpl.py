import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import sqlite3
import os

# Get the path to the DB folder relative to the accuracy directory
db_path = os.path.join(os.path.dirname(__file__), '..', 'DB', 'db1.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

x1 = 1
count1 = cursor.execute(f"SELECT COUNT(*) FROM college").fetchone()[0]

actual_ranks = []  # List to store actual ranks
predicted_ranks = []  # List to store predicted ranks

for a in range(count1):
    cursor.execute(f"SELECT sno, y1, co1, y2, co2, y3, co3, y4, co4, y5, co5 FROM college WHERE sno = {x1}")
    data = cursor.fetchone()
    sno0, y01, co01, y02, co02, y03, co03, y04, co04, y05, co05 = data
    past_ranks = np.array([[y01, co01], [y02, co02], [y03, co03], [y04, co04], [y05, co05]])
    target_year = 2023
    X = past_ranks[:, 0].reshape(-1, 1)
    y = past_ranks[:, 1]
    degree = 2
    poly_features = PolynomialFeatures(degree=degree)
    X_poly = poly_features.fit_transform(X)
    model = LinearRegression()
    model.fit(X_poly, y)
    target_year_poly = poly_features.transform([[target_year]])
    predicted_rank = model.predict(target_year_poly)
    predicted_ranks.append(int(predicted_rank))
    actual_ranks.append(co05)  # Assuming co01 contains the actual rank
    x1 += 1

mae = mean_absolute_error(actual_ranks, predicted_ranks)
accuracy = 1 - (mae / max(actual_ranks))  # Calculating accuracy as a ratio
accuracy_percent = accuracy * 100

print("Accuracy: {:.2f}%".format(accuracy_percent))
