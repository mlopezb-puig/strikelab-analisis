from data import datos_prueba as dp
from library import scoring

for i in range(len(dp.angulos_medidos)):
    print("Puntos del ángulo " + str(dp.angulos_medidos[i]) + "º: " + str(scoring.calcular_puntos_angulo(dp.angulos_medidos[i], dp.angulo_ideal, dp.tolerancia)))


print("La nota total es: " + str(scoring.calcular_nota(dp.angulos_medidos, dp.angulo_ideal, dp.tolerancia, dp.importancias)))