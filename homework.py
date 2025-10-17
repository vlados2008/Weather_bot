import time
from config import TG_TOKEN, U_S_C, U_S
from bot_classes import Bot, Keyboard, InlineKeyboard, InlineBtn
from weather_classes import Weather
from datetime import datetime


bot = Bot(TG_TOKEN)

users = {}

while True:
    updates = bot.getUpdates()
    for update in updates:
        message = update.get_message()
        user = update.get_user()

        username = user.get_username()

        from_id = message.get_from_id()
        text = message.get_text()
        type = update.get_type()
        if from_id not in users:
            users[from_id] = {'status': 'default', 'request_counter': 0}

        if type == "text":
            if text == '/start':
                keyboard = Keyboard()
                keyboard.add_row(["Search weather"])
                keyboard.add_row(["Show count search", "Show saved"])
                message.send(f"Welcome {username}")
                message.send("Choose your action in menu", keyboard)

            elif text == 'Search weather':
                users[from_id]['status'] = 'waiting_city'
                message.send('Enter city')
                tmp = []
                with open(U_S_C, 'r', encoding='utf-8') as file:
                    is_find = False
                    for line in file.readlines():
                        line = line.strip()
                        info_user = line.split(':')
                        id = info_user[0]
                        count = int(info_user[1])
                        if id == str(from_id):
                            is_find = True
                            count += 1
                            user = {'id':id, 'count':count}
                            tmp.append(user)
                            break
                        user = {'id':id, 'count':count}
                        tmp.append(user)
                        
                    if not is_find:
                        new_user = {"id": from_id, "count": 1}
                        tmp.append(new_user)
                    
                with open(U_S_C, 'w', encoding='utf-8') as file:
                    for user in tmp:
                        file.write(f"{user['id']}:{user['count']}\n")

            elif text == 'Show count search':
                with open(U_S_C, 'r', encoding='utf-8') as file:
                    is_find = False
                    for line in file.readlines():
                        line = line.strip()
                        info_user = line.split(':')
                        id = info_user[0]
                        count = int(info_user[1])
                        if id == str(from_id):
                            is_find = True
                            message.send(f"You made {count} requests")
                            break

                    if not is_find:
                        message.send("I don't know")

                users[from_id] = {'status': 'default'}

            elif text == 'Show saved':
                    # 1 - Открываем файл на чтение
                    with open (U_S, 'r', encoding='utf-8') as file:
                        # 2 - Достаем все линии
                        for line in file.readlines():
                            # 3 - Перебираем каждую линию и разрезаем на отдельные переменные
                            line = line.split(';')
                            user_id, city, temp, s_w, c, w_d, data_time = line[0], line[1], line[2], line[3], line[4], line[5], line[6]
                            # 4 - проверяем каждый чат ид с чат ид который нажал посмотреть сохраненки
                            if str(user_id) == str(update.get_chat_id()):
                                # 5 - если ид совпали формируем текст погоды из наших значение и отправляем его ЦИКЛ ПРОДОЛЖАЕТ ПРОВЕРЯТЬ СЛЕД ЛИНИИ
                                text = (
                                    f"Город: {city}. Время: {data_time} \nТемпература: {temp} \nСкорость ветра: {s_w} \nОблачность: {c} \nОписание погоды: {w_d}"
                                )
                                message.send(text)

            elif users[from_id]['status'] == 'waiting_city':
                city = text
                weather = Weather(city)
                result_dict, result_str = weather.get_weather()
                inline_keyboard = InlineKeyboard()

                inline_keyboard.add_row(
                    [
                        InlineBtn(
                            "Сохранить",f"s_{city};{result_dict['temperature']};{result_dict['wind_speed']};{result_dict['cloudiness']};{result_dict['info_weather']};"
                        )
                    ]
                )
                message.send(result_str, inline_keyboard)

                users[from_id] = {'status': 'default'}

        elif type == "callback_query":
            if update.get_data().startswith('s_'):
               
                data = update.get_data().split("_")[1]
                data = f"{update.get_chat_id()};{data}{datetime.now().strftime('%d/%m/%Y %H:%M')}\n"
                # save to file
                with open(U_S, 'a', encoding='utf-8') as file:
                    file.write(data)

    time.sleep(1.5)

