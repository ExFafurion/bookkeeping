from application.salary import *
from application.db.people import *

if __name__ == '__main__':
    calculate_salary()
    get_employees()
    print('Этот модуль использует "плохой" стиль импорта (import *)')