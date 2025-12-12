import tkinter as tk
from tkinter import filedialog

def open_file():
    filepath = filedialog.askopenfilename()
    if filepath:
        label.config(text=f"Файл: {filepath}")

root = tk.Tk()
root.title("Выбор файла")

btn = tk.Button(root, text="Выбрать файл", command=open_file)
btn.pack(pady=20)

label = tk.Label(root, text="Файл не выбран")
label.pack()

root.mainloop()