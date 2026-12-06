import requests
from bs4 import BeautifulSoup


class ForumParser:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

    def parse_page(self, url: str) -> list:
        """РЕАЛЬНЫЙ парсинг сайта по ссылке"""
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return self._parse_html(response.text)

    def _parse_html(self, html_content: str) -> list:
        """Внутренний метод (используется для тестов с фикстурой)"""
        soup = BeautifulSoup(html_content, 'lxml')
        parsed_data = []

        # Ищем блоки с цитатами
        for index, post in enumerate(soup.find_all('div', class_='quote'), start=1):
            # ID генерируем по порядку, так как на сайте его нет
            comment_id = index

            # Автор
            author_tag = post.find('small', class_='author')
            username = author_tag.text.strip() if author_tag else "Unknown"

            # Текст сообщения (сохраняем HTML-теги, например <i>)
            message_tag = post.find('span', class_='text')
            message = str(message_tag) if message_tag else ""

            parsed_data.append({
                'id': comment_id,
                'name': username,
                'message': message
            })

        return parsed_data

    def save_to_db(self, parsed_data: list, repository) -> int:
        saved_count = 0
        for item in parsed_data:
            if repository.add(item['id'], item['name'], item['message']):
                saved_count += 1
        return saved_count