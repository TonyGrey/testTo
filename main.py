import requests
import json
from flask import Flask

pagestring = requests.get('https://cbr-xml-daily.ru/daily_json.js').text

currencies = json.loads(pagestring)

# print(currencies['Valute'])

# print('Валюты')
#
# for currency in currencies['Valute']:
#     print(currency)


app = Flask(__name__)  # Инициализация

@app.route("/")  # Декоратор для обработки ответа на конкретном URL пути
def hello():
    return "Hello World!"  # Ответ пользователю в HTML виде

if __name__ == "__main__":
    app.run()
