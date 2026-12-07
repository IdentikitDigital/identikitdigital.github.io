# IdentikitDigital — sistema de temas

La tarjeta utiliza una única hoja de estilos compartida: `assets/css/estilos.css`.
Cada cliente selecciona su tema en el campo `tema` de su archivo `datos.json`.
No es necesario editar CSS ni JavaScript para cambiar los colores.

## Paletas oficiales

| Tema | Fondo de tarjeta | Acento | Texto |
|---|---|---|---|
| `ejecutivo` | Azul marino `#142E50` | Dorado `#C5A45B` | Blanco |
| `corporativo` | Verde institucional `#124936` | Dorado `#D8B56A` | Blanco |
| `creativo` | Violeta `#563A83` | Turquesa `#16A6A0` | Blanco |
| `comercial` | Grafito `#343A40` | Naranja `#E87932` | Blanco |

## Selección

En `datos.json`:

```json
"tema": "ejecutivo"
```

Valores permitidos: `ejecutivo`, `corporativo`, `creativo`, `comercial`.

Para probar temporalmente otro tema sin cambiar el JSON, se puede añadir a la URL `?tema=corporativo`, `?tema=creativo` o `?tema=comercial`.

Los cuatro temas se aplican a la tarjeta web. La vista previa que WhatsApp genera muestra la fotografía social y los textos que toma de los metadatos.
