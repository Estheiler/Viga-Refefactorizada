# Análisis de Vigas por el Método de los Elementos Finitos

Aplicación de Patrones de Diseño (Singleton y Factory Method)

## Descripción General

Este proyecto corresponde a la aplicación práctica de patrones de diseño de software dentro de un sistema real de ingeniería.
El propósito fue refactorizar un programa existente que realiza el análisis estructural de vigas mediante el método de los elementos finitos (MEF), un procedimiento matemático que permite determinar cómo una estructura se deforma y distribuye esfuerzos cuando se le aplican cargas o fuerzas.

Aunque el contexto es de ingeniería civil, el enfoque principal del proyecto es de desarrollo de software: se buscó mejorar la arquitectura del programa aplicando buenas prácticas de diseño orientado a objetos y patrones de diseño.

De forma sencilla, el programa:

                                Recibe datos de entrada (propiedades del material, longitudes, apoyos y cargas).
                                Calcula la respuesta de la viga (desplazamientos, reacciones, cortantes, momentos, deflexiones).
                                Genera resultados numéricos y gráficos que permiten visualizar el comportamiento de la estructura.

Antes de la refactorización, todo el código estaba en un solo archivo extenso, con cálculos, datos y visualización mezclados.
El nuevo diseño implementa los patrones Singleton y Factory Method para modularizar el sistema, hacerlo más comprensible, mantenible y escalable, y cumplir con los principios del diseño limpio (Clean Code) y la programación orientada a objetos.

En resumen, este proyecto transforma un código lineal en un software bien estructurado, demostrando cómo los patrones de diseño aportan claridad y robustez incluso en programas de análisis numérico.

## Tecnologías utilizadas

Lenguaje: Python 3.10+
Librerías:
            numpy → operaciones matriciales
            matplotlib → visualización de resultados
            math → operaciones matemáticas básicas

## Arquitectura del Sistema

El sistema fue diseñado siguiendo principios de modularidad y bajo acoplamiento, separando la lógica en módulos específicos.

viga_fem/
│
├── core/
│   ├── config.py             # Singleton: Configuración global de entrada
│   └── element_factory.py    # Factory Method: Creación de elementos estructurales
│
├── models/
│   ├── element.py            # Clase base de elemento
│   └── beam_element.py       # Implementación de viga Euler-Bernoulli
│
├── modules/
│   ├── assembler.py          # Ensamblaje de la matriz de rigidez global
│   ├── loads.py              # Construcción de vectores de carga
│   ├── solver.py             # Aplicación de CC y resolución de desplazamientos y reacciones
│   ├── postprocess.py        # Cálculo de resultados por tramo (V, M, D)
│   └── plotter.py            # Generación de diagramas gráficos
│
└── main.py                   # Punto de entrada principal del programa


## Introducción de Datos

Los datos de entrada del análisis (propiedades, cargas y apoyos) se definen y centralizan en el archivo
core/config.py, dentro de la clase Config, que aplica el patrón Singleton.


## Patrones de Diseño Aplicados

### Singleton (core/config.py)

Centraliza toda la configuración del análisis (E, I, L, cargas, apoyos, etc.) en una sola instancia accesible globalmente.
Esto garantiza la coherencia de los datos y elimina la duplicidad de variables en distintos módulos.

Ventajas:

            Simplifica la gestión de la información.
            Permite modificar parámetros sin tocar la lógica del programa.
            Mejora la escalabilidad y mantenimiento del código.


### Factory Method (core/element_factory.py)

Encapsula la creación de los objetos BeamElement, que representan los tramos de la viga.
Cada elemento se genera con sus propiedades (E, I, L) de forma automática, desacoplando la construcción de la lógica del programa principal.

Ventajas:
            Separa la creación de objetos de su uso.
            Permite incorporar fácilmente nuevos tipos de elementos estructurales.
            Aumenta la reutilización y claridad del código.