def calcular_peq(Qx, Pvu, Cvu, CFT):
    Ventas = Qx * Pvu
    CVT = Qx * Cvu
    Cmg = Ventas - CVT
    utilidad = Ventas - CVT - CFT

    return {
        "Ventas":  round(Ventas, 2),
        "costo_variable_total": round(CVT, 2),
        "contribucion_marginal": round(Cmg,2),
        "utilidad total": round(utilidad, 2),
    }


