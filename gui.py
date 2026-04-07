# gui.py

import tkinter as tk
from tkinter import messagebox
from matrix_operations import add_matrices, multiply_matrices


BG_COLOR = "#f4f6f9"
FRAME_COLOR = "#ffffff"
BTN_COLOR = "#4a90e2"
BTN_TEXT = "#ffffff"


def create_matrix(frame, rows, cols):
    entries = []
    for i in range(rows):
        row_entries = []
        for j in range(cols):
            entry = tk.Entry(
                frame,
                width=6,
                justify="center",
                font=("Arial", 10)
            )
            entry.grid(row=i, column=j, padx=3, pady=3)
            row_entries.append(entry)
        entries.append(row_entries)
    return entries


def extract_matrix(entries):
    matrix = []
    for row in entries:
        matrix.append([float(e.get()) for e in row])
    return matrix


def display_result(matrix):
    result_window = tk.Toplevel()
    result_window.title("Result")
    result_window.configure(bg=BG_COLOR)

    container = tk.Frame(result_window, bg=FRAME_COLOR, padx=15, pady=15)
    container.pack(padx=20, pady=20)

    tk.Label(
        container,
        text="Result Matrix",
        font=("Arial", 14, "bold"),
        bg=FRAME_COLOR
    ).grid(row=0, column=0, columnspan=len(matrix[0]), pady=(0, 10))

    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            tk.Label(
                container,
                text=str(round(matrix[i][j], 4)),
                width=8,
                relief="ridge",
                bg="#eef1f5",
                font=("Arial", 10)
            ).grid(row=i + 1, column=j, padx=3, pady=3)


def launch_app():
    root = tk.Tk()
    root.title("Matrix Calculator - Simulation Project")
    root.geometry("900x600")
    root.configure(bg=BG_COLOR)

    # ===== TITLE =====
    tk.Label(
        root,
        text="Matrix Operations Simulator",
        font=("Arial", 18, "bold"),
        bg=BG_COLOR
    ).pack(pady=20)

    # ===== DIMENSION FRAME =====
    dim_frame = tk.Frame(root, bg=FRAME_COLOR, padx=20, pady=15)
    dim_frame.pack(pady=10)

    tk.Label(dim_frame, text="Matrix A Rows", bg=FRAME_COLOR).grid(row=0, column=0)
    tk.Label(dim_frame, text="Matrix A Cols", bg=FRAME_COLOR).grid(row=0, column=1)
    tk.Label(dim_frame, text="Matrix B Rows", bg=FRAME_COLOR).grid(row=0, column=2)
    tk.Label(dim_frame, text="Matrix B Cols", bg=FRAME_COLOR).grid(row=0, column=3)

    entry_a_rows = tk.Entry(dim_frame, width=6)
    entry_a_cols = tk.Entry(dim_frame, width=6)
    entry_b_rows = tk.Entry(dim_frame, width=6)
    entry_b_cols = tk.Entry(dim_frame, width=6)

    entry_a_rows.grid(row=1, column=0, padx=5, pady=5)
    entry_a_cols.grid(row=1, column=1, padx=5, pady=5)
    entry_b_rows.grid(row=1, column=2, padx=5, pady=5)
    entry_b_cols.grid(row=1, column=3, padx=5, pady=5)

    entry_a_rows.insert(0, "2")
    entry_a_cols.insert(0, "2")
    entry_b_rows.insert(0, "2")
    entry_b_cols.insert(0, "2")

    # ===== MATRIX CONTAINER =====
    matrix_container = tk.Frame(root, bg=BG_COLOR)
    matrix_container.pack(pady=20)

    frame_A = tk.LabelFrame(
        matrix_container,
        text="Matrix A",
        bg=FRAME_COLOR,
        font=("Arial", 12, "bold"),
        padx=15,
        pady=15
    )
    frame_A.grid(row=0, column=0, padx=40)

    frame_B = tk.LabelFrame(
        matrix_container,
        text="Matrix B",
        bg=FRAME_COLOR,
        font=("Arial", 12, "bold"),
        padx=15,
        pady=15
    )
    frame_B.grid(row=0, column=1, padx=40)

    entries_A = []
    entries_B = []

    def generate_matrices():
        nonlocal entries_A, entries_B

        for widget in frame_A.winfo_children():
            widget.destroy()
        for widget in frame_B.winfo_children():
            widget.destroy()

        try:
            rows_A = int(entry_a_rows.get())
            cols_A = int(entry_a_cols.get())
            rows_B = int(entry_b_rows.get())
            cols_B = int(entry_b_cols.get())
        except ValueError:
            messagebox.showerror("Error", "Dimensions must be integers.")
            return

        entries_A = create_matrix(frame_A, rows_A, cols_A)
        entries_B = create_matrix(frame_B, rows_B, cols_B)

    # ===== BUTTONS =====
    btn_frame = tk.Frame(root, bg=BG_COLOR)
    btn_frame.pack(pady=20)

    def compute(operation):
        try:
            A = extract_matrix(entries_A)
            B = extract_matrix(entries_B)

            if operation == "add":
                result = add_matrices(A, B)
            elif operation == "multiply":
                result = multiply_matrices(A, B)
            else:
                raise ValueError("Invalid operation.")

            display_result(result)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(
        root,
        text="Generate Matrices",
        bg=BTN_COLOR,
        fg=BTN_TEXT,
        width=20,
        command=generate_matrices
    ).pack(pady=10)

    tk.Button(
        btn_frame,
        text="Add",
        bg=BTN_COLOR,
        fg=BTN_TEXT,
        width=12,
        command=lambda: compute("add")
    ).grid(row=0, column=0, padx=15)

    tk.Button(
        btn_frame,
        text="Multiply",
        bg=BTN_COLOR,
        fg=BTN_TEXT,
        width=12,
        command=lambda: compute("multiply")
    ).grid(row=0, column=1, padx=15)

    generate_matrices()
    root.mainloop()
