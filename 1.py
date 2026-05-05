### 1. Программный код (`main.py`)

Этот код реализует графический интерфейс, логику фильтрации, валидацию данных и сохранение в JSON.
```python
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

class ExpenseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("850x600")

        self.expenses = self.load_data()

        self.setup_ui()
        self.update_table()

    def setup_ui(self):
        # --- Секция ввода данных ---
        input_frame = tk.LabelFrame(self.root, text="Новая запись", padx=10, pady=10)
        input_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(input_frame, text="Сумма:").grid(row=0, column=0)
        self.amount_entry = tk.Entry(input_frame, width=10)
        self.amount_entry.grid(row=0, column=1, padx=5)

        tk.Label(input_frame, text="Категория:").grid(row=0, column=2)
        self.category_cb = ttk.Combobox(input_frame, values=["Еда", "Транспорт", "Развлечения", "Спорт", "Прочее"], width=15)
        self.category_cb.grid(row=0, column=3, padx=5)

        tk.Label(input_frame, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=4)
        self.date_entry = tk.Entry(input_frame, width=12)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.grid(row=0, column=5, padx=5)

        btn_add = tk.Button(input_frame, text="Добавить расход", command=self.add_expense, bg="#2ecc71", fg="white")
        btn_add.grid(row=0, column=6, padx=10)

        # --- Секция фильтрации ---
        filter_frame = tk.LabelFrame(self.root, text="Фильтры и Аналитика", padx=10, pady=10)
        filter_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(filter_frame, text="Категория:").grid(row=0, column=0)
        self.filter_cat_cb = ttk.Combobox(filter_frame, values=["Все", "Еда", "Транспорт", "Развлечения", "Спорт", "Прочее"], width=12)
        self.filter_cat_cb.current(0)
        self.filter_cat_cb.grid(row=0, column=1, padx=5)

        btn_filter = tk.Button(filter_frame, text="Применить", command=self.update_table)
        btn_filter.grid(row=0, column=2, padx=5)

        self.total_label = tk.Label(filter_frame, text="Итого: 0.00", font=("Arial", 11, "bold"), fg="#e74c3c")
        self.total_label.grid(row=0, column=3, padx=30)

        # --- Таблица ---
        columns = ("amount", "category", "date")
        self.tree = ttk.Treeview(self.root, columns=columns, show='headings')
        self.tree.heading("amount", text="Сумма")
        self.tree.heading("category", text="Категория")
        self.tree.heading("date", text="Дата")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except: return []
        return []

    def save_data(self):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.expenses, f, indent=4, ensure_ascii=False)

    def add_expense(self):
        try:
            # Валидация суммы
            amount = float(self.amount_entry.get())
            if amount <= 0: raise ValueError("Сумма должна быть больше нуля")
            
            # Валидация категории
            category = self.category_cb.get()
            if not category: raise ValueError("Выберите категорию")
            
            # Валидация даты
            date_str = self.date_entry.get()
            datetime.strptime(date_str, "%Y-%m-%d")

            entry = {"amount": amount, "category": category, "date": date_str}
            self.expenses.append(entry)
            self.save_data()
            self.update_table()
            
            self.amount_entry.delete(0, tk.END)
            messagebox.showinfo("Успех", "Расход добавлен!")
        except ValueError as e:
            messagebox.showerror("Ошибка ввода", f"Проверьте данные: {e}")

    def update_table(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        filter_cat = self.filter_cat_cb.get()
        total = 0
        
        for exp in self.expenses:
            if filter_cat == "Все" or exp["category"] == filter_cat:
                self.tree.insert("", "end", values=(f"{exp['amount']:.2f}", exp["category"], exp["date"]))
                total += exp["amount"]
        
        self.total_label.config(text=f"Итого за период: {total:.2f}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTracker(root)
    root.mainloop()
