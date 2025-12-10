import requests
from bs4 import BeautifulSoup

line = "-"*70
contador = 0
url = 'https://www.python.org/downloads/'
respuesta = requests.get(url, timeout=10)

versiones_lista = []
fechas_lista = []
links_lista = []
notas_lista = []

arbol = BeautifulSoup(respuesta.text, "html.parser")

General = arbol.find_all("ol", class_="list-row-container menu")

for versiones_lines in General:
    version_line = versiones_lines.find_all("span", class_="release-number")
    for version in version_line:
        versiones_lista.append(version.text)
for fechas_lines in General:
    fecha_line = fechas_lines.find_all("span", class_="release-date")
    for fecha in fecha_line:
        fechas_lista.append(fecha.text)
for links_lines in General:
    links_line = links_lines.find_all("span", class_="release-download")
    for links in links_line:
        link = links.find("a")["href"]
        links_lista.append("https://www.python.org"+link)
for notas_lines in General:
    notas_line = notas_lines.find_all("span", class_="release-enhancements")
    for notas in notas_line:
        nota = notas.find("a")["href"]
        notas_lista.append(nota)
    
for _ in range(len(versiones_lista)):
    print(f"{line}\nVersion: {versiones_lista[contador]}\nFecha: {fechas_lista[contador]}\nLink: {links_lista[contador]}\nNotas: {notas_lista[contador]}\n")
    contador += 1