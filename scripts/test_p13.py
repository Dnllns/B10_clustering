from scripts.p13_duplicar_base import prediccion


def test_base_10_excluye_3_6_9():
    p = prediccion(10)
    assert p["excluidos"] == [3, 6, 9] and p["periodo"] == 6 and p["preperiodo"] == 0


def test_base_12_recorre_todos_salvo_m():
    p = prediccion(12)
    assert p["excluidos"] == [11] and p["periodo"] == 10 and p["recorre_todos"]


def test_potencia_de_dos():
    p = prediccion(17)  # m = 16
    assert p == {
        "preperiodo": 4,
        "periodo": 1,
        "visitados": [1, 2, 4, 8, 16],
        "excluidos": [3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15],
        "recorre_todos": False,
    }
