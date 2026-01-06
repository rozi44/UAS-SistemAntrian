import tkinter as tk
import os

FILE_ANTRIAN = "antrian.txt"

def baca_antrian():
    if not os.path.exists(FILE_ANTRIAN):
        return 0
    with open(FILE_ANTRIAN, "r") as f:
        return int(f.read())

def simpan_antrian(n):
    with open(FILE_ANTRIAN, "w") as f:
        f.write(str(n))

def ambil_antrian():
    nomor = baca_antrian() + 1
    simpan_antrian(nomor)
    label_nomor.config(text=f"A {nomor:02d}")

root = tk.Tk()
root.title("Ambil Antrian")
root.geometry("300x250")

tk.Label(
    root,
    text="Silakan Ambil Antrian",
    font=("Arial", 14, "bold")
).pack(pady=20)

tk.Button(
    root,
    text="AMBIL ANTRIAN",
    font=("Arial", 14),
    width=20,
    height=2,
    command=ambil_antrian
).pack(pady=20)

label_nomor = tk.Label(
    root,
    text="A 00",
    font=("Arial", 28, "bold")
)
label_nomor.pack(pady=10)

root.mainloop()
