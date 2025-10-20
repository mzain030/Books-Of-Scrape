import scrapy

class BooksSpider(scrapy.Spider):
    name = "books"
    start_urls = ["https://books.toscrape.com/catalogue/category/books_1/index.html"]

    def parse(self, response):
        book_links = response.css('article.product_pod h3 a::attr(href)').getall()

        for book in book_links:
            url = response.urljoin(book)
            yield scrapy.Request(url=url, callback=self.parse_product)

    def parse_product(self, response):
        yield {
            "title": response.css('article.product_page h1::text').get(),
            "img_url": response.urljoin(response.css('div#product_gallery img::attr(src)').get()),
            "price": response.css('p.price_color::text').get(),
           "availability": response.css('p.instock.availability::text')[1].get().strip(),
            "description": response.css('div#product_description + p::text').get(),

            "UPC": response.css('table.table-striped tr:nth-child(1) td::text').get(),
            "Product Type": response.css('table.table-striped tr:nth-child(2) td::text').get(),
            "Price (excl. tax)": response.css('table.table-striped tr:nth-child(3) td::text').get(),
            "Price (incl. tax)": response.css('table.table-striped tr:nth-child(4) td::text').get(),
            "Tax": response.css('table.table-striped tr:nth-child(5) td::text').get(),
            "Availability (table)": response.css('table.table-striped tr:nth-child(6) td::text').get(),
            "Number of Reviews": response.css('table.table-striped tr:nth-child(7) td::text').get(),
        }
