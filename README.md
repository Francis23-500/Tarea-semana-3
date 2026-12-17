# Tarea Semana 3 - Comparacion entre Programacion Tradicional y Programacion Orientada a Objetos

**Estudiante:** Hamilton Romero Novoa

## Descripcion de los programas

En esta tarea se desarrollaron dos programas en Python que resuelven el mismo problema: registrar y mostrar la informacion basica de una mascota (nombre, especie y edad).

- **Programacion tradicional:** se encuentra en la carpeta `programacion_tradicional`. El archivo `tradicional.py` resuelve el problema usando solo variables y funciones. Los datos se piden por teclado y se muestran de forma organizada. No se usan clases ni objetos.

- **Programacion orientada a objetos:** se encuentra en la carpeta `programacion_poo`. El programa esta separado en dos archivos. El archivo `mascota.py` tiene la clase `Mascota` con sus atributos y los metodos `mostrar_informacion()` y `hacer_sonido()`. El archivo `main.py` crea dos objetos de la clase y ejecuta sus metodos.

## Estructura del proyecto

```
programacion_tradicional/
    tradicional.py
programacion_poo/
    main.py
    mascota.py
README.md
```

## Reflexion sobre las diferencias

En la programacion tradicional la informacion y las acciones estan sueltas en variables y funciones, entonces si quiero manejar varias mascotas el codigo se vuelve mas repetido y mas dificil de ordenar.

En la programacion orientada a objetos la clase `Mascota` junta los datos y los metodos en un solo lugar, asi que crear una mascota nueva es solo crear un objeto. Esto hace que el programa sea mas ordenado, mas facil de reutilizar y mas facil de ampliar si quiero agregar mas mascotas o mas acciones.
