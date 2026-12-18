import unittest
from unittest.mock import patch, MagicMock
import io
import logging
import requests
from main import get_currencies

class TestGetCurrencies(unittest.TestCase):
    def setUp(self):
        self.log_capture = io.StringIO()
        self.handler = logging.StreamHandler(self.log_capture)
        self.handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
        
        self.logger = logging.getLogger("currency_logger")
        self.logger.addHandler(self.handler)

    def tearDown(self):
        self.logger.removeHandler(self.handler)
        self.log_capture.close()

    @patch('requests.get')
    def test_get_currencies_success(self, mock_get):
        """Проверка ключей и значений возвращаемого словаря при успешном запросе"""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "Valute": {
                "USD": {"Value": 83.0426},
                "EUR": {"Value": 90.5746}
            }
        }
        mock_get.return_value = mock_response
        
        result = get_currencies(["USD", "EUR"])
        
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        self.assertIn("USD", result)
        self.assertIn("EUR", result)
        self.assertEqual(result["USD"], 83.0426)
        self.assertEqual(result["EUR"], 90.5746)

    @patch('requests.get')
    def test_get_currencies_request_error(self, mock_get):
        """Проверка обработки исключения ошибки выполнения запроса к API"""
        mock_get.side_effect = requests.exceptions.RequestException("Connection error")
        
        result = get_currencies(["USD"])
        
        self.assertIsNone(result)
        log_output = self.log_capture.getvalue()
        self.assertIn("Ошибка выполнения запроса к API", log_output)
        self.assertIn("Connection error", log_output)

    @patch('requests.get')
    def test_get_currencies_no_valute_in_response(self, mock_get):
        """Проверка обработки исключения: в ответе не содержатся курсы валют"""
        mock_response = MagicMock()
        mock_response.json.return_value = {"Date": "2026-12-03T11:30:00+03:00"}
        mock_get.return_value = mock_response
        
        result = get_currencies(["USD"])
        
        self.assertIsNone(result)
        log_output = self.log_capture.getvalue()
        self.assertIn("в ответе не содержатся курсы валют", log_output)

    @patch('requests.get')
    def test_get_currencies_currency_not_found(self, mock_get):
        """Проверка обработки исключения: в словаре нет запрашиваемой валюты"""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "Valute": {
                "USD": {"Value": 83.0426}
            }
        }
        mock_get.return_value = mock_response
        
        result = get_currencies(["USD", "JPY"])
        
        self.assertIsNone(result)
        log_output = self.log_capture.getvalue()
        self.assertIn("в словаре курсов валют нет валюты JPY", log_output)


if __name__ == '__main__':
    unittest.main(verbosity=2)