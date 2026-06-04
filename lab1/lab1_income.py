
class Income:
    """Класс, представляющий доход."""
    def __init__(self, date, source, amount):
        self.date = date          # строка в формате ГГГГ.ММ.ДД
        self.source = source      # строка
        self.amount = int(amount) # целое число

    def __repr__(self):
        return f"Income(date='{self.date}', source='{self.source}', amount={self.amount})"

def parse_income_string(s):

    # Удаляем "Доходы:" и разделяем по пробелам
    without_prefix = s.replace("Доходы:", "", 1).strip()
    parts = without_prefix.split()
    # parts = [дата, источник, сумма]
    date_str = parts[0]
    source_str = parts[1]
    amount_str = parts[2]
    return Income(date_str, source_str, amount_str)

def main():
    print("Введите строку в формате: Доходы: ГГГГ.ММ.ДД источник сумма")
    user_input = input("> ")
    income = parse_income_string(user_input)
    print("Создан объект:", income)

if __name__ == "__main__":
    main()