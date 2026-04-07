# gui.py

import tkinter as tk
from tkinter import messagebox
from matrix_operations import (
    add_matrices,
    multiply_matrices,
    subtract_matrices,
    matrix_vector_multiply,
    add_vectors,
)

# ===== STYLE (scaled x2) =====
BG_COLOR = "#f4f6f9"
FRAME_COLOR = "#ffffff"
BTN_COLOR = "#4a90e2"
BTN_TEXT = "#ffffff"

FONT_MAIN = ("Arial", 16)
FONT_TITLE = ("Arial", 24, "bold")
FONT_ENTRY = ("Arial", 14)

ENTRY_WIDTH = 8


def create_matrix(frame, rows, cols):
    entries = []
    for i in range(rows):
        row_entries = []
        for j in range(cols):
            e = tk.Entry(frame, width=ENTRY_WIDTH, justify="center", font=FONT_ENTRY)
            e.grid(row=i, column=j, padx=6, pady=6)
            row_entries.append(e)
        entries.append(row_entries)
    return entries


def create_vector_row(frame, cols):
    entries = []
    for j in range(cols):
        e = tk.Entry(frame, width=ENTRY_WIDTH, justify="center", font=FONT_ENTRY)
        e.grid(row=0, column=j, padx=6, pady=6)
        entries.append(e)
    return entries


def create_vector_col(frame, rows):
    entries = []
    for i in range(rows):
        e = tk.Entry(frame, width=ENTRY_WIDTH, justify="center", font=FONT_ENTRY)
        e.grid(row=i, column=0, padx=6, pady=6)
        entries.append(e)
    return entries


def extract_matrix(entries):
    return [[float(e.get()) for e in row] for row in entries]


def extract_vector_row(entries):
    return [float(e.get()) for e in entries]


def extract_vector_col(entries):
    return [[float(e.get())] for e in entries]


def display_result(matrix, title="Result"):
    win = tk.Toplevel()
    win.title(title)
    win.geometry("600x400")
    win.configure(bg=BG_COLOR)

    frame = tk.Frame(win, bg=FRAME_COLOR, padx=20, pady=20)
    frame.pack(padx=20, pady=20)

    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            tk.Label(
                frame,
                text=round(matrix[i][j], 4),
                width=10,
                height=2,
                relief="ridge",
                font=FONT_MAIN,
            ).grid(row=i, column=j, padx=5, pady=5)


def launch_app():
    root = tk.Tk()
    root.title("Matrix Simulation System")
    root.geometry("1600x1000")  # x2 scaling
    root.configure(bg=BG_COLOR)

    # ===== TITLE =====
    tk.Label(root, text="Matrix Simulation System", font=FONT_TITLE, bg=BG_COLOR).pack(
        pady=20
    )

    # ===== DIMENSIONS =====
    dim_frame = tk.Frame(root, bg=FRAME_COLOR, padx=20, pady=20)
    dim_frame.pack(pady=10)

    tk.Label(dim_frame, text="P (rows)", font=FONT_MAIN, bg=FRAME_COLOR).grid(
        row=0, column=0, padx=10
    )
    tk.Label(dim_frame, text="T (cols)", font=FONT_MAIN, bg=FRAME_COLOR).grid(
        row=0, column=1, padx=10
    )

    entry_P = tk.Entry(dim_frame, width=6, font=FONT_MAIN)
    entry_T = tk.Entry(dim_frame, width=6, font=FONT_MAIN)

    entry_P.grid(row=1, column=0, padx=10)
    entry_T.grid(row=1, column=1, padx=10)

    entry_P.insert(0, "2")
    entry_T.insert(0, "2")

    # ===== MATRICES =====
    container = tk.Frame(root, bg=BG_COLOR)
    container.pack(pady=20)

    frame_M1 = tk.LabelFrame(
        container, text="Matrix M1", bg=FRAME_COLOR, font=FONT_MAIN, padx=20, pady=20
    )
    frame_M2 = tk.LabelFrame(
        container, text="Matrix M2", bg=FRAME_COLOR, font=FONT_MAIN, padx=20, pady=20
    )

    frame_M1.grid(row=0, column=0, padx=40)
    frame_M2.grid(row=0, column=1, padx=40)

    # ===== VECTORS =====
    vector_frame = tk.Frame(root, bg=BG_COLOR)
    vector_frame.pack(pady=10)

    frame_S = tk.LabelFrame(
        vector_frame,
        text="Vector S (1 x T)",
        bg=FRAME_COLOR,
        font=FONT_MAIN,
        padx=20,
        pady=20,
    )
    frame_I = tk.LabelFrame(
        vector_frame,
        text="Vector I (P x 1)",
        bg=FRAME_COLOR,
        font=FONT_MAIN,
        padx=20,
        pady=20,
    )

    frame_S.grid(row=0, column=0, padx=40)
    frame_I.grid(row=0, column=1, padx=40)

    entries_M1 = []
    entries_M2 = []
    entries_S = []
    entries_I = []

    M3_result = None

    def generate_all():
        nonlocal entries_M1, entries_M2, entries_S, entries_I

        for f in [frame_M1, frame_M2, frame_S, frame_I]:
            for w in f.winfo_children():
                w.destroy()

        try:
            P = int(entry_P.get())
            T = int(entry_T.get())
        except:
            messagebox.showerror("Error", "Invalid dimensions")
            return

        entries_M1 = create_matrix(frame_M1, P, T)
        entries_M2 = create_matrix(frame_M2, P, T)
        entries_S = create_vector_row(frame_S, T)
        entries_I = create_vector_col(frame_I, P)

    # ===== OPERATIONS =====
    def compute_basic(op):
        try:
            A = extract_matrix(entries_M1)
            B = extract_matrix(entries_M2)

            if op == "add":
                result = add_matrices(A, B)
            elif op == "multiply":
                result = multiply_matrices(A, B)

            display_result(result, f"{op.upper()} Result")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def compute_M3():
        nonlocal M3_result
        try:
            M1 = extract_matrix(entries_M1)
            M2 = extract_matrix(entries_M2)

            M3_result = subtract_matrices(M2, M1)
            display_result(M3_result, "M3 = M2 - M1")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def compute_K():
        try:
            if M3_result is None:
                raise ValueError("Compute M3 first.")

            S = extract_vector_row(entries_S)
            I = extract_vector_col(entries_I)

            temp = matrix_vector_multiply(M3_result, S)
            K = add_vectors(I, temp)

            display_result(K, "Vector K")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ===== BUTTONS =====
    btn_frame = tk.Frame(root, bg=BG_COLOR)
    btn_frame.pack(pady=30)

    tk.Button(
        root,
        text="Generate All",
        bg=BTN_COLOR,
        fg=BTN_TEXT,
        font=FONT_MAIN,
        width=20,
        height=2,
        command=generate_all,
    ).pack(pady=10)

    tk.Button(
        btn_frame,
        text="Add",
        bg=BTN_COLOR,
        fg=BTN_TEXT,
        font=FONT_MAIN,
        width=12,
        height=2,
        command=lambda: compute_basic("add"),
    ).grid(row=0, column=0, padx=20)

    tk.Button(
        btn_frame,
        text="Multiply",
        bg=BTN_COLOR,
        fg=BTN_TEXT,
        font=FONT_MAIN,
        width=12,
        height=2,
        command=lambda: compute_basic("multiply"),
    ).grid(row=0, column=1, padx=20)

    tk.Button(
        btn_frame,
        text="Compute M3",
        bg=BTN_COLOR,
        fg=BTN_TEXT,
        font=FONT_MAIN,
        width=15,
        height=2,
        command=compute_M3,
    ).grid(row=0, column=2, padx=20)

    tk.Button(
        btn_frame,
        text="Compute K",
        bg=BTN_COLOR,
        fg=BTN_TEXT,
        font=FONT_MAIN,
        width=15,
        height=2,
        command=compute_K,
    ).grid(row=0, column=3, padx=20)

    generate_all()
    root.mainloop()
