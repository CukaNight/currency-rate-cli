import requests
import json
from datetime import datetime

def get_currency_data():
    url = "https://www.cbr-xml-daily.ru/daily_json.js"
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.json()
    else:
        print("Ошибка: не удалось получить данные")
        return None
    
currencies = ["USD", "EUR", "TRY", "KZT"]
    
print("Добро пожаловать в конвертер валют ЦБ РФ!")

while True:
    print("\nМеню:")
    print("1. Показать курсы валют")
    print("2. Выйти")
    
    choice = input("Выбери пункт: ")
    
    if choice == "1":
        data = get_currency_data()
        if data:
            now = datetime.now()
            formatted = now.strftime("%Y-%m-%d %H:%M:%S")
            print(f"Курс ЦБ РФ на {formatted}")

            for code in currencies:
                name = data["Valute"][code]["Name"]
                value = data["Valute"][code]["Value"]
                print(f"{name}: {value} руб.")


    elif choice == "2":
        print("До свидания!")
        break
    else:
        print("Неверный выбор, попробуй ещё раз")

    
data = get_currency_data()
print(data["Date"])  # если выведет дату — всё ок