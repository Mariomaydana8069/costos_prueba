# --- Datos ---
capital = 1000
tasa_nominal_anual = 0.24   # 24% anual
cap = 30                    # capitaliza cada 30 días
p = 365                     # periodo base (año)
tiempo = 32                 # duración de la operación en días

# --- Cálculos ---
m = p / cap                 # cantidad de capitalizaciones al año
t = tiempo / p              # tiempo en años
monto = capital * ((1 + tasa_nominal_anual / m) ** (m*tiempo/cap))

print(round(monto, 2))