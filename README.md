# Tarea Semana 3 - Programacion Tradicional vs POO

Estudiante: Hamilton Romero Novoa

En esta tarea hice dos programas en Python que resuelven lo mismo pero de dos maneras distintas. Los dos registran y muestran los datos de una mascota (nombre, especie y edad) y la idea era comparar como cambia el codigo entre la programacion tradicional y la orientada a objetos.

## Lo que hice en cada programa

En la carpeta `programacion_tradicional` esta el archivo `tradicional.py`. Ahi resolvi todo con funciones y variables nomas, sin usar clases. Los datos se piden por teclado y despues se muestran ordenados.

En la carpeta `programacion_poo` separe el programa en dos archivos. En `mascota.py` cree la clase Mascota con sus atributos y los metodos para mostrar la informacion y para hacer el sonido. En `main.py` creo dos mascotas y uso esos metodos para mostrar sus datos.

## Estructura del proyecto

```
programacion_tradicional/
    tradicional.py
programacion_poo/
    main.py
    mascota.py
README.md
```

## Lo que note (reflexion)

Haciendo las dos versiones me di cuenta de que en la forma tradicional todo queda mas suelto, las funciones por un lado y los datos por otro, entonces si quisiera manejar varias mascotas se me haria mas enredado.

Con la POO se siente mas ordenado porque la clase junta los datos y lo que la mascota puede hacer en un solo lugar. Para agregar otra mascota solo creo otro objeto y ya. A mi parecer la POO termina siendo mas comoda cuando el programa empieza a crecer.
