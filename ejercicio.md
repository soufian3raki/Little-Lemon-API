# Tareas calificables por los compañeros: Proyecto Little Lemon API

Al trabajar a través de las lecciones de este curso, usted ha aprendido las habilidades y conocimientos necesarios para desarrollar API back-end para el proyecto Little Lemon. Se le proporcionaron fragmentos de código y su tarea consistió en utilizarlos, más algo de su propio código, para completar un proyecto de API para el restaurante Little Lemon.

Ahora participará en un ejercicio de revisión por pares en el que enviará sus API completadas para que dos de sus compañeros las revisen. También deberá revisar los proyectos de dos de sus compañeros.

Los criterios detallados se tratan en el resumen de criterios de calificación que figura a continuación.

## Descripcíon general de los criterios de calificación

Cuando envíe su tarea, otros alumnos del curso revisarán y calificarán su trabajo. Estos son los criterios que utilizarán para evaluar sus API.

En este proyecto, sus API deben hacer posible que sus usuarios finales realicen determinadas tareas y su revisor buscará las siguientes funcionalidades.

1.	El administrador puede asignar usuarios al grupo de gestores

2.	El administrador puede acceder al grupo de gestores con un token de administrador

3.	El admin puede añadir elementos de menú 

4.	El admin puede añadir categorías

5.	Los gestores pueden iniciar sesión 

6.	Los gestores pueden actualizar el artículo del día

7.	Los gestores pueden asignar usuarios al equipo de reparto

8.	Los gestores pueden asignar pedidos a los repartidores

9.	Los repartidores pueden acceder a los pedidos que se les han asignado

10.	El personal de reparto puede actualizar un pedido como entregado

11.	Los clientes pueden registrarse

12.	Los clientes pueden iniciar sesión con su nombre de usuario y contraseña y obtener tokens de acceso

13.	Los clientes pueden navegar por todas las categorías 

14.	Los clientes pueden examinar todos los elementos del menú a la vez

15.	Los clientes pueden examinar los elementos del menú por categoría

16.	Los clientes pueden paginar los elementos del menú

17.	Los clientes pueden ordenar los artículos del menú por precio

18.	Los clientes pueden añadir artículos del menú a la cesta

19.	Los clientes pueden acceder a los artículos añadidos previamente a la cesta

20.	Los clientes pueden hacer pedidos

21.	Los clientes pueden examinar sus propios pedidos

También tendrá que comentar y calificar los pedidos de otros dos alumnos utilizando los mismos criterios.

## Ejemplo de envíos

He aquí algunos ejemplos que le ayudarán a comprender cómo debe ser su tarea.

### Navegando por `menu-items` endpoint utilizando el navegador:  

![Navegar por el punto final de elementos de menú mediante el navegador](img/1.png)

### Realizando una llamada HTTP `GET` al endpoint `menu-items`: 

![Realización de una llamada HTTP GET al punto final menu-items](img/2.png)

### Añadiendo un usuario como gestor con el token admin:    

![Añadir un usuario como gestor con token de administrador](img/3.png)

### El contenido del cuerpo HTTP para añadir un usuario al grupo de gestores con un token de administrador:

![El contenido del cuerpo HTTP para añadir un usuario al grupo de administradores con un token de administrador](img/4.png)

## Cómo crear y enviar su tarea

Necesita usar pipenv para crear el entorno virtual y gestionar las dependencias. Sus APIs deben ser creadas usando Django, DRF y Djoser. Necesita utilizar SQLite como base de datos para este proyecto. Puede desarrollar sus APIs utilizando VS Code y probarlas utilizando su navegador o Insomnia. 

Nombre el directorio del proyecto **LittleLemon** y la aplicación **LittleLemonAPI**. Asegúrese de seguir esta convención de nomenclatura para facilitar el proceso de revisión. 

Se le pedirá que envíe sus API subiendo una carpeta comprimida que contenga su código. 

**Nota importante**: Incluya el archivo de base de datos sqlite db.sqlite3 en la presentación de su proyecto y comparta el nombre de usuario y la contraseña de superusuario de todos los demás usuarios que haya creado. Escriba estos nombres de usuario y contraseñas en un archivo notes.txt y guárdelo dentro del directorio del proyecto y luego comprima el proyecto. 

Para saber más sobre cómo comprimir y descomprimir carpetas visite la página de soporte de [Mac](https://support.apple.com/en-ie/guide/mac-help/mchlp2528/mac[) o [Windows](](https://support.microsoft.com/en-us/windows/zip-and-unzip-files-f6dde0a7-0fec-8294-e1d3-703ed85e7ebc)).

## Cómo evaluar tus compañeros

Una vez que haya enviado su expediente, deberá revisar el envío de dos pares. Puede ver los pares que debe revisar en la sección "Pares a revisar". Tiene que descargar su carpeta de proyecto comprimida y descomprimirla. A continuación, prepare el entorno virtual e instale todas las dependencias utilizando los siguientes comandos. 

```
cd LittleLemon

pipenv shell

pipenv install 

python manage.py makemigrations 

python manage.py migrate

python manage.py runserver
```

A continuación, inicie sesión en el panel de administración de Django y cree grupos de superusuarios y usuarios y asígnelos aleatoriamente a estos grupos, de la misma forma que hizo en su propio proyecto. 

## Ejemplos de buenos comentarios

Sus comentarios deben centrarse en la funcionalidad de las API.

Siga las indicaciones y busque la salida esperada. Si observa algún error en la funcionalidad de alguno de los elementos de las API, tendrá la oportunidad de orientar a sus compañeros sobre cómo podrían solucionar el error. 

Un ejemplo de un buen comentario sería

"En general, las API funcionaron como se esperaba; sin embargo, los clientes no pudieron iniciar sesión con su nombre de usuario y contraseña ni obtener tokens de acceso. Le sugeriría que revisara el código que ha escrito para asegurarse de que el paquete Djoser se ha instalado y configurado correctamente. Podría volver a ver el vídeo 
[Introducción a la biblioteca Djoser para una mejor autenticación](https://www.coursera.org/teach/apis/g98MzcdAEeyduw6ktL3Xvw/content/item/lecture/bldmJ/video-subtitles) en el Módulo 3, lección 2.