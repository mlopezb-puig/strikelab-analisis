import numpy as np 
import mediapipe as mp 
import cv2 

print("{0} pueden ser {1}".format("strings", "interpolados"))





"""
El Reto: "Simulador de Evaluación de Postura"

Crea un archivo llamado test_sintaxis.py y escribe un programa que haga lo siguiente:
1. Crea una lista llamada angulos_medidos con estos valores simulados de un brazo: [85, 92, 140, 178, 45].
2. Define una función llamada calcular_nota(angulo_real, angulo_ideal, tolerancia) que aplique la fórmula de tu enunciado:
\(\text{nota}=100\times \left(1-\frac{\text{desviación}}{\text{tolerancia}}\right)\)
	• Pista 1: La desviación es la diferencia absoluta entre el ángulo real y el ideal (usa la función nativa abs(a - b)).
	• Pista 2: Si la nota sale negativa (porque se pasa mucho de la tolerancia), haz que la función devuelva 0.
3. Recorre la lista con un bucle for, llama a tu función para cada ángulo (usando como ideal 90 grados y tolerancia 30 grados) e imprime un mensaje claro por consola.

Resultado esperado en tu terminal:

text
Ángulo: 85° -> Nota: 83.33
Ángulo: 92° -> Nota: 93.33
Ángulo: 140° -> Nota: 0
Ángulo: 178° -> Nota: 0
Ángulo: 45° -> Nota: 0
"""
