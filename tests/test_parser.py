import unittest
import os
from unittest.mock import patch
from src.parser import ForumParser
from src.database import DatabaseRepository


class TestForumParser(unittest.TestCase):
    def setUp(self):
        self.parser = ForumParser()
        self.db = DatabaseRepository(":memory:")

        # Путь к сохраненному HTML
        fixture_path = os.path.join(os.path.dirname(__file__), 'fixtures', 'sample_page.html')
        with open(fixture_path, 'r', encoding='utf-8') as f:
            self.html_content = f.read()

    def test_parse_html_success(self):
        data = self.parser._parse_html(self.html_content)
        self.assertEqual(len(data), 2)  # В фикстуре 2 цитаты

        self.assertEqual(data[0]['id'], 1)
        self.assertEqual(data[0]['name'], "Albert Einstein")
        self.assertIn("The world as we have created it", data[0]['message'])

        self.assertEqual(data[1]['id'], 2)
        self.assertEqual(data[1]['name'], "J.K. Rowling")

    def test_save_to_db(self):
        data = self.parser._parse_html(self.html_content)
        saved = self.parser.save_to_db(data, self.db)

        self.assertEqual(saved, 2)
        self.assertIsNotNone(self.db.get_by_id(1))
        self.assertEqual(self.db.get_by_id(2)['name'], "J.K. Rowling")

    # ТЕСТ СЕТИ (Имитируем ответ сайта через Mock)
    @patch('src.parser.requests.get')
    def test_parse_page_real_url_mock(self, mock_get):
        mock_get.return_value.text = self.html_content
        mock_get.return_value.status_code = 200

        data = self.parser.parse_page("https://quotes.toscrape.com/")

        self.assertEqual(len(data), 2)
        mock_get.assert_called_once()  # Проверяем, что запрос был вызван