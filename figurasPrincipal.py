
import pandas as pd

dataFile = pandas.read_csv("Figuras.csv")

print("Procesando figuras... \n")

areas = []
perimetros = []

for index, row in dataFile.iterrows():
	print(f"Fila {index}: FIGURA = {row['FIGURA']}, Medida1 = {row['MEDIDA1']}, MEDIDA2 = {row['MEDIDA2']}")


