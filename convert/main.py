import convert.utils as ut
from pathlib import Path

import logging
from convert.logger_setup import setup_logging

BASE_DIR=Path(__file__).parent.parent
CONFIG_PATH = BASE_DIR / "config.json"
LOG_PATH = BASE_DIR / "log.txt"

setup_logging(LOG_PATH)

DEFAULT_CONFIG = {
    "title": "Мой конвертер",
    "precision": 2,
    "log_file": "converter.log",
    "conversions": {
        "km_mi": 0.621371,
        "kg_lb": 2.204623,
        "m_ft": 3.28084,
        "rub_$": 87.45,
        "rub_euro": 100,
    },
}

def main():
    try:
        logging.info("Программа запущена")
        config = ut.load_config(CONFIG_PATH,DEFAULT_CONFIG)
        precisiion=config.get("precision",2)
        print(config["title"])
        while True:
            ut.menu(config)
            rejim_ch = ut.choice(config)
            if rejim_ch==None:
                logging.info("Выход из программы...")
                print("Выход из программы...")
                return
            value=ut.ask_float("Введите значение: ")
            if value==None:
                logging.info("Выход из программы...")
                print("Выход из программы...")
                return
            coefficient = config["conversions"][rejim_ch]
            result= ut.convert(value, coefficient)
            print(f" Режим конвертации - {rejim_ch} / Значение {value} = {result:.{precisiion}}")
            logging.info(f"{value} = {result:.2f}")
    except ValueError as e:
        print(e)
        logging.exception("Некорректное число")
    except IndexError as e:
        print(e)
        logging.exception("Неверный индекс")


if __name__=="__main__":
    main()



