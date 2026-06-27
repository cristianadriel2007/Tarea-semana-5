# Sistema de Gestión de Restaurante

## Datos del estudiante

**Nombre:** Cristian Adriel Baño Lanche

---

# Descripción del sistema desarrollado

El presente proyecto consiste en el desarrollo de un sistema básico de gestión para un restaurante utilizando Programación Orientada a Objetos (POO) en Python.

El objetivo principal del sistema es representar algunos elementos de un restaurante mediante clases y objetos, permitiendo registrar productos disponibles y clientes. Para ello se implementaron las clases `Producto` y `Cliente`, además de la clase `Restaurante`, encargada de administrar la información utilizando listas.

Durante el desarrollo del proyecto se aplicaron conceptos fundamentales de la Programación Orientada a Objetos, como clases, objetos, constructores, atributos, métodos, el método especial `__str__()`, importaciones entre módulos y organización modular del código.

La estructura del proyecto facilita la organización, comprensión y mantenimiento del programa, siguiendo buenas prácticas de programación.

---

# Estructura del proyecto

El proyecto está organizado de la siguiente manera:

```text
restaurante_app/

├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py

├── servicios/
│   ├── __init__.py
│   └── restaurante.py

└── main.py
```

---

# Descripción de los archivos

## modelos/producto.py

Contiene la clase `Producto`, encargada de representar los productos disponibles dentro del restaurante.

Esta clase almacena información como:

- Nombre del producto.
- Precio.
- Cantidad disponible.
- Estado de disponibilidad.

---

## modelos/cliente.py

Contiene la clase `Cliente`, encargada de representar a las personas registradas dentro del sistema.

Sus atributos almacenan información como:

- Nombre del cliente.
- Correo electrónico.
- Edad.
- Estado de cliente frecuente.

---

## servicios/restaurante.py

Contiene la clase `Restaurante`, cuya responsabilidad es administrar los productos y clientes registrados.

Para ello utiliza listas donde almacena los objetos creados y métodos que permiten agregarlos y mostrarlos en consola.

---

## main.py

Es el archivo principal del programa.

En este archivo se importan las clases necesarias, se crean los objetos de productos y clientes, se agregan al restaurante y finalmente se muestra la información registrada.

---

# Conceptos de Programación Orientada a Objetos aplicados

Durante el desarrollo del proyecto se utilizaron los siguientes conceptos:

- **Clases:** permiten representar los elementos principales del restaurante.
- **Objetos:** representan las instancias creadas a partir de las clases.
- **Constructor `__init__()`:** inicializa los atributos de cada objeto.
- **Atributos:** almacenan la información propia de cada objeto.
- **Métodos:** permiten realizar acciones sobre los objetos.
- **Método especial `__str__()`:** define cómo se representa un objeto cuando se imprime.
- **Importaciones:** permiten reutilizar clases ubicadas en diferentes archivos.
- **Modularidad:** organiza el proyecto en carpetas y archivos según la responsabilidad de cada clase.

---

# Tipos de datos utilizados

En el proyecto se emplearon los siguientes tipos de datos:

## str

Se utiliza para almacenar información textual como nombres de productos, nombres de clientes y correos electrónicos.

## int

Se utiliza para representar valores enteros como la edad de los clientes y la cantidad disponible de los productos.

## float

Se utiliza para representar valores decimales como el precio de los productos.

## bool

Se utiliza para representar estados lógicos, por ejemplo, si un producto está disponible o si un cliente es frecuente.

## list

Se utiliza para almacenar varios objetos relacionados dentro del sistema, como la lista de productos y la lista de clientes.

---

# Ejemplo de ejecución

Al ejecutar el programa se registran dos productos y dos clientes.

**Productos registrados**

- Hot Dog
- Hamburguesa

**Clientes registrados**

- Cristian
- Doménica

---

# Reflexión

El desarrollo de este proyecto permitió aplicar los conceptos básicos de la Programación Orientada a Objetos mediante una estructura modular y organizada.

El uso de identificadores descriptivos, tipos de datos adecuados y listas facilita la comprensión del código y mejora su organización, permitiendo desarrollar programas más claros, fáciles de mantener y ampliar en el futuro.