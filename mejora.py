"""Propuesta independiente para la unidad 4. No modifica la partida."""
def premio(altura, dorado=True, inicio=170, fin=270):
    return 2 if dorado and inicio <= altura <= fin else 1


if __name__ == "__main__":
    alturas = [169, 170, 270, 271]
    valores = list(map(premio, alturas))
    assert valores == [1, 2, 2, 1]
    assert premio(220, False) == 1
    print(valores)
