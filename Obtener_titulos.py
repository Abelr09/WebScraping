from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


#Configurar navegador
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()
    )
)
#Abrir sitio web
driver.get("https://quotes.toscrape.com")

#Obtener citas
quotes = driver.find_elements(
    By.CLASS_NAME, "text"
)
print("Citas obtenidas:\n")

for quote in quotes:
    print(quote.text)

print("\nObteniendo autores de las citas:\n")
#Obtener autores de las citas
authors = driver.find_elements(
    By.CLASS_NAME, "author"
)
for author in authors:
    print(author.text)

print("\nObteniendo etiquetas de las citas:\n")
#Obtener etiquetas de las citas
tags = driver.find_elements(
    By.CLASS_NAME, "tag"
)
for tag in tags:
    print(tag.text)

print("\nObteniendo cantidad de citas, autores y etiquetas:\n")

#Obtener cantidad de citas, autores y etiquetas
num_quotes = len(quotes)
num_authors = len(authors)
num_tags = len(tags)

print(f"Cantidad de citas: {num_quotes}")
print(f"Cantidad de autores: {num_authors}")
print(f"Cantidad de etiquetas: {num_tags}")

#Cerrar navegador
driver.quit()
