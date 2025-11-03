from flask import Flask, render_template, request, session
from sklearn.metrics import mean_absolute_error
import sqlite3
import os

# Configure Flask to use templates from parent directory
template_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'templates'))
app = Flask(__name__, template_folder=template_dir, static_folder='static')
app.secret_key = "babu"

default_algorithm = "lr"

algorithms = {
    "lr": "Linear Regression",
    "pr": "Polynomial Regression",
    "rf": "Random Forest",
    "svr": "Support Vector Regression"
}

@app.route('/')
def home():
    return render_template('input.html', algorithms=algorithms)

@app.route('/process', methods=['POST'])
def process():
    rank = request.form.get('keam-rank', '')
    course = request.form.get('course', '')
    location = request.form.get('location', '')

    session['rank'] = rank
    session['course'] = course
    session['location'] = location

    db_path = os.path.join('..', 'DB', 'db1.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cutoff_column = default_algorithm

    if location == 'All Kerala':
        query = f"SELECT cname, loc, coname, apg, hos FROM college WHERE {cutoff_column} >= ? AND coname = ?"
        cursor.execute(query, (rank, course))
    else:
        query = f"SELECT cname, loc, coname, apg, hos FROM college WHERE {cutoff_column} >= ? AND coname = ? AND loc = ?"
        cursor.execute(query, (rank, course, location))
    results = cursor.fetchall()

    colleges = []
    for row in results:
        college = {
            'name': row[0],
            'location': row[1],
            'course': row[2],
            'category': row[3],
            'hostel': row[4]
        }
        colleges.append(college)

    metrics = {}
    if colleges:
        for algorithm in algorithms:
            if location == 'All Kerala':
                query = f"SELECT {algorithm}, Co5 FROM college WHERE {algorithm} >= ? AND coname = ?"
                cursor.execute(query, (rank, course))
            else:
                query = f"SELECT {algorithm}, Co5 FROM college WHERE {algorithm} >= ? AND coname = ? AND loc = ?"
                cursor.execute(query, (rank, course, location))
            results = cursor.fetchall()

            predictions = []
            actuals = []
            for row in results:
                predicted_cutoff = row[0]
                actual_cutoff = row[1]
                predictions.append(predicted_cutoff)
                actuals.append(actual_cutoff)

            if predictions and actuals:
                mae = mean_absolute_error(actuals, predictions)
                max_actual = max(actuals)
                if max_actual > 0:
                    accuracy = 1 - (mae / max_actual)
                    accuracy = accuracy * 100
                else:
                    accuracy = 0
                false_positive = sum(predicted > actual for predicted, actual in zip(predictions, actuals))
                false_negative = sum(predicted < actual for predicted, actual in zip(predictions, actuals))

                metrics[algorithm] = {
                    'accuracy': accuracy,
                    'false_positive': false_positive,
                    'false_negative': false_negative
                }

    best_algorithm = default_algorithm
    if metrics:
        best_accuracy = -1
        for algorithm, metric in metrics.items():
            if metric['accuracy'] > best_accuracy:
                best_accuracy = metric['accuracy']
                best_algorithm = algorithm
        
        cutoff_column = best_algorithm
        if location == 'All Kerala':
            query = f"SELECT cname, loc, coname, apg, hos FROM college WHERE {cutoff_column} >= ? AND coname = ?"
            cursor.execute(query, (rank, course))
        else:
            query = f"SELECT cname, loc, coname, apg, hos FROM college WHERE {cutoff_column} >= ? AND coname = ? AND loc = ?"
            cursor.execute(query, (rank, course, location))
        results = cursor.fetchall()

        colleges = []
        for row in results:
            college = {
                'name': row[0],
                'location': row[1],
                'course': row[2],
                'category': row[3],
                'hostel': row[4]
            }
            colleges.append(college)

    conn.close()

    return render_template('output.html', colleges=colleges, algorithms=algorithms, metrics=metrics, selected_algorithm=best_algorithm, best_algorithm=best_algorithm)

@app.route('/train', methods=['POST'])
def train():
    global default_algorithm

    algorithm = request.form.get('algorithm', '')

    if algorithm:
        default_algorithm = algorithm

    rank = session.get('rank', '')
    course = session.get('course', '')
    location = session.get('location', '')

    db_path = os.path.join('..', 'DB', 'db1.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cutoff_column = default_algorithm

    if location == 'All Kerala':
        query = f"SELECT cname, loc, coname, apg, hos FROM college WHERE {cutoff_column} >= ? AND coname = ?"
        cursor.execute(query, (rank, course))
    else:
        query = f"SELECT cname, loc, coname, apg, hos FROM college WHERE {cutoff_column} >= ? AND coname = ? AND loc = ?"
        cursor.execute(query, (rank, course, location))
    results = cursor.fetchall()

    colleges = []
    for row in results:
        college = {
            'name': row[0],
            'location': row[1],
            'course': row[2],
            'category': row[3],
            'hostel': row[4]
        }
        colleges.append(college)

    metrics = {}
    if colleges:
        for algorithm in algorithms:
            if location == 'All Kerala':
                query = f"SELECT {algorithm}, Co5 FROM college WHERE {algorithm} >= ? AND coname = ?"
                cursor.execute(query, (rank, course))
            else:
                query = f"SELECT {algorithm}, Co5 FROM college WHERE {algorithm} >= ? AND coname = ? AND loc = ?"
                cursor.execute(query, (rank, course, location))
            results = cursor.fetchall()

            predictions = []
            actuals = []
            for row in results:
                predicted_cutoff = row[0]
                actual_cutoff = row[1]
                predictions.append(predicted_cutoff)
                actuals.append(actual_cutoff)

            if predictions and actuals:
                mae = mean_absolute_error(actuals, predictions)
                max_actual = max(actuals)
                if max_actual > 0:
                    accuracy = 1 - (mae / max_actual)
                    accuracy = accuracy * 100
                else:
                    accuracy = 0
                false_positive = sum(predicted > actual for predicted, actual in zip(predictions, actuals))
                false_negative = sum(predicted < actual for predicted, actual in zip(predictions, actuals))

                metrics[algorithm] = {
                    'accuracy': accuracy,
                    'false_positive': false_positive,
                    'false_negative': false_negative
                }

    conn.close()

    return render_template('output.html', colleges=colleges, algorithms=algorithms, metrics=metrics, selected_algorithm=default_algorithm)

if __name__ == '__main__':
    app.run(debug=True)
