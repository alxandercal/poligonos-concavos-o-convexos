from shapely.geometry import Point,Polygon
import matplotlib.pyplot as plt
import os

def es_convexo(coodenadas):
    poly=Polygon(coodenadas)
    es_convexo = poly.equals(poly.convex_hull)
    return es_convexo
def punto_dentro(poligono,punto):
    punto=Point(punto[0],punto[1])
    return poligono.contains(punto)
def cuadrado():
    vertices = [(0, 0), (4, 0), (4, 4), (0, 4)]
    print(f"El poligono cuadrado es convexo: {es_convexo(vertices)}")
    poligono = Polygon(vertices)
    PD = [(1, 1), (2, 3), (3.5, 0.5)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PD[n])}")
    PF = [(-1, -1), (5, 2), (2, 5)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PF[n])}")
    graficar_poligono_y_puntos(vertices, PD, PF,"cuadrado-convexo")
    return 0
def pentagono():
    os.system('cls')
    vertices = [(2, 0), (3.9, 1.4), (3.2, 3.6), (0.8, 3.6), (0.1, 1.4)]
    print(f"El pentagono  es convexo: {es_convexo(vertices)}")
    poligono = Polygon(vertices)
    PD = [(2, 1), (1.5, 2.5), (2.5, 3)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PD[n])}")
    PF = [(0, 0), (4, 4), (2, -1)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono,PF[n])}")
    graficar_poligono_y_puntos(vertices, PD, PF,"pentagono-convexo")
    return 0
def boomerang():
    os.system('cls')
    vertices = [(0, 0), (4, 0), (1, 1), (0, 4)]
    print(f"El poligono boomerang es convexo  : {es_convexo(vertices)}")
    poligono = Polygon(vertices)
    PD = [(0.2, 0.2), (0.5, 2), (2, 0.2)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono,PD[n])}")
    PF = [(2, 2), (4, 4), (-1, 1)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PF[n])}")
    graficar_poligono_y_puntos(vertices, PD, PF,"boomerang-no convexo")
    return 0
def estrella():
    os.system('cls')
    vertices = [(2, 5), (3, 3), (5, 2), (3, 1), (2, -1), (1, 1), (-1, 2), (1, 3)]
    print(f"El poligono estrella  es convexo ? : {es_convexo(vertices)}\n")
    poligono = Polygon(vertices)
    PD=[(2, 2), (1.5, 2), (2.5, 2.5)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PD[n])}")
    PF=[(0, 0),(4, 4),(5, 5)]
    for n in range(3):
        print(f"El punto #{n + 1} esta dentro? {punto_dentro(poligono, PF[n])}")
    graficar_poligono_y_puntos(vertices, PD, PF,"estrella-No convexo")
    return 0
def graficar_poligono_y_puntos(vertices, puntos_dentro, puntos_fuera, titulo="Polígono"):
    # 1. Preparar los datos del polígono (cerrar el ciclo)
    # Copiamos la lista para no modificar la original y añadimos el primer punto al final
    coords_poligono = vertices + [vertices[0]]
    x_pol, y_pol = zip(*coords_poligono)

    plt.figure(figsize=(8, 6))

    # 2. Dibujar el área y el borde del polígono
    plt.fill(x_pol, y_pol, alpha=0.2, color='skyblue', label='Área del polígono')
    plt.plot(x_pol, y_pol, color='blue', linewidth=2, marker='o', markersize=4)

    # 3. Graficar puntos dentro (Verde)
    if puntos_dentro:
        x_in, y_in = zip(*puntos_dentro)
        plt.scatter(x_in, y_in, color='green', s=100, label='Puntos Dentro', zorder=5, marker='v')

    # 4. Graficar puntos fuera (Rojo)
    if puntos_fuera:
        x_out, y_out = zip(*puntos_fuera)
        plt.scatter(x_out, y_out, color='red', s=100, label='Puntos Fuera', zorder=5, marker='x')

    # Configuración de la gráfica
    plt.axhline(0, color='black', linewidth=0.5, alpha=0.5)
    plt.axvline(0, color='black', linewidth=0.5, alpha=0.5)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.title(titulo)
    plt.legend()
    plt.show()

def main():
    cuadrado()
    pentagono()
    boomerang()
    estrella()
main()