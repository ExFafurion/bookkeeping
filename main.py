# Импорт функций из созданных модулей
from application.salary import calculate_salary
from application.db.people import get_employees

# Импорт datetime для работы с датой
from datetime import datetime

if __name__ == '__main__':
    # Вызов функций и вывод даты их вызова
    calculate_salary()
    print(f"Дата вызова calculate_salary: {datetime.today().strftime('%Y-%m-%d')}\n")
    
    get_employees()
    print(f"Дата вызова get_employees: {datetime.today().strftime('%Y-%m-%d')}")