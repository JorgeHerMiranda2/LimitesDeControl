import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("Dataset_Ejercicio_Límites_de_Control.xlsx")

#eliminar datos nulos
df = df.dropna(subset=["Monthly Wage"])
salarios = df["Monthly Wage"]

#dividirs en 4 cuartiles
Q0 = salarios.min()
Q1 = salarios.quantile(0.25)
Q2 = salarios.quantile(0.50)
Q3 = salarios.quantile(0.75)
Q4 = salarios.max()
n  = len(salarios)

#ordenar los datos de menoa a mas
df_sorted = df.sort_values("Monthly Wage").reset_index(drop=True)
df_sorted.index = df_sorted.index + 1  


print(f"Total de elementos: {n}    Por cuartil: {n//4}")
print(f"Cuartil 1: {Q0:,.2f}    {Q1:,.2f}")
print(f"Cuartil 2: {Q1:,.2f}    {Q2:,.2f}")
print(f"Cuartil 3: {Q2:,.2f}    {Q3:,.2f}")
print(f"Cuartil 4: {Q3:,.2f}    {Q4:,.2f}")

#calculo de media, varianza, desviacion
media    = salarios.mean()
varianza = salarios.var()
desviacion      = salarios.std()

print(f"Media:               {media:,.4f}")
print(f"Varianza:            {varianza:,.4f}")
print(f"Desviacion estandar: {desviacion:,.4f}")

#que estado esta mas cerca a la media 
df["diff"] = abs(df["Monthly Wage"] - media)
idx = df["diff"].idxmin()
estado_cercano  = df.loc[idx, "State"]
salario_cercano = df.loc[idx, "Monthly Wage"]

print(f"\nEstado mas cercano a la media: {estado_cercano}")
print(f"Su salario: {salario_cercano:,.4f}    Media: {media:,.4f}")

print("\n--- Limites de Control ---")

#definir limites de control ("tipica, advertencia  y outlier")
for k in [1, 2, 3]:
    lcs = media + k * desviacion
    lci = media - k * desviacion
    
    print(f"\n{k} Desviacion estandar:")
    print(f"Limite Superior: {lcs:,.2f}")
    print(f"Limite Inferior: {lci:,.2f}")

lcs_3 = media + 3 * desviacion
lci_3 = media - 3 * desviacion

plt.figure(figsize=(8,6))

plt.boxplot(salarios, vert=True)

# Media de grafico de cajas
plt.axhline(media, linestyle="--", label=f"Media = {media:,.0f}")

# Limites de grafico de cajas 
plt.axhline(lcs_3, linestyle="--", label=f"+3(desviacion estandar) = {lcs_3:,.0f}")
plt.axhline(lci_3, linestyle="--", label=f"-3(desviacion estandar) = {lci_3:,.0f}")

plt.title("Grafica de Control (Boxplot)")
plt.ylabel("Salario Mensual")
plt.legend()

plt.show()

plt.hist(salarios, bins=10,)
plt.axvline(Q1, color="orange", linestyle="--", label=f"Q1 = {Q1:,.0f}")
plt.axvline(Q2, color="green",  linestyle="--", label=f"Q2 = {Q2:,.0f}")
plt.axvline(Q3, color="red",    linestyle="--", label=f"Q3 = {Q3:,.0f}")
plt.title("Histograma de Salarios")
plt.xlabel("Salario Mensual")
plt.ylabel("Frecuencia")
plt.legend()
plt.show()

