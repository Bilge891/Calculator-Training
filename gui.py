import math
import tkinter as tk
from tkinter import messagebox

def hesapla(op):
    try:
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        if op == "+": res = n1 + n2
        elif op == "-": res = n1 - n2
        elif op == "*": res = n1 * n2
        elif op == "/":
            if n2 == 0:
                messagebox.showerror("Hata", "Sıfıra bölünemez!")
                return
            res = n1 / n2
        elif op == "hyp": res = math.sqrt(n1**2 + n2**2)
        elif op == "med": res = (n1 + n2) / 2
        sonuc_var.set(f"Sonuç: {round(res)} ({res:g})")
    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli sayılar girin!")

pencere = tk.Tk()
pencere.title("Hesap Makinesi")
pencere.geometry("280x230")

tk.Label(pencere, text="İlk Numara:").pack(pady=(10, 0))
entry1 = tk.Entry(pencere)
entry1.pack()

tk.Label(pencere, text="İkinci Numara:").pack(pady=(5, 0))
entry2 = tk.Entry(pencere)
entry2.pack()

frame = tk.Frame(pencere)
frame.pack(pady=12)
for i, op in enumerate(["+", "-", "*", "/", "hyp", "med"]):
    tk.Button(frame, text=op, width=5, command=lambda o=op: hesapla(o)).grid(row=i//3, column=i%3, padx=3, pady=3)

sonuc_var = tk.StringVar(value="Sonuç: -")
tk.Label(pencere, textvariable=sonuc_var, font=("Arial", 11, "bold")).pack(pady=5)

pencere.mainloop()