from shapely.geometry import Point,Polygon

def es_convexo(coodenadas):
    poly=Polygon(coodenadas)
    es_convexo = poly.equals(poly.convex_hull)
    return es_convexo

def punto_dentro(poligono,punto):
    punto=Point(punto[0],punto[1])
    return poligono.contains(punto)


def cuadrado():
    cuadrado = [(0, 0), (4, 0), (4, 4), (0, 4)]
    print(f"El poligono cuadrado es convexo: {es_convexo(cuadrado)}")
    poligono = Polygon(cuadrado)
    PD = [(1, 1), (2, 3), (3.5, 0.5)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PD[n])}")
    PF = [(-1, -1), (5, 2), (2, 5)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PF[n])}")
    return 0

def pentagono():
    pentagono = [(2, 0), (3.9, 1.4), (3.2, 3.6), (0.8, 3.6), (0.1, 1.4)]
    print(f"El pentagono  es convexo: {es_convexo(pentagono)}")
    poligono = Polygon(pentagono)
    PD = [(2, 1), (1.5, 2.5), (2.5, 3)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PD[n])}")
    PF = [(0, 0), (4, 4), (2, -1)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono,PF[n])}")
    return 0

def boomerang():
    boomerang = [(0, 0), (4, 0), (1, 1), (0, 4)]
    print(f"El poligono boomerang es convexo  : {es_convexo(boomerang)}")
    poligono = Polygon(boomerang)
    PD = [(0.2, 0.2), (0.5, 2), (2, 0.2)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono,PD[n])}")
    PF = [(2, 2), (4, 4), (-1, 1)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PF[n])}")
    return 0

def estrella():
    estrella = [(2, 5), (3, 3), (5, 2), (3, 1), (2, -1), (1, 1), (-1, 2), (1, 3)]
    print(f"El poligono estrella  es convexo ? : {es_convexo(estrella)}\n")
    poligono = Polygon(estrella)
    PD=[(2, 2), (1.5, 2), (2.5, 2.5)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PD[n])}")
    PF=[(0, 0),(4, 4),(5, 5)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PF[n])}")
    return 0

def main():
    cuadrado()
    pentagono()
    boomerang()
    estrella()
main()