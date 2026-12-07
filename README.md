# IdentikitDigital · Tarjetas digitales

Sitio estático publicado con GitHub Pages. Las carpetas de clientes están en la raíz para ofrecer enlaces cortos.

## Direcciones

- Inicio: https://identikitdigital.github.io/
- Catálogo de modelos: https://identikitdigital.github.io/modelos/
- Tarjeta de demostración: https://identikitdigital.github.io/cliente-001/

## Plantilla maestra

La plantilla oficial está en `plantillas/plantilla-maestra/`. Duplica esa carpeta en la raíz con el código único del cliente y completa su `datos.json`.

Los cuatro temas disponibles son `ejecutivo`, `corporativo`, `creativo` y `comercial`. Las paletas están centralizadas en `assets/css/estilos.css`; el cambio de tema se realiza desde `datos.json`.

## Publicación automática

Este sitio se publica desde la rama `main`, carpeta raíz. Al publicar cambios, GitHub Actions genera la imagen social cuadrada y sincroniza los metadatos de cada tarjeta a partir de `datos.json`.

## Reglas

- Publicar solo información e imágenes autorizadas.
- Mantener los datos administrativos fuera de este repositorio público.
- No editar manualmente los metadatos sociales de cada `index.html`; la automatización los sincroniza.
