from src.pipeline import parser
from src.pipeline import scraper

if __name__ == "__main__":
    # url of the data we need to extract
    url = "https://www.scrapethissite.com/pages/ajax-javascript/"
    html = scraper.scrape_films(url)
    results = parser.parse_html(html)
