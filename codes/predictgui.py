import tkinter as tk
import subprocess
import os
from PIL import Image, ImageTk

# Get the absolute path to the project root
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ml_models_path = os.path.join(project_root, "ml_final_models")

def run_program0():
    subprocess.run(["python", os.path.join(ml_models_path, "linearregression.py")])

def run_program1():
    subprocess.run(["python", os.path.join(ml_models_path, "mlpregressor.py")])

def run_program2():
    subprocess.run(["python", os.path.join(ml_models_path, "polynomialregression.py")])

def run_program3():
    subprocess.run(["python", os.path.join(ml_models_path, "erandomforest.py")])

def run_program4():
    subprocess.run(["python", os.path.join(ml_models_path, "SupportVectorRegression.py")])

def exit_program():
    window.destroy()

window = tk.Tk()
window.title("Program Connector")



screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

center_x = screen_width // 2
center_y = screen_height // 2

window_width = 400
window_height = 450
window.geometry(f"{window_width}x{window_height}+{center_x - (window_width // 2)}+{center_y - (window_height // 2)}")

label = tk.Label(window, text="ADMIN", font=("Arial", 24, "bold"))
label.pack(pady=20)

button1 = tk.Button(window, text="Linear Regression", command=run_program0)
button1.pack(pady=10)

button1 = tk.Button(window, text="MLP Regression", command=run_program1)
button1.pack(pady=10)

button1 = tk.Button(window, text="Polynomial Regression", command=run_program2)
button1.pack(pady=10)

button2 = tk.Button(window, text="Random Forest", command=run_program3)
button2.pack(pady=10)

button3 = tk.Button(window, text="Support Vector Regression", command=run_program4)
button3.pack(pady=10)

button3 = tk.Button(window, text="EXIT", command=exit_program)
button3.pack(pady=10)

window.mainloop()
