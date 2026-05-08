from playwright.sync_api import sync_playwright

def scrape_films(url):
    url = "https://www.scrapethissite.com/pages/ajax-javascript/"
    
    with sync_playwright() as p:
        # 1. PLAYWRIGHT: El trabajo pesado de red e interacción
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print(f"Navegando a: {url}")
        page.goto(url) 
        
        # Hacemos clic en el año 2015 usando el texto del enlace
        page.click("text=2015")
        
        # ESPERA: Esperamos a que la tabla cargue (importante para el CI)
        page.wait_for_selector(".table")
        
        html = page.content()
        browser.close()
        return html
