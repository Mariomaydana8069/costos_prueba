def saludar(nombre):
    print(f"hola {nombre} como estas?")

saludar("Andrea")

def sumar(a, b):
    resultado = a + b
    return resultado

print(sumar(5, 4))

def calcular_precio(CFT, Cvu, Qx, m):
    # 1-precio de venta unitario
    Pvu = (CFT + Qx * Cvu) / (Qx * (1 - m))

    # 2-tasa de interes sobre ventas
    d = 1 - (Cvu/Pvu) 
    
    # 3-tasa de interes vencida
    i = d / (1 - d)

    # 3-redondear el resultado
    return {
        "Precio de venta unitario": round(Pvu, 2),
        "Tasa sobre ventas (d)": round(d, 5),
        "Tasa vencida (i)": round(i, 5)
    }

# --- Ejemplo con los datos del Excel ---
CFT = 4000000
Cvu = 11000
Qx = 700
m = 0.18

resultado = calcular_precio(CFT, Cvu, Qx, m)

# Mostrar resultados formateados
for k,v in resultado.items():
    print(f"(k):(v)")
print(resultado)