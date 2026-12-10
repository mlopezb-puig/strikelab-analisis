from data import datos_prueba as dp
from library import scoring
import json

with open("data/ranges.json", encoding="utf-8") as archivo:
    rangos = json.load(archivo)

puntos_lista = []
importancias_lista = []

for item in rangos:
    nombre = item["nombre"]
    valor_medido = dp.angulos_medidos[nombre]

    puntos = scoring.calcular_puntos_angulo(valor_medido, item["ideal"], item["tolerancia"])
    print(f"Puntos del ángulo {nombre}: {valor_medido}º -> {puntos}")
    
    puntos_lista.append(puntos)
    importancias_lista.append(item["importancia"])

nota_total = scoring.calcular_nota(puntos_lista, importancias_lista)
print(f"La nota total es: {nota_total}")