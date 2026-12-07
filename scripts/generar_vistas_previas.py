
#!/usr/bin/env python3

import json
import re
import html
from pathlib import Path

from PIL import Image, ImageOps, ImageDraw, ImageFont


# =====================================================
# CONFIGURACIÓN GENERAL
# =====================================================

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://identikitdigital.github.io"

EXCLUDED = {
    ".git",
    ".github",
    "assets",
    "scripts",
    "modelos",
    "plantillas"
}


# =====================================================
# TIPOGRAFÍAS
# =====================================================

def font(size, bold=False):

    files = (
        [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"
        ]
        if bold else
        [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"
        ]
    )

    for f in files:
        if Path(f).exists():
            return ImageFont.truetype(f, size)

    return ImageFont.load_default()


# =====================================================
# AJUSTE DE TEXTO
# =====================================================

def wrap(draw, text, fnt, width):

    out = []
    line = ""

    for word in str(text or "").split():

        test = (line + " " + word).strip()

        if draw.textbbox((0, 0), test, font=fnt)[2] <= width:
            line = test

        else:
            if line:
                out.append(line)

            line = word

    if line:
        out.append(line)

    return out


# =====================================================
# ACTUALIZAR METADATOS HTML
# =====================================================

def meta(doc, attr, key, value):

    val = html.escape(str(value or ""), quote=True)

    pat = re.compile(
        r'<meta\b(?=[^>]*\b'
        + re.escape(attr)
        + r'\s*=\s*["\']'
        + re.escape(key)
        + r'["\'])[^>]*>',
        re.I
    )

    tag = f'<meta {attr}="{key}" content="{val}">'

    if pat.search(doc):
        return pat.sub(tag, doc, count=1)

    return doc.replace(
        "</head>",
        f"  {tag}\n</head>",
        1
    )


def remove_meta(doc, attr, key):

    pat = re.compile(
        r'<meta\b(?=[^>]*\b'
        + re.escape(attr)
        + r'\s*=\s*["\']'
        + re.escape(key)
        + r'["\'])[^>]*>\s*',
        re.I
    )

    return pat.sub("", doc)


def title_tag(doc, value):

    tag = f"<title>{html.escape(value)}</title>"

    if re.search(r"<title\b[^>]*>.*?</title>", doc, re.I | re.S):

        return re.sub(
            r"<title\b[^>]*>.*?</title>",
            tag,
            doc,
            count=1,
            flags=re.I | re.S
        )

    return doc.replace(
        "</head>",
        f"  {tag}\n</head>",
        1
    )


# =====================================================
# GENERAR IMAGEN DE VISTA PREVIA
# =====================================================

def build_image(folder, data):

    photo_path = folder / data.get("foto", "foto.jpg")

    # La plantilla usa foto.svg como marcador provisional.
    # No intentar abrirlo con Pillow ni generar vistas previas hasta que
    # se reemplace por una fotografía JPG, PNG o WEBP del cliente.
    if photo_path.suffix.lower() == ".svg":
        print(f"Pendiente fotografía definitiva en {folder}; se omite la vista previa.")
        return True

    # Algunas tarjetas antiguas ya utilizan foto-preview.jpg como fotografía.
    # En ese caso no debemos sobrescribir el archivo consigo mismo.
    if photo_path.resolve() == (folder / "foto-preview.jpg").resolve():
        return True

    if not photo_path.exists():
        print(f"Falta fotografía: {photo_path}")
        return False

    im = Image.new("RGB", (1200, 630), "#124936")
    d = ImageDraw.Draw(im)

    photo = Image.open(photo_path).convert("RGB")

    portrait = ImageOps.fit(
        photo,
        (500, 500),
        method=Image.Resampling.LANCZOS,
        centering=(0.5, 0.5)
    )

    mask = Image.new("L", (500, 500), 0)

    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, 499, 499),
        radius=28,
        fill=255
    )

    d.rounded_rectangle(
        (49, 89, 561, 601),
        radius=34,
        outline="#D8B56A",
        width=5
    )

    im.paste(portrait, (55, 95), mask)

    # LOGOTIPO

    logo_file = data.get("logo")

    if logo_file and (folder / logo_file).exists():

        lg = Image.open(folder / logo_file).convert("RGBA")

        lg.thumbnail(
            (300, 115),
            Image.Resampling.LANCZOS
        )

        bg = Image.new(
            "RGBA",
            (320, 135),
            (255, 255, 255, 255)
        )

        bg.alpha_composite(
            lg,
            (
                (320 - lg.width) // 2,
                (135 - lg.height) // 2
            )
        )

        im.paste(bg.convert("RGB"), (825, 42))

    # DATOS PROFESIONALES

    cargo = data.get("cargo", "").strip()
    desc = data.get("descripcion", "").strip()
    name = data.get("nombre", "").strip()

    nf = font(49, True)
    rf = font(34 if len(cargo) < 24 else 29, True)
    df = font(27)
    bf = font(18)

    x, y, mw = 690, 230, 455

    for line in wrap(d, name, nf, mw)[:2]:

        d.text(
            (x, y),
            line,
            font=nf,
            fill="white"
        )

        y += 62

    y += 10

    d.rounded_rectangle(
        (x, y, 1150, y + 6),
        radius=3,
        fill="#D8B56A"
    )

    y += 28

    if cargo:

        d.text(
            (x, y),
            cargo,
            font=rf,
            fill="#F2F5F3"
        )

        y += 58

    for line in wrap(d, desc, df, mw)[:3]:

        d.text(
            (x, y),
            line,
            font=df,
            fill="#DCE9E2"
        )

        y += 39

    d.text(
        (x, 570),
        (data.get("marca") or "IDENTIKITDIGITAL").upper(),
        font=bf,
        fill="#D8B56A"
    )

    im.save(
        folder / "foto-preview.jpg",
        "JPEG",
        quality=92,
        optimize=True
    )

    return True


# =====================================================
# PROCESAR CADA TARJETA
# =====================================================

def process(folder):

    try:

        data = json.loads(
            (folder / "datos.json").read_text(encoding="utf-8")
        )

    except Exception as e:

        print(f"Error leyendo {folder / 'datos.json'}: {e}")
        return

    # GENERAR IMAGEN COMPUESTA PARA OTROS USOS

    if not build_image(folder, data):
        return

    # DATOS PROFESIONALES

    title = (
        data.get("seo", {}).get("titulo")
        or f"{data.get('nombre', 'Tarjeta digital')} | Tarjeta digital"
    )

    parts = [
        data.get("cargo", "").strip(),
        data.get("descripcion", "").strip()
    ]

    desc = ". ".join(p for p in parts if p)

    if desc and not desc.endswith("."):
        desc += "."

    # DIRECCIONES

    rel = folder.relative_to(ROOT).as_posix()

    page = f"{SITE}/{rel}/"

    # IMAGEN SOCIAL:
    # Para tarjetas nuevas generamos una imagen cuadrada de 1200 x 1200.
    # Las tarjetas antiguas que ya usan foto-preview.jpg conservan esa imagen.

    photo_file = data.get("foto", "foto.jpg")
    photo_path = folder / photo_file

    if not photo_path.exists():
        print(f"No existe la fotografía: {photo_path}")
        return

    # Si todavía se conserva la imagen SVG provisional de la plantilla,
    # no generar metadatos sociales hasta que se agregue una foto real.
    if photo_path.suffix.lower() == ".svg":
        print(f"Tarjeta {rel}: falta reemplazar foto.svg por una fotografía real.")
        return

    social_file = data.get("imagen_social")

    if not social_file and Path(photo_file).name.lower() == "foto-preview.jpg":
        social_file = photo_file

    if not social_file:
        social_file = "foto-social.jpg"
        social_path = folder / social_file

        with Image.open(photo_path) as source:
            square = ImageOps.fit(
                source.convert("RGB"),
                (1200, 1200),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.5)
            )
            square.save(
                social_path,
                "JPEG",
                quality=92,
                optimize=True
            )

    social_path = folder / social_file

    if not social_path.exists():
        print(f"No existe la imagen social: {social_path}")
        return

    image = f"{SITE}/{rel}/{social_file}"

    # DIMENSIONES Y FORMATO REALES DE LA IMAGEN SOCIAL

    with Image.open(social_path) as social_image:
        image_width, image_height = social_image.size
        image_format = social_image.format.lower()

    image_type = {
        "jpeg": "image/jpeg",
        "jpg": "image/jpeg",
        "png": "image/png",
        "webp": "image/webp"
    }.get(image_format, "image/jpeg")

    # ARCHIVO HTML

    idx = folder / "index.html"

    if not idx.exists():

        print(f"No existe index.html en {folder}")
        return

    doc = idx.read_text(encoding="utf-8")

    doc = title_tag(doc, title)

    # ACTUALIZAR DESCRIPCIÓN GENERAL

    doc = meta(
        doc,
        "name",
        "description",
        desc
    )

    # METADATOS PARA WHATSAPP, FACEBOOK Y OTRAS REDES

    tags = {

        "og:type": ("property", "website"),

        "og:site_name": (
            "property",
            data.get("marca", "IdentikitDigital")
        ),

        "og:title": ("property", title),

        "og:description": ("property", desc),

        "og:url": ("property", page),

        "og:image": ("property", image),

        "og:image:secure_url": ("property", image),

        "og:image:type": ("property", image_type),

        "og:image:width": (
            "property",
            str(image_width)
        ),

        "og:image:height": (
            "property",
            str(image_height)
        ),

        "og:image:alt": (
            "property",
            data.get("nombre", "Tarjeta digital")
        ),

        "twitter:card": (
            "name",
            "summary"
        ),

        "twitter:title": ("name", title),

        "twitter:description": ("name", desc),

        "twitter:image": ("name", image)
    }

    for key, (attr, val) in tags.items():

        doc = meta(
            doc,
            attr,
            key,
            val
        )

    # GUARDAR CAMBIOS

    idx.write_text(
        doc,
        encoding="utf-8"
    )

    print(f"Actualizada: {rel}")
    print(f"Imagen social: {image}")
    print(f"Dimensiones: {image_width} x {image_height}")


# =====================================================
# PROCESAR TODAS LAS TARJETAS DEL REPOSITORIO
# =====================================================

def main():

    for p in sorted(ROOT.rglob("datos.json")):

        if not any(
            part in EXCLUDED
            for part in p.relative_to(ROOT).parts
        ):

            process(p.parent)


if __name__ == "__main__":

    main()
