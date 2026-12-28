"""Pack one web-object build as a Storyline web object: a single index.html (images, fonts and scripts inlined) plus the audio folder.
In Storyline: Insert > Web Object > choose the unzipped folder (the one that holds index.html).
usage: python3 pack_storyline.py <build folder, e.g. m0/th/pretest> <out.zip>"""
import base64, pathlib, re, sys, zipfile

src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
s = (src / "index.html").read_text()
MIME = {"webp": "image/webp", "png": "image/png", "jpg": "image/jpeg", "gif": "image/gif", "woff2": "font/woff2"}
uri = lambda p: f"data:{MIME[p.suffix[1:]]};base64," + base64.b64encode(p.read_bytes()).decode()

# scripts loaded from files: put their code in the page ("</script>" inside code would end the tag early)
s = re.sub(r'<script src="([\w.-]+\.js)(?:\?[^"]*)?"></script>',
           lambda m: "<script>\n" + (src / m.group(1)).read_text().replace("</script", "<\\/script") + "\n</script>", s)
# images and fonts as data URIs (also the image names revision 1 builds in code)
s = s.replace('["vals", "plans", "ecob"].forEach(k => { IMG[k] = "img/" + k + ".webp"; });', 'IMG.vals = "img/vals.webp"; IMG.plans = "img/plans.webp"; IMG.ecob = "img/ecob.webp";')
s = re.sub(r'(?:img|fonts)/[\w.-]+\.(?:webp|png|jpg|gif|woff2)', lambda m: uri(src / m.group(0)), s)
left = re.findall(r'["\'(](?:img|fonts)/[^"\')]*', s) + re.findall(r'<script src=', s)
assert not left, f"not inlined: {left[:5]}"

with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    zi = zipfile.ZipInfo("index.html", __import__("time").localtime()[:6]); zi.external_attr = 0o100644 << 16; zi.compress_type = zipfile.ZIP_DEFLATED   # regular file, rw-r--r-- (some unzip tools skip entries without a file type)
    z.writestr(zi, s)
    for f in sorted((src / "audio").rglob("*")):
        if f.is_file(): z.write(f, f.relative_to(src).as_posix())
print(out, f"{out.stat().st_size / 1e6:.1f} MB, index.html {len(s) / 1e6:.1f} MB")
