from mayday import *

def separar_resultados(iterable):
    for e in iterable:
        print(f"\t{e}")

def test_lee_desastres(ruta:str)->None:
    print(f"Mostrando el test de lee_desastres con {len(desastres)} registros leídos:")
    print("Mostrando los 2 primeros:")
    separar_resultados(desastres[:2])
    print("Mostrando los 2 ultimos:")
    separar_resultados(desastres[-2:])

def test_desastres_con_fallecidos_en_tierra(desastres: list[Desastre], n: int | None = None) -> None:
    print("Test desastres_con_fallecidos_en_tierra ================================================== ")
    print(f"Los {n} desastres con más fallecidos en tierra son:")
    separar_resultados(desastres_con_fallecidos_en_tierra(desastres, n))



if __name__ == "__main__":
    ruta = "data\Mayday.csv"
    desastres = lee_desastres(ruta)

    #test_lee_desastres(ruta)

    #test_desastres_con_fallecidos_en_tierra(desastres, 5)


