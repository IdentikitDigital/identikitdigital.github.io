# Plantilla maestra IdentikitDigital

Esta es la base oficial para crear nuevas tarjetas digitales. No contiene datos de clientes.

## Crear una tarjeta nueva

1. Copia toda esta carpeta a la raíz del repositorio.
2. Cambia el nombre de la carpeta por el código único del cliente, en minúsculas y sin espacios (por ejemplo, `nuevo01`).
3. En `datos.json`, completa los datos autorizados del cliente.
4. Reemplaza `foto.svg` por la fotografía autorizada llamada `foto.jpg`. Si no usarás logotipo, deja `logo` vacío; si lo usarás, agrega el archivo (por ejemplo, `logo.png`) y escribe ese nombre en `datos.json`.
5. Selecciona uno de los cuatro temas en el campo `tema`.
6. Publica los cambios en la rama `main`. GitHub Actions generará la imagen social cuadrada y sincronizará los metadatos desde `datos.json`.

## Temas disponibles

- `ejecutivo`: azul marino, dorado y blanco.
- `corporativo`: verde institucional, dorado y blanco.
- `creativo`: violeta, turquesa y blanco.
- `comercial`: grafito, naranja y blanco.

Para cambiar de tema basta con modificar el valor de `tema` en `datos.json`. No se modifica CSS ni JavaScript.

## Archivos y funcionamiento

- `datos.json`: fuente única de los datos visibles y de los metadatos sociales.
- `index.html`: estructura base; no requiere cambios manuales para actualizar los datos.
- `foto.jpg`: fotografía principal del cliente.
- `logo.png`: logotipo opcional.
- `foto-social.jpg`: se genera automáticamente al publicar.
- Los estilos y el motor se comparten desde `../assets/css/estilos.css` y `../assets/js/tarjeta.js`.

La tarjeta se publica en `https://identikitdigital.github.io/CODIGO/`.

## Reglas

- Publicar únicamente datos e imágenes con autorización.
- No reutilizar fotografías ni datos de otra persona.
- Mantener el código único de cada cliente.
- No editar manualmente los metadatos de `index.html`: la automatización los actualiza desde `datos.json`.
