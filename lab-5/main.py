import sys
import logging
import requests
from functools import wraps
logger = logging.getLogger("currency_logger")
logger.setLevel(logging.ERROR)

stream_handler = logging.StreamHandler(sys.stdout)
stream_handler.setLevel(logging.ERROR)
formatter = logging.Formatter("%(levelname)s: %(message)s")
stream_handler.setFormatter(formatter)

if not logger.handlers:
    logger.addHandler(stream_handler)


def log_errors(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            logger.error(str(e))
            return None
        except requests.exceptions.RequestException as e:
            logger.error(f"Ошибка выполнения запроса к API: {e}")
            return None
        except Exception as e:
            logger.error(f"Непредвиденная ошибка: {e}")
            return None
    return wrapper

@log_errors
def get_currencies(currency_codes: list, url: str = "https://www.cbr-xml-daily.ru/daily_json.js") -> dict | None:
    """
    Возвращает словарь курсов валют для валют из списка currency_codes.
    Ключи - символьные коды валют, значения - их курсы (Value).
    В случае любой из описанных ошибок возвращает None.
    """
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    
    if "Valute" not in data or not isinstance(data["Valute"], dict):
        raise ValueError("в ответе не содержатся курсы валют")
        
    result = {}
    for code in currency_codes:
        if code not in data["Valute"]:
            raise ValueError(f"в словаре курсов валют нет валюты {code}")
        result[code] = data["Valute"][code]["Value"]
        
    return result