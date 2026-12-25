import json 
import logging


class ConfigError(Exception):
    pass
class minGradError(Exception):
    pass



def ask_float(prompt):
    while True:
        try:
            text = input(prompt)
            if text.strip().lower() == "stop":
                return None
            if int(text) < 0:
                logging.exception("Отрицательное число")
                raise minGradError(print("Число не может быть отрицательным"))
            return float(text.replace(",", "."))
        except ValueError:
            print("Нужно число")
        except minGradError as e:
            print(e)

def convert(value, factor):
    return value * factor



def load_config(path,def_config):
    try:
        with open(path, encoding="utf-8") as f:
            file_config = json.load(f)
        for key in def_config:
            if key not in file_config:
                file_config[key] = def_config[key]
        return file_config
    except json.JSONDecodeError as e:
        raise ConfigError( f"Ошибка в JSON, строка {e.lineno}: {e.msg}") from e
    


def menu(config):
    for nums,key in enumerate(config["conversions"],0):
        print(f"Режим - {key} / номер - {nums}")
    print("Для выхода из программы введите - stop")
        
def choice(config):
    while True:
        try:
            modes = list(config["conversions"])
            index = int(input("Выберите режим конвертации: "))
            key = modes[index]
            if 0 <= index <= len(modes):
                return key
            elif index=="stop":
                return None
            else:
                print("Такого пункта нет")
        except ValueError as e:
            print(e)


