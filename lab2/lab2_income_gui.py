import os
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox

class Income:
    def __init__(self, date, source, amount):
        self.date = date
        self.source = source
        self.amount = int(amount)

    def to_tuple(self):
        return (self.date, self.source, self.amount)

    @staticmethod
    def from_string(s):
        # Ожидаем: "Доходы: 2024.03.28 зарплата 1200"
        without_prefix = s.replace("Доходы:", "", 1).strip()
        parts = without_prefix.split()
        if len(parts) != 3:
            raise ValueError(f"Неверный формат: {s}")
        return Income(parts[0], parts[1], parts[2])

def get_data_file_path():
    """Возвращает путь к файлу incomes.txt в папке data (относительно корня проекта)"""
    # Поднимаемся на уровень выше от lab2 (туда, где лежит папка data)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)   # создаём data, если её нет
    return os.path.join(data_dir, "incomes.txt")

def load_incomes_from_file():
    filename = get_data_file_path()
    incomes = []
    if not os.path.exists(filename):
        # Создаём файл с примерами
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("Доходы: 2024.03.28 зарплата 50000\n")
            f.write("Доходы: 2024.03.29 фриланс 12000\n")
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    incomes.append(Income.from_string(line))
                except ValueError as e:
                    print("Ошибка в строке:", e)
    return incomes

def save_incomes_to_file(incomes):
    filename = get_data_file_path()
    with open(filename, 'w', encoding='utf-8') as f:
        for inc in incomes:
            f.write(f"Доходы: {inc.date} {inc.source} {inc.amount}\n")

class IncomeApp:
    def __init__(self, root):
        self.root = root
        self.incomes = load_incomes_from_file()

        self.root.title("Доходы - Работа 2")
        self.root.geometry("600x400")

        # Таблица
        self.tree = ttk.Treeview(root, columns=("date", "source", "amount"), show="headings")
        self.tree.heading("date", text="Дата")
        self.tree.heading("source", text="Источник")
        self.tree.heading("amount", text="Сумма")
        self.tree.column("date", width=100)
        self.tree.column("source", width=200)
        self.tree.column("amount", width=100)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Кнопки
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Добавить", command=self.add_income).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Удалить выделенный", command=self.delete_selected).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Обновить", command=self.refresh_table).pack(side=tk.LEFT, padx=5)

        self.refresh_table()

    def refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for inc in self.incomes:
            self.tree.insert("", tk.END, values=inc.to_tuple())

    def add_income(self):
        date = simpledialog.askstring("Добавить", "Дата (ГГГГ.ММ.ДД):")
        if not date:
            return
        source = simpledialog.askstring("Добавить", "Источник:")
        if not source:
            return
        amount_str = simpledialog.askstring("Добавить", "Сумма (целое):")
        if not amount_str or not amount_str.isdigit():
            messagebox.showerror("Ошибка", "Сумма должна быть целым числом")
            return
        amount = int(amount_str)
        new_inc = Income(date, source, amount)
        self.incomes.append(new_inc)
        save_incomes_to_file(self.incomes)
        self.refresh_table()

    def delete_selected(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Удаление", "Ничего не выбрано")
            return
        item = selected[0]
        index = self.tree.index(item)
        del self.incomes[index]
        save_incomes_to_file(self.incomes)
        self.refresh_table()

if __name__ == "__main__":
    root = tk.Tk()
    app = IncomeApp(root)
    root.mainloop()