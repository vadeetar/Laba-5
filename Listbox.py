import tkinter as tk

def show_selection():
    selection = listbox.curselection()
    if selection:
        item = listbox.get(selection[0])
        label.config(text=f"Вы выбрали: {item}")

# Создаем окно
root = tk.Tk()
root.title("Простой Listbox")

# Создаем Listbox
listbox = tk.Listbox(root, height=5)
listbox.pack(pady=10)

# Добавляем элементы
for item in ["Яблоко", "Банан", "Апельсин", "Виноград", "Груша"]:
    listbox.insert(tk.END, item)

# Кнопка для показа выбора
button = tk.Button(root, text="Показать выбранное", command=show_selection)
button.pack(pady=5)

# Метка для вывода результата
label = tk.Label(root, text="Выберите элемент из списка")
label.pack(pady=10)

# Запускаем приложение
root.mainloop()