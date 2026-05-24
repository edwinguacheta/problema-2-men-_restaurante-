#edwin hernando guacheta martinez
#curso:fundamentos de programacion
#probelma 2- menu de restaurante
#universidad nacional abierta y a distancia unad


def calcular_precio_final(categoria_producto, precio_base, categoria_objetivo, umbral_precio):
    """
    Módulo (Función) para calcular el precio final de un producto.
    Aplica un 15% de descuento si cumple la categoría objetivo y supera el umbral.
    """
    # Verificamos si cumple AMBAS condiciones de la lógica de negocio (Categoría y Umbral)
    if categoria_producto.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        # Si no cumple las condiciones, se mantiene el precio base
        precio_final = precio_base
        
    return precio_final


def main():
    # 1. Definición de la matriz de datos (Mínimo 6 productos como pide la guía)
    # Formato por fila: [Nombre del Producto, Categoría, Precio Base]
    menu_restaurante = [
        ["Hamburguesa Especial", "Comida Rapida", 25000],
        ["Perro Caliente", "Comida Rapida", 12000],
        ["Pizza Personal", "Comida Rapida", 18000],
        ["Jugo Natural", "Bebidas", 6000],
        ["Cerveza Artesanal", "Bebidas", 11000],
        ["Copa de Helado", "Postres", 9000]
    ]
    
    # 2. Configuración de las variables de la promoción (Lógica de negocio)
    CATEGORIA_PROMO = "Comida Rapida"
    UMBRAL_PRECIO = 15000 # Variable unificada sin errores de digitación
    
    print("==========================================================")
    print(" AUDITORÍA Y APLICACIÓN DE PROMOCIONES ")
    print(f" Promoción para: '{CATEGORIA_PROMO}' con precio mayor a ${UMBRAL_PRECIO}")
    print("==========================================================\n")
    
    # Encabezados de la salida en consola
    print(f"{'Producto':<25} {'Categoría':<18} {'Precio Base':<12} {'Precio Final':<12}")
    print("-" * 70)
    
    # 3. Recorrido de la matriz mediante estructuras repetitivas (Ciclo For)
    for producto in menu_restaurante:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]
        
        # Llamado al módulo/función obligatorio para procesar el precio final
        precio_final = calcular_precio_final(categoria, precio_base, CATEGORIA_PROMO, UMBRAL_PRECIO)
        
        # Mostrar los resultados formateados en columnas limpias
        print(f"{nombre:<25} {categoria:<18} ${precio_base:<11} ${precio_final:<11.0f}")

    print("-" * 70)
    print("Proceso de evaluación finalizado con éxito.")


# Punto de entrada para la ejecución del script estructurado
if __name__ == "__main__":
    main()
