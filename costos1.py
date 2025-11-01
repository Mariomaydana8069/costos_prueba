from calcular_peq import calcular_peq

# formula basica de costos

capital = 1000
tasa_de_rendimiento = 0.02  # tasa que capitaliza mensualmente
cap = 180                    #  cada cuanto capitaliza la tasa
p = 365                     #   periodo de la tasa
m = p/cap                   #    cantidad de veces que en el año capitaliza la tasa
tiempo = 70                 #    duración de la operación en dias 
n = m * tiempo/p            # cuanto vale n en funcion de la capitalizacion  de la tasa

interes = capital * tasa_de_rendimiento * n
monto = capital + interes

print(f"Interés: {round(interes,2)}")
print(f"Monto total: {round(monto,2)}")

# ejemplo de uso de otro modulo calcular peq
CFT = 6000000
Qx = 700
Pvu = 20383.28
Cvu = 11000

resultado = calcular_peq(Qx,Pvu,Cvu,CFT)

print("\n--- Resultados de análisis económico ---")
for k,v in resultado.items():
    print(f"{k}: {v:,.2f}")

print(resultado) 
