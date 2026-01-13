from typing import NamedTuple
from datetime import date, time, datetime
import csv


Vuelo = NamedTuple("Vuelo", [
    ("operador", str),                # Compañía aérea que operaba el vuelo (opcional)
    ("codigo", str),                  # Código de vuelo (opcional)
    ("ruta", str),                    # Ruta del vuelo (opcional)
    ("modelo", str)                   # Modelo de avión que operaba el vuelo (opcional)
])

Desastre = NamedTuple("Desastre", [
    ("fecha", date),                  # Fecha del desastre aéreo
    ("hora", time | None),            # Hora del desastre (opcional)
    ("localizacion", str),            # Localización del desastre
    ("supervivientes", int),          # Supervivientes
    ("fallecidos", int),              # Fallecidos
    ("fallecidos_en_tierra", int),    # Fallecidos en tierra (no eran pasajeros del vuelo)
    ("operacion", str),               # Momento operativo del vuelo cuando ocurrió el desastre
    ("vuelos", list[Vuelo])           # Vuelos implicados en el desastre
])

#Ejercicio 1

def parsea_fecha(fecha:str) -> date:
    return datetime.strptime(fecha, "%d/%m/%Y").date()

def parsea_hora(hora:str) -> time | None:
    res = None
    if len(hora) > 0:
        res = datetime.strptime(hora, "%H:%M").time()
    return res

def parsea_vuelos(operadores:str, codigos:str, rutas:str, modelos:str) -> list[Vuelo]:
    res = []
    operadores = parsea_lista(operadores)
    codigos = parsea_lista(codigos)
    rutas = parsea_lista(rutas)
    modelos = parsea_lista(modelos)
    for operador, codigo, ruta, modelo in zip(operadores, codigos, rutas, modelos):
        res.append(Vuelo(operador, codigo, ruta, modelo))
    return res
    
def parsea_lista(cadena:str) -> list[str]:
    return cadena.split("/")    


def lee_desastres(ruta:str)->list[Desastre]:
    res = []
    with open(ruta, encoding="utf-8") as f:
        lector = csv.reader(f, delimiter=";")
        next(lector)
        for fecha, hora, localizacion, operadores, codigos, rutas, modelos, supervivientes, fallecidos, fallecidos_en_tierra, operacion in lector:
            fecha = parsea_fecha(fecha)
            hora = parsea_hora(hora)
            supervivientes = int(supervivientes)
            fallecidos = int(fallecidos)
            fallecidos_en_tierra = int(fallecidos_en_tierra)
            vuelos = parsea_vuelos(operadores, codigos, rutas, modelos)
            desastre = Desastre(fecha, hora, localizacion, supervivientes, fallecidos, fallecidos_en_tierra, operacion, vuelos)
            res.append(desastre)
    return res  
            

#Ejercicio 2

def desastres_con_fallecidos_en_tierra(desastres: list[Desastre], n: int | None = None) -> list[tuple[str,date,time,int]]:
    filtrados = ((d.localizacion, d.fecha, d.hora, d.fallecidos_en_tierra) for d in desastres if d.fallecidos_en_tierra > 0)
    res = sorted(filtrados, key= lambda x: x[3], reverse=True)
    if n is not None:
        res = res[:n]
    return res














