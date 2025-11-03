import tkinter as tk
from tkinter import ttk
import sqlite3
import os

def load_table():
    # Get the path to the DB folder relative to the codes directory
    db_path = os.path.join(os.path.dirname(__file__), '..', 'DB', 'db1.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()


    cursor.execute("SELECT * FROM college")
    rows = cursor.fetchall()
    columns = [description[0] for description in cursor.description]

    conn.close()

    return columns, rows

def create_table_window():
    columns, table_rows = load_table()

    window = tk.Tk()
    window.title("Table Viewer")
    window.geometry('800x500')


    tree = ttk.Treeview(window)
    tree["columns"] = tuple(range(len(columns)))
    tree["show"] = "headings"


    for i, column in enumerate(columns):
        tree.heading(i, text=column)


    for row in table_rows:
        tree.insert("", tk.END, values=row)

    scrollbar = ttk.Scrollbar(window, orient="vertical")
    tree.configure(yscrollcommand=scrollbar.set)

    
    tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.config(command=tree.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    window.mainloop()

create_table_window()
