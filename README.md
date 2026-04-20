# Books Scraper (Scrapy)

Парсер каталога книг с сайта [books.toscrape.com](http://books.toscrape.com/) на фреймворке **Scrapy**.

## 🚀 Что умеет
- Обходит все страницы каталога (пагинация)
- Собирает: название, цену, рейтинг
- Сохраняет результат в JSON или CSV

## 📦 Установка и запуск

1. Установите зависимости:
   ```bash
   pip install scrapy

2. Клонируйте репозиторий:
    ```bash
    git clone https://github.com/NikolayDom/books-scrapy.git
    cd books-scrapy
 
3. Запустите паука:
    ```bash
    scrapy crawl books -O books.csv