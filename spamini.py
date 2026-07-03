import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ==========================
# DATABASE
# ==========================
conn = sqlite3.connect("spa.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT
)
""")

conn.commit()

# ==========================
# FUNCTIONS
# ==========================

def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM customers")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)


def add_customer():
    name = txt_name.get()
    phone = txt_phone.get()

    if name == "":
        messagebox.showwarning("Thông báo", "Nhập tên khách hàng")
        return

    cursor.execute(
        "INSERT INTO customers(name,phone) VALUES(?,?)",
        (name, phone)
    )

    conn.commit()

    txt_name.delete(0, tk.END)
    txt_phone.delete(0, tk.END)

    load_data()


def delete_customer():

    selected = tree.focus()

    if selected == "":
        return

    values = tree.item(selected, "values")

    customer_id = values[0]

    cursor.execute(
        "DELETE FROM customers WHERE id=?",
        (customer_id,)
    )

    conn.commit()

    load_data()


# ==========================
# GUI
# ==========================

root = tk.Tk()

root.title("SPA MINI")

root.geometry("650x450")

root.resizable(False, False)

# -------- Frame nhập --------

frame = tk.LabelFrame(root, text="Thông tin khách hàng")
frame.pack(fill="x", padx=10, pady=10)

tk.Label(frame, text="Tên").grid(row=0, column=0, padx=5, pady=5)

txt_name = tk.Entry(frame, width=30)
txt_name.grid(row=0, column=1)

tk.Label(frame, text="Điện thoại").grid(row=1, column=0, padx=5)

txt_phone = tk.Entry(frame, width=30)
txt_phone.grid(row=1, column=1)

btn_add = tk.Button(
    frame,
    text="Thêm khách",
    bg="#4CAF50",
    fg="white",
    command=add_customer
)

btn_add.grid(row=2, column=1, pady=10)

# -------- Bảng --------

tree = ttk.Treeview(
    root,
    columns=("ID", "Tên", "Điện thoại"),
    show="headings"
)

tree.heading("ID", text="ID")
tree.heading("Tên", text="Tên")
tree.heading("Điện thoại", text="Điện thoại")

tree.column("ID", width=50)
tree.column("Tên", width=250)
tree.column("Điện thoại", width=200)

tree.pack(fill="both", expand=True, padx=10)

btn_delete = tk.Button(
    root,
    text="Xóa khách đã chọn",
    bg="red",
    fg="white",
    command=delete_customer
)

btn_delete.pack(pady=10)

load_data()

root.mainloop()