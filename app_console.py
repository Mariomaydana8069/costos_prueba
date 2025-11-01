# importar la funcion que hace los calculos
from calcular_peq import calcular_peq

# función auxiliar p leer numeros
def leer_float(msg):
    while True:
        try: return float(input(msg).replace(",", "."))
        except ValueError: print("⚠️ Número inválido. Probá de nuevo.")

# pedir los parametros al usuario
print("== Parámetros ==")
CFT = leer_float("Costo fijo total (CFT): ")
Qx  = leer_float("Cantidad a vender (Qx): ")
Cvu = leer_float("Costo variable unitario (Cvu): ")
Pvu = leer_float("Precio de venta unitario (Pvu): ")

# ejecutar el calculo base y lo vamos a mostrar
res = calcular_peq(Qx, Pvu, Cvu, CFT)
print("\n== Resultados ==")
for k, v in res.items():
    print(f"{k:25}: {v:,.2f}")

# ofrecer un escenario alternativo Ej bajar el precio
usar_alt = input("\n¿Comparar con otro Pvu? (s/n): ").strip().lower() == "s"

# si el usuario quiere comparar, pedir el nuevo precio y comparar
if usar_alt:
    Pvu2 = leer_float("Pvu alternativo: ")
    res2 = calcular_peq(Qx, Pvu2, Cvu, CFT)
    print("\n== Comparación ==")
    for k in res:
        print(f"{k:25}: base={res[k]:,.2f} | alt={res2[k]:,.2f}")





