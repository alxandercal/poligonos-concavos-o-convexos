from shapely.geometry import Polygon

def es_convexo(coodenadas):
    poly=Polygon(coodenadas)
    es_convexo = poly.equals(poly.convex_hull)
    return es_convexo

def main():
    cuadrado = [(0, 0), (4, 0), (4, 4), (0, 4)]
    print(f"El poligono {cuadrado} es convexo si dice true : {es_convexo(cuadrado)}")
    pentagono = [(2, 0), (3.9, 1.4), (3.2, 3.6), (0.8, 3.6), (0.1, 1.4)]
    print(f"El pentagono {pentagono} es convexo si dice true : {es_convexo(pentagono)}")

    # poligonos no convexos
    boomerang = [(0, 0), (4, 0), (1, 1), (0, 4)]
    print(f"El poligono {boomerang} es convexo si dice true : {es_convexo(boomerang)}")
    estrella = [(2, 5), (3, 3), (5, 2), (3, 1), (2, -1), (1, 1), (-1, 2), (1, 3)]
    print(f"El poligono {estrella} es convexo si dice true : {es_convexo(estrella)}\n")



main()