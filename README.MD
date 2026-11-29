# Sistema de Facturación - Tienda Agrícola

Programación Orientada a Objetos — Herencia y Relaciones**

* **Asignatura:** Programación IV
* **Docente:** Alejandro Rodas Vásquez
* **Institución:** Universidad Tecnológica de Pereira

## Autores

* Jonathan David Ochoa Echeverri
* Samuel Parra Murillo

---

## Descripción

Implementación del modelo de dominio y pruebas unitarias para el sistema de facturación de una tienda agrícola. La aplicación aplica principios de modularidad, encapsulamiento, herencia y composición para gestionar el historial de facturas de clientes habituales y la venta de productos agrícolas de control y antibióticos veterinarios.

Todos los atributos definidos en las clases del dominio son obligatorios y se validan tanto en la instanciación como en la modificación mediante propiedades (`@property` y *setters*).

---

## Arquitectura y Estructura del Proyecto

El proyecto separa responsabilidades en dos componentes principales (`modelo` y `test`), haciendo uso de módulos y *namespaces* en Python (`modelo/__init__.py`) y definiendo una única clase por archivo dentro del componente de modelo:

```text
tienda_agricola/
├── README.md
├── modelo/
│   ├── __init__.py
│   ├── producto_control.py
│   ├── control_plagas.py
│   ├── control_fertilizante.py
│   ├── antibiotico.py
│   ├── factura.py
│   └── cliente.py
└── test/
    ├── test_productos.py
    └── test_facturacion.py
```

---

## Modelo de Dominio y Reglas de Negocio

| Clase | Relación / Rol | Atributos Obligatorios y Validaciones |
| :--- | :--- | :--- |
| **`ProductoControl`** | Superclase base | `registro_ica` (texto), `nombre` (texto), `frecuencia_aplicacion` (texto), `valor` (numérico > 0). |
| **`ControlPlagas`** | Hereda de `ProductoControl` | Atributos heredados + `periodo_carencia` (entero >= 0 en días). |
| **`ControlFertilizante`** | Hereda de `ProductoControl` | Atributos heredados + `fecha_ultima_aplicacion` (`datetime.date`). |
| **`Antibiotico`** | Producto veterinario | `nombre` (texto), `dosis` (entre **400 Kg y 600 Kg**), `tipo_animal` (**Bovinos**, **Caprinos** o **Porcinos**), `precio` (numérico > 0). |
| **`Factura`** | Compuesta por productos | `fecha` (`datetime.date`), colecciones de `ProductoControl` y `Antibiotico`, y `valor_total` calculado automáticamente. |
| **`Cliente`** | Asociado (1 a muchos) con `Factura` | `nombre` (texto), `cedula` (texto) e historial de múltiples `Factura` asociadas. |

---

## Diagramas UML

### Diagrama de Clases

```mermaid
classDiagram
    direction LR

    class Cliente {
        -str nombre
        -str cedula
        -List~Factura~ facturas
        +agregar_factura(factura: Factura) void
    }

    class Factura {
        -date fecha
        -float valor_total
        -List~ProductoControl~ productos_control
        -List~Antibiotico~ antibioticos
        +agregar_producto_control(producto: ProductoControl) void
        +agregar_antibiotico(antibiotico: Antibiotico) void
        +calcular_total() float
    }

    class ProductoControl {
        -str registro_ica
        -str nombre
        -str frecuencia_aplicacion
        -float valor
    }

    class ControlPlagas {
        -int periodo_carencia
    }

    class ControlFertilizante {
        -date fecha_ultima_aplicacion
    }

    class Antibiotico {
        -str nombre
        -float dosis
        -str tipo_animal
        -float precio
    }

    Cliente "1" --> "0..*" Factura : historial
    Factura "1" o-- "0..*" ProductoControl : contiene
    Factura "1" o-- "0..*" Antibiotico : contiene
    ProductoControl <|-- ControlPlagas : hereda
    ProductoControl <|-- ControlFertilizante : hereda
```

### Diagrama de Componentes

```mermaid
flowchart LR
    subgraph Proyecto_Tienda_Agricola
        subgraph Test [Componente: Test]
            T1[test_productos.py]
            T2[test_facturacion.py]
        end

        subgraph Modelo [Componente: Modelo]
            M1[cliente.py]
            M2[factura.py]
            M3[producto_control.py]
            M4[control_plagas.py]
            M5[control_fertilizante.py]
            M6[antibiotico.py]
        end
    end

    Test -->|importa y valida| Modelo
```

---

## Ejecución de las Pruebas Unitarias

### Requisitos

* **Python 3.10 o superior**.
* No requiere instalación de librerías externas ni entorno virtual; el proyecto utiliza únicamente módulos de la biblioteca estándar (`unittest`, `datetime`, `pathlib`, `sys`).

### Comandos de ejecución

Desde la carpeta raíz del proyecto (`tienda_agricola`), ejecute:

* **Linux / macOS:**
  ```bash
  python3 -m unittest discover -s test -v
  ```
* **Windows:**
  ```bash
  python -m unittest discover -s test -v
  ```

### Cobertura de pruebas (8 casos)

* **`test/test_productos.py` (5 pruebas):** verifica la herencia en `ControlPlagas` y `ControlFertilizante`, la obligatoriedad y tipos de sus atributos, los valores límite de dosis (400 Kg y 600 Kg) y las restricciones de tipo de animal y precio en `Antibiotico`.
* **`test/test_facturacion.py` (3 pruebas):** verifica la composición de productos en `Factura` con cálculo de `valor_total`, el historial de múltiples facturas por `Cliente` y el control de excepciones (`ValueError` y `TypeError`) ante datos inválidos.