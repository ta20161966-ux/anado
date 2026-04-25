import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

# --- Функции работы с данными ---

def load_data():
    """Загружает данные из файла trainings.json, если он существует."""
    try:
        with open("trainings.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_data(data):
    """Сохраняет список тренировок в файл trainings.json."""
    with open("trainings.json", "w") as file:
        json.dump(data, file, indent=4)

def validate_input(date_str, duration_str):
    """Проверяет корректность введённых данных."""
    try:
        # Проверка даты (формат ГГГГ-ММ-ДД)
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Ошибка", "Неверный формат даты. Используйте ГГГГ-ММ-ДД (например, 2026-04-25).")
        return False

    try:
        # Проверка длительности (положительное число)
        duration = float(duration_str)
        if duration <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Ошибка", "Длительность должна быть положительным числом.")
        return False

    return True

# --- Функции для GUI ---

def add_training():
    """Добавляет новую тренировку в таблицу и в список данных."""
    date = entry_date.get()
    tr_type = entry_type.get()
    duration = entry_duration.get()

    if not (date and tr_type and duration):
        messagebox.showwarning("Внимание", "Все поля должны быть заполнены.")
        return

    if validate_input(date, duration):
        new_record = [date, tr_type, duration]
        data.append(new_record)
        save_data(data)
        update_treeview()

        # Очистка полей после добавления
        entry_date.delete(0, tk.END)
        entry_type.delete(0, tk.END)
        entry_duration.delete(0, tk.END)

def update_treeview(filter_date="", filter_type=""):
    """Обновляет содержимое таблицы на основе фильтров."""
    for i in tree.get_children():
        tree.delete(i)

    for record in data:
        # Применение фильтров
        if (filter_date in record[0]) and (filter_type in record[1] or filter_type == ""):
            tree.insert("", tk.END, values=record)

def on_filter_change(*args):
    """Вызывается при изменении фильтров."""
    filter_date = entry_filter_date.get()
    filter_type = entry_filter_type.get()
    update_treeview(filter_date, filter_type)

# --- Основное окно приложения ---

root = tk.Tk()
root.title("Training Planner")
root.geometry("700x500")

# Загрузка данных при старте
data = load_data()

# --- Ввод данных ---
frame_input = tk.LabelFrame(root, text="Добавить тренировку", padx=10, pady=10)
frame_input.pack(padx=10, pady=10, fill="x")

tk.Label(frame_input, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=0, sticky="e")
entry_date = tk.Entry(frame_input, width=15)
entry_date.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Тип:").grid(row=1, column=0, sticky="e")
entry_type = tk.Entry(frame_input, width=15)
entry_type.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Длительность:").grid(row=2, column=0, sticky="e")
entry_duration = tk.Entry(frame_input, width=15)
entry_duration.grid(row=2, column=1, padx=5, pady=5)

btn_add = tk.Button(frame_input, text="Добавить тренировку", command=add_training)
btn_add.grid(row=3, column=0, columnspan=2, pady=10)

# --- Фильтрация ---
frame_filter = tk.LabelFrame(root, text="Фильтр", padx=10, pady=10)
frame_filter.pack(padx=10, pady=10, fill="x")

tk.Label(frame_filter, text="Дата:").grid(row=0, column=0, sticky="e")
entry_filter_date = tk.Entry(frame_filter)
entry_filter_date.grid(row=0, column=1, padx=5, pady=5)
entry_filter_date.bind("<KeyRelease>", on_filter_change)

tk.Label(frame_filter, text="Тип:").grid(row=1, column=0, sticky="e")
entry_filter_type = tk.Entry(frame_filter)
entry_filter_type.grid(row=1, column=1, padx=5, pady=5)
entry_filter_type.bind("<KeyRelease>", on_filter_change)

# --- Таблица с данными ---
frame_tree = tk.Frame(root)
frame_tree.pack(padx=10, pady=(0, 10), fill="both", expand=True)

columns = ("Дата", "Тип", "Длительность")
tree = ttk.Treeview(frame_tree, columns=columns, show="headings")
tree.heading("Дата", text="Дата")
tree.heading("Тип", text="Тип")
tree.heading("Длительность", text="Длительность")
tree.pack(fill="both", expand=True)

# Полоса прокрутки для таблицы
scrollbar = ttk.Scrollbar(frame_tree, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# Начальное заполнение таблицы
update_treeview()

root.mainloop()
