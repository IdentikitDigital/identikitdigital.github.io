#!/usr/bin/env python3
import json, re, html
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://identikitdigital.github.io"
EXCLUDED = {".git", ".github", "assets", "scripts", "modelos", "plantillas"}

def font(size, bold=False):
    files = (["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"] if bold else
             ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"])
    for f in files:
        if Path(f).exists(): return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def wrap(draw, text, fnt, width):
    out, line = [], ""
    for word in str(text or "").split():
        test = (line + " " + word).strip()
        if draw.textbbox((0,0), test, font=fnt)[2] <= width: line = test
        else:
            if line: out.append(line)
            line = word
    if line: out.append(line)
    return out

def meta(doc, attr, key, value):
    val = html.escape(str(value or ""), quote=True)
    pat = re.compile(r'<meta\b(?=[^>]*\b'+re.escape(attr)+r'\s*=\s*["\']'+re.escape(key)+r'["\'])[^>]*>', re.I)
    tag = f'<meta {attr}="{key}" content="{val}">'
    return pat.sub(tag, doc, count=1) if pat.search(doc) else doc.replace("</head>", f"  {tag}\n</head>", 1)

def title_tag(doc, value):
    tag = f"<title>{html.escape(value)}</title>"
    if re.search(r"<title\b[^>]*>.*?</title>", doc, re.I|re.S):
        return re.sub(r"<title\b[^>]*>.*?</title>", tag, doc, count=1, flags=re.I|re.S)
    return doc.replace("</head>", f"  {tag}\n</head>", 1)

def build_image(folder, data):
    photo_path = folder / data.get("foto", "foto.jpg")
    if not photo_path.exists():
        print(f"Falta fotografía: {photo_path}"); return False
    im = Image.new("RGB", (1200,630), "#124936")
    d = ImageDraw.Draw(im)
    photo = Image.open(photo_path).convert("RGB")
    portrait = ImageOps.fit(photo,(500,500),method=Image.Resampling.LANCZOS,centering=(.5,.5))
    mask = Image.new("L",(500,500),0)
    ImageDraw.Draw(mask).rounded_rectangle((0,0,499,499),radius=28,fill=255)
    d.rounded_rectangle((49,89,561,601),radius=34,outline="#D8B56A",width=5)
    im.paste(portrait,(55,95),mask)
    logo_file = data.get("logo")
    if logo_file and (folder/logo_file).exists():
        lg = Image.open(folder/logo_file).convert("RGBA")
        lg.thumbnail((300,115),Image.Resampling.LANCZOS)
        bg = Image.new("RGBA",(320,135),(255,255,255,255))
        bg.alpha_composite(lg,((320-lg.width)//2,(135-lg.height)//2))
        im.paste(bg.convert("RGB"),(825,42))
    cargo, desc, name = data.get("cargo","").strip(), data.get("descripcion","").strip(), data.get("nombre","").strip()
    nf, rf, df, bf = font(49,True), font(34 if len(cargo)<24 else 29,True), font(27), font(18)
    x,y,mw = 690,230,455
    for line in wrap(d,name,nf,mw)[:2]:
        d.text((x,y),line,font=nf,fill="white"); y += 62
    y += 10; d.rounded_rectangle((x,y,1150,y+6),radius=3,fill="#D8B56A"); y += 28
    if cargo: d.text((x,y),cargo,font=rf,fill="#F2F5F3"); y += 58
    for line in wrap(d,desc,df,mw)[:3]:
        d.text((x,y),line,font=df,fill="#DCE9E2"); y += 39
    d.text((x,570),(data.get("marca") or "IDENTIKITDIGITAL").upper(),font=bf,fill="#D8B56A")
    im.save(folder/"foto-preview.jpg","JPEG",quality=92,optimize=True)
    return True

def process(folder):
    try: data = json.loads((folder/"datos.json").read_text(encoding="utf-8"))
    except Exception as e:
        print(f"Error leyendo {folder/'datos.json'}: {e}"); return
    if not build_image(folder,data): return
    title = data.get("seo",{}).get("titulo") or f"{data.get('nombre','Tarjeta digital')} | Tarjeta digital"
    parts = [data.get("cargo","").strip(), data.get("descripcion","").strip()]
    desc = ". ".join(p for p in parts if p)
    if desc and not desc.endswith("."): desc += "."
    rel = folder.relative_to(ROOT).as_posix()
    page = f"{SITE}/{rel}/"
    image = f"{SITE}/{rel}/foto-preview.jpg"
    idx = folder/"index.html"
    if not idx.exists():
        print(f"Imagen generada para {rel}; no existe index.html para metadatos."); return
    doc = title_tag(idx.read_text(encoding="utf-8"),title)
    doc = meta(doc,"name","description",desc)
    tags = {
      "og:type":("property","profile"), "og:site_name":("property",data.get("marca","IdentikitDigital")),
      "og:title":("property",title), "og:description":("property",desc), "og:url":("property",page),
      "og:image":("property",image), "og:image:secure_url":("property",image),
      "og:image:type":("property","image/jpeg"), "og:image:width":("property","1200"),
      "og:image:height":("property","630"), "og:image:alt":("property",data.get("nombre","Tarjeta digital")),
      "twitter:card":("name","summary_large_image"), "twitter:title":("name",title),
      "twitter:description":("name",desc), "twitter:image":("name",image)
    }
    for key,(attr,val) in tags.items(): doc = meta(doc,attr,key,val)
    idx.write_text(doc,encoding="utf-8")
    print(f"Actualizada: {rel}")

def main():
    for p in sorted(ROOT.rglob("datos.json")):
        if not any(part in EXCLUDED for part in p.relative_to(ROOT).parts):
            process(p.parent)

if __name__ == "__main__": main()
