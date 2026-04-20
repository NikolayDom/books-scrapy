import scrapy

class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["http://books.toscrape.com/"]
    
    custom_settings = {
        'ROBOTSTXT_OBEY': False,
        'DOWNLOAD_DELAY': 1,
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }

    def parse(self, response):
        books = response.css("article.product_pod")
        
        for book in books:
            title = book.css("h3 a::attr(title)").get()
            price = book.css("p.price_color::text").get()
            rating = book.css("p.star-rating::attr(class)").get()
            
            yield {
                "title": title,
                "price": price,
                "rating": rating
            }
        
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)