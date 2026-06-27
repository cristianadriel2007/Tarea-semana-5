from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():

    # Importación de clases desde otros módulos
    # para reutilizar código organizado

    # CREACIÓN DE OBJETOS PRODUCTO

    producto1 = Producto(
        "Hot Dog",
        3.00,
        4,
        True
    )

    producto2 = Producto(
        "Hamburguesa",
        2.50,
        5,
        True
    )


    # CREACIÓN DE OBJETOS CLIENTE

    cliente1 = Cliente(
        "Cristian",
        "cristian@email.com",
        16,
        True
    )

    cliente2 = Cliente(
        "Doménica",
        "domenica@email.com",
        22,
        False
    )


    # Creación de un objeto Restaurante

    restaurante = Restaurante()


    # Registro de objetos en las listas
    # del restaurante

    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)

    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)


    # Visualización de la información
    # almacenada en las listas

    print("=== PRODUCTOS REGISTRADOS ===")
    restaurante.mostrar_productos()

    print("\n=== CLIENTES REGISTRADOS ===")
    restaurante.mostrar_clientes()


# Punto de inicio del programa

if __name__ == "__main__":
    main()