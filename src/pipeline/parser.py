from selectolax.parser import HTMLParser
from .models import Movie

def parse_html(html_object):
# 2. SELECTOLAX: Extracción quirúrgica a alta velocidad
    tree = HTMLParser(html_object)
    
    # Buscamos todas las filas de películas
    films = tree.css(".film")
    
    print(f"Se encontraron {len(films)} películas.")
    
    data = []

    for film in films:
        title = film.css_first(".film-title").text(strip=True)
        awards = int(film.css_first(".film-awards").text(strip=True))
        movie = Movie(title, awards)
        data.append(movie)
    return data
