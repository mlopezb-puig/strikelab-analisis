from data import datos_prueba as dp
from library.calcular_puntos_angulo import calcular_puntos_angulo
from library.calcular_nota import calcular_nota
import json

with open("data/ranges.json", encoding="utf-8") as archivo:
    rangos = json.load(archivo)

puntos_lista = []
importancias_lista = []

for item in rangos:
    nombre = item["nombre"]
    ideal = item["ideal"]
    tolerancia = item["tolerancia"]
    valor_medido = dp.angulos_medidos[nombre]

    puntos = calcular_puntos_angulo(valor_medido, ideal, tolerancia)
    print(f"Puntos del ángulo {nombre}: {valor_medido}º -> {puntos}")
    
    puntos_lista.append(puntos)
    importancias_lista.append(item["importancia"])

nota_total = calcular_nota(puntos_lista, importancias_lista)
print(f"La nota total es: {nota_total}")