#!/usr/bin/env python3
"""Unpack and repack the single-file bundled HTML pages used by the AMBA explorers.

    python3 tools/bundle.py unpack public/ATB-Network-Explorer.html src/
    python3 tools/bundle.py pack   src/ public/ACE-Network-Explorer.html

Bundle layout: an outer HTML loader plus four JSON script tags
(__bundler/manifest, ext_resources, page_order, template). The manifest holds
base64 (optionally gzip) assets keyed by uuid; the template references them by uuid.
unpack writes src/template.html, src/assets/<uuid>.<ext>, src/manifest.json (mime and
compression per uuid), src/ext_resources.json, src/page_order.json and src/outer.html.
pack reverses it. Standard library only.
"""
import base64, gzip, json, mimetypes, re, sys
from pathlib import Path

TAGS = ["manifest", "ext_resources", "page_order", "template"]
RX = {t: re.compile(r'(<script type="__bundler/%s"[^>]*>)(.*?)(</script>)' % t, re.S) for t in TAGS}
EXT = {"text/javascript": ".js", "application/javascript": ".js", "text/css": ".css"}


def ext(mime):
    return EXT.get(mime) or mimetypes.guess_extension(mime) or ".bin"


def unpack(src, out):
    s = Path(src).read_text()
    out = Path(out); (out / "assets").mkdir(parents=True, exist_ok=True)
    outer = s
    body = {}
    for t in TAGS:
        m = RX[t].search(s)
        raw = m.group(2)
        body[t] = raw.strip()
        lead, trail = raw[:len(raw) - len(raw.lstrip())], raw[len(raw.rstrip()):]
        outer = outer.replace(m.group(0), m.group(1) + lead + "@@" + t + "@@" + trail + m.group(3))
    (out / "outer.html").write_text(outer)
    manifest = json.loads(body["manifest"]); meta = {}
    for uid, e in manifest.items():
        raw = base64.b64decode(e["data"])
        if e.get("compressed"):
            raw = gzip.decompress(raw)
        name = uid + ext(e["mime"])
        (out / "assets" / name).write_bytes(raw)
        meta[uid] = {"mime": e["mime"], "compressed": bool(e.get("compressed")), "file": name}
    (out / "manifest.json").write_text(json.dumps(meta, indent=1))
    (out / "ext_resources.json").write_text(body["ext_resources"])
    (out / "page_order.json").write_text(body["page_order"])
    (out / "template.html").write_text(json.loads(body["template"]))
    print("unpacked %d assets to %s" % (len(meta), out))


def pack(src, dst):
    src = Path(src)
    meta = json.loads((src / "manifest.json").read_text())
    manifest = {}
    for uid, m in meta.items():
        raw = (src / "assets" / m["file"]).read_bytes()
        if m["compressed"]:
            raw = gzip.compress(raw, mtime=0)
        manifest[uid] = {"mime": m["mime"], "compressed": m["compressed"],
                         "data": base64.b64encode(raw).decode()}
    body = {"manifest": json.dumps(manifest, separators=(",", ":")),
            "ext_resources": (src / "ext_resources.json").read_text(),
            "page_order": (src / "page_order.json").read_text(),
            "template": json.dumps((src / "template.html").read_text()).replace("</", "<\\u002F")}
    s = (src / "outer.html").read_text()
    for t in TAGS:
        s = s.replace("@@" + t + "@@", body[t], 1)
    Path(dst).write_text(s)
    print("packed %s (%d bytes)" % (dst, len(s)))


if __name__ == "__main__" and len(sys.argv) == 4 and sys.argv[1] in ("unpack", "pack"):
    (unpack if sys.argv[1] == "unpack" else pack)(sys.argv[2], sys.argv[3])
else:
    sys.exit(__doc__)
