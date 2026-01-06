import tkinter as tk
from gtts import gTTS
from playsound import playsound
import threading
import os

FILE_ANTRIAN = "antrian.txt"

def baca_antrian():
    if not os.path.exists(FILE_ANTRIAN):
        return 0
    with open(FILE_ANTRIAN, "r") as f:
        return int(f.read())
    
def update_antrian_otomatis():
    global antrian_terakhir
    antrian_terakhir = baca_antrian()
    label_antrian_terakhir.config(text=f"A {antrian_terakhir:02d}")

    # ulangi setiap 1 detik
    root.after(1000, update_antrian_otomatis)



# ======================
# Variabel Global
# ======================
antrian_terakhir = 0
sedang_dipanggil = 0

# ======================
# Fungsi angka ke Indonesia
# ======================
def angka_ke_indo(n):
    angka = [
        "nol", "satu", "dua", "tiga", "empat",
        "lima", "enam", "tujuh", "delapan", "sembilan",
        "sepuluh", "sebelas"
    ]
    if n < 12:
        return angka[n]
    elif n < 20:
        return angka[n - 10] + " belas"
    elif n < 100:
        puluh = n // 10
        sisa = n % 10
        return angka[puluh] + " puluh" if sisa == 0 else angka[puluh] + " puluh " + angka[sisa]
    else:
        return str(n)

# ======================
# Fungsi suara
# ======================
def suara_antrian(teks):
    tts = gTTS(text=teks, lang='id')
    file = "suara.mp3"
    tts.save(file)
    playsound(file)
    os.remove(file)

# ======================
# Fungsi Antrian
# ======================
def panggil_antrian():
    global sedang_dipanggil
    if sedang_dipanggil < antrian_terakhir:
        sedang_dipanggil += 1

        label_dipanggil.config(text=f"A {sedang_dipanggil:02d}")

        teks = f"Antrian A {angka_ke_indo(sedang_dipanggil)}"
        threading.Thread(target=suara_antrian, args=(teks,)).start()

# ======================
# Window Utama
# ======================
root = tk.Tk()
root.title("Sistem Antrian Sederhana")
root.geometry("600x400")
root.configure(bg="white")

# ======================
# Judul
# ======================
tk.Label(
    root,
    text="Sistem Antrian Sederhana",
    font=("Arial", 18, "bold"),
    bg="white"
).pack(pady=20)

# ======================
# Tombol
# ======================
frame_tombol = tk.Frame(root, bg="white")
frame_tombol.pack(pady=10)

tk.Button(
    frame_tombol,
    text="Panggil Antrian",
    width=20,
    height=2,
    bg="#c8bdb7",
    command=panggil_antrian
).grid(row=0, column=1, padx=20)

# ======================
# Status
# ======================
tk.Label(
    root,
    text="Status :",
    font=("Arial", 12, "bold"),
    bg="white"
).pack(pady=10)

frame_status = tk.Frame(root, bg="white")
frame_status.pack()

# Antrian Terakhir
frame_kiri = tk.Frame(frame_status, bd=1, relief="solid", padx=20, pady=20)
frame_kiri.grid(row=0, column=0, padx=20)

tk.Label(frame_kiri, text="Antrian Terakhir :", font=("Arial", 12)).pack()
label_antrian_terakhir = tk.Label(
    frame_kiri,
    text="A 00",
    font=("Arial", 28, "bold")
)
label_antrian_terakhir.pack()

# Sedang Dipanggil
frame_kanan = tk.Frame(frame_status, bd=1, relief="solid", padx=20, pady=20)
frame_kanan.grid(row=0, column=1, padx=20)

tk.Label(frame_kanan, text="Sedang Dipanggil :", font=("Arial", 12)).pack()
label_dipanggil = tk.Label(
    frame_kanan,
    text="A 00",
    font=("Arial", 28, "bold")
)
label_dipanggil.pack()

update_antrian_otomatis()

root.mainloop()
