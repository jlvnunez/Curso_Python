# Conta do ar-condicionado (exemplo)

def conta_mes(watts, horas, tarifa):
    kwh = watts * horas * 30 / 1000
    return kwh * tarifa

custo = conta_mes(1900, 3, 0.90)
print(f"  R$ {custo:.2f}")

 