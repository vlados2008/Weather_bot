import requests
import json

class Bot:

    class User:
        def __init__(self, message):
            self.__first_name = message['from']['first_name']
            if 'last_name' in message['from']:
                self.__last_name = message['from']['last_name']
            else:
                self.__last_name = ""
            self.__username = message['from']['username']

        # PROPERTY
        def get_first_name(self):
            return self.__first_name
        
        def get_last_name(self):
            return self.__last_name
        
        def get_username(self):
            return self.__username
            
    class Message:
        def __init__(self, message, url_tg):
            self.__text = message['text']
            self.__message_id = message['message_id']
            self.__from_id = message['from']['id']
            self.__url_tg = url_tg

        def get_text(self):
            return self.__text
        
        def get_message_id(self):
            return self.__message_id

        def get_from_id(self):
            return self.__from_id

        def send(self, text, keyboard = None):
            chat_id = self.__from_id
            
            if keyboard is None:
                requests.get(f"{self.__url_tg}/sendMessage", params={'text': text, 'chat_id': chat_id})
            else:
                resp = requests.get(f"{self.__url_tg}/sendMessage", params={'text': text, 'chat_id': chat_id, "reply_markup": keyboard.json()})

    class Update:
        def __init__(self, dict, url_tg):
            # ERROR + PROPERTY
            if 'message' in dict:
                self.__chat_id = dict['message']['chat']['id']
                self.__message = Bot.Message(dict['message'], url_tg)
                self.__user = Bot.User(dict['message'])
                self.__type = 'text'

            elif 'callback_query' in dict:
                self.__chat_id = dict['callback_query']['message']['chat']['id']
                self.__message = Bot.Message(dict['callback_query']['message'], url_tg)
                self.__user = Bot.User(dict['callback_query'])
                self.__data = dict['callback_query']['data']
                self.__type = 'callback_query'

        def get_chat_id(self):
            return self.__chat_id
        
        def get_message(self):
            return self.__message
        
        def get_user(self):
            return self.__user
        
        def get_type(self):
            return self.__type
        
        def get_data(self):
            return self.__data
        

    def __init__(self,token):
        self.__url_tg = f"https://api.telegram.org/bot{token}"
        self.__update_id = 0

    def getUpdates(self):
        resp = requests.get(f"{self.__url_tg}/getUpdates", params={"offset": self.__update_id+1})
        updates = []
        if resp.status_code == 200:
            data = resp.json()

            for dict_update in data['result']:
                self.__update_id = dict_update['update_id']
                update = Bot.Update(dict_update, self.__url_tg)
                updates.append(update)
        return updates

class Keyboard:
    def __init__(self):
        self.keyboard = {
            'keyboard': [],
            "resize_keyboard": True
        }

    def add_row(self, params):
        self.keyboard['keyboard'].append(params)

    def json(self):
        return json.dumps(self.keyboard)

class InlineKeyboard:
    def __init__(self):
        self.inline_keyboard = {
            "inline_keyboard": [
            ]
        }

    def add_row(self, buttons):
        keyboard = []
        for button in buttons:
            keyboard.append({"text": button.get_text(), "callback_data": button.get_callback_data()})
        self.inline_keyboard["inline_keyboard"].append(keyboard)

    def json(self):
        return json.dumps(self.inline_keyboard)

class InlineBtn:
    def __init__(self, text, callback_data):
        self.__text = text
        self.__callback_data = callback_data

    def get_text(self):
        return self.__text
    
    def get_callback_data(self):
        return self.__callback_data
