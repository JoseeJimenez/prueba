import scrapy


class PeterSpider(scrapy.Spider):
    name = "peter"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com"]
    #Tal con pascuales
    def parse(self, response):
      #Error  
