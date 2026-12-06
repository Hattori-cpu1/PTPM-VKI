from src.parser import ForumParser
from src.database import DatabaseRepository

if __name__ == "__main__":
    print("Парсим реальный сайт: https://quotes.toscrape.com/")
    parser = ForumParser()
    db = DatabaseRepository("demo.db")  # Сохранит в файл

    data = parser.parse_page("https://quotes.toscrape.com/")
    print(f"Найдено цитат: {len(data)}")
    print(f"Первая цитата:\nАвтор: {data[0]['name']}\nТекст: {data[0]['message']}\n")

    parser.save_to_db(data, db)
    print("Данные сохранены в БД demo.db!")