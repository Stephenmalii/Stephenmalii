"""Tiny image toolkit with zero pip installs.

On macOS it uses built-ins: `sips` for resizing/format conversion and the
compiled Swift helpers in ../swift (Apple Vision, PDFKit, WebKit).
Elsewhere it falls back to ffmpeg / pdftoppm / tesseract when present.
On Windows, OCR first tries the built-in Windows OCR engine (Windows.Media.Ocr,
through winocr.ps1 in this folder), then tesseract.  [0.2.0 cross-platform port]
Pixel work (palette, section bands, folding, cropping) is done on BMP files
in pure Python so nothing else is needed.
"""
import json, os, shutil, struct, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SWIFT_BIN = os.path.join(os.path.dirname(HERE), "swift", "build")
IS_MAC = sys.platform == "darwin"
IS_WIN = os.name == "nt"


def _which(cmd):
    p = shutil.which(cmd)
    if p or not IS_WIN:
        return p
    # winget/installer default locations that are often not on PATH
    for c in (rf"C:\Program Files\Tesseract-OCR\{cmd}.exe",
              rf"C:\Program Files (x86)\Tesseract-OCR\{cmd}.exe"):
        if os.path.exists(c):
            return c
    return None


def have(cmd):
    return _which(cmd) is not None


def run(args, **kw):
    if args and not os.path.isabs(args[0]) and _which(args[0]):
        args = [_which(args[0])] + list(args[1:])
    kw.setdefault("encoding", "utf-8")
    kw.setdefault("errors", "replace")
    return subprocess.run(args, check=True, capture_output=True, text=True, **kw)


def helper(name):
    """Path to a compiled Swift helper, or None when not built / not on a Mac."""
    p = os.path.join(SWIFT_BIN, name)
    return p if IS_MAC and os.access(p, os.X_OK) else None


# ---------- size / conversion ----------

def size(path):
    if IS_MAC:
        out = run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path]).stdout
        vals = [int(l.split(":")[1]) for l in out.splitlines() if "pixel" in l]
        return vals[0], vals[1]
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
               "stream=width,height", "-of", "csv=p=0", path]).stdout.strip()
    w, h = out.split(",")[:2]
    return int(w), int(h)


def convert(src, dst, width=None, max_dim=None, quality=72):
    """Convert src to dst (format from extension), optionally scaling."""
    ext = os.path.splitext(dst)[1].lower().lstrip(".")
    fmt = {"jpg": "jpeg"}.get(ext, ext)
    if fmt == "bmp" and helper("tsvision"):
        # exact 24-bit BMP; sips' own BMP flavour varies by macOS version
        run([helper("tsvision"), "bmp", src, str(width or 0), dst])
        return dst
    if IS_MAC:
        args = ["sips", "-s", "format", fmt]
        if fmt == "jpeg":
            args += ["-s", "formatOptions", str(quality)]
        if width:
            w, h = size(src)
            args += ["-z", str(max(1, round(h * width / w))), str(width)]
        elif max_dim:
            args += ["-Z", str(max_dim)]
        run(args + [src, "--out", dst])
        return dst
    vf = []
    if width:
        vf.append(f"scale={width}:-2")
    elif max_dim:
        vf.append(f"scale='if(gt(iw,ih),min({max_dim},iw),-2)':'if(gt(iw,ih),-2,min({max_dim},ih))'")
    args = ["ffmpeg", "-loglevel", "error", "-y", "-i", src]
    if vf:
        args += ["-vf", ",".join(vf)]
    if fmt == "jpeg":
        args += ["-q:v", str(max(2, round((100 - quality) / 8)))]
    if fmt == "bmp":
        args += ["-pix_fmt", "bgr24"]
    run(args + ["-frames:v", "1", dst])
    return dst


# ---------- BMP read / write (24 or 32 bit, uncompressed) ----------

class Img:
    def __init__(self, w, h, rgb):
        self.w, self.h, self.rgb = w, h, rgb  # rgb: bytearray, top-down rows

    def px(self, x, y):
        i = (y * self.w + x) * 3
        return self.rgb[i], self.rgb[i + 1], self.rgb[i + 2]

    def crop_rows(self, y0, y1):
        return Img(self.w, y1 - y0, self.rgb[y0 * self.w * 3:y1 * self.w * 3])


def read_bmp(path):
    b = open(path, "rb").read()
    off = struct.unpack_from("<I", b, 10)[0]
    w, h = struct.unpack_from("<ii", b, 18)
    bpp = struct.unpack_from("<H", b, 28)[0]
    comp = struct.unpack_from("<I", b, 30)[0]
    if bpp not in (24, 32) or comp not in (0, 3):
        raise ValueError(f"unsupported BMP ({bpp} bpp, compression {comp})")
    top_down = h < 0
    h = abs(h)
    step = bpp // 8
    stride = (w * step + 3) & ~3
    rgb = bytearray(w * h * 3)
    for row in range(h):
        src_row = row if top_down else h - 1 - row
        line = b[off + src_row * stride: off + src_row * stride + w * step]
        o = row * w * 3
        # BMP stores BGR(A)
        rgb[o:o + w * 3:3] = line[2::step]
        rgb[o + 1:o + w * 3:3] = line[1::step]
        rgb[o + 2:o + w * 3:3] = line[0::step]
    return Img(w, h, rgb)


def write_bmp(path, img):
    stride = (img.w * 3 + 3) & ~3
    pad = b"\0" * (stride - img.w * 3)
    rows = []
    for row in range(img.h - 1, -1, -1):
        line = img.rgb[row * img.w * 3:(row + 1) * img.w * 3]
        bgr = bytearray(len(line))
        bgr[0::3], bgr[1::3], bgr[2::3] = line[2::3], line[1::3], line[0::3]
        rows.append(bytes(bgr) + pad)
    data = b"".join(rows)
    hdr = struct.pack("<2sIHHI", b"BM", 54 + len(data), 0, 0, 54)
    dib = struct.pack("<IiiHHIIiiII", 40, img.w, img.h, 1, 24, 0, len(data), 2835, 2835, 0, 0)
    open(path, "wb").write(hdr + dib + data)


def load(path, width=None, tmp=None):
    tmp = tmp or tempfile.mkdtemp(prefix="tsprep")
    bmp = os.path.join(tmp, f"{os.getpid()}_{width}_{os.path.basename(path)}.bmp")
    return read_bmp(convert(path, bmp, width=width))


# ---------- analysis ----------

def hexc(c):
    return "#%02x%02x%02x" % c


def palette(img, n=8):
    """Most common colours, quantised so near-identical shades merge."""
    counts = {}
    step = max(1, (img.w * img.h) // 40000)
    px = img.rgb
    for i in range(0, img.w * img.h, step):
        k = (px[3 * i] >> 3, px[3 * i + 1] >> 3, px[3 * i + 2] >> 3)
        counts[k] = counts.get(k, 0) + 1
    total = sum(counts.values())
    top = sorted(counts.items(), key=lambda kv: -kv[1])[:n]
    return [(hexc(tuple(v * 8 + 4 for v in k)), round(100 * c / total)) for k, c in top]


def row_profile(img):
    """Per-row dominant background colour (the most common shade in the row),
    so a line of text or a photo edge doesn't look like a new section."""
    out = []
    step = max(1, img.w // 80)
    for y in range(img.h):
        counts = {}
        o = y * img.w * 3
        for x in range(0, img.w, step):
            i = o + x * 3
            k = (img.rgb[i] >> 4, img.rgb[i + 1] >> 4, img.rgb[i + 2] >> 4)
            counts[k] = counts.get(k, 0) + 1
        k, n = max(counts.items(), key=lambda kv: kv[1])
        out.append((tuple(v * 16 + 8 for v in k), n / len(range(0, img.w, step))))
    return out


def bands(img, min_h_frac=0.04):
    """Split a page into visual sections where the background colour changes."""
    prof = row_profile(img)
    min_h = max(4, int(img.h * min_h_frac))
    cuts = [0]
    for y in range(1, img.h):
        (a, _), (b, share) = prof[y - 1], prof[y]
        jump = sum(abs(a[i] - b[i]) for i in range(3))
        # a real section edge: background changes and the new one fills most of the row
        if jump > 60 and share > 0.5 and y - cuts[-1] >= min_h:
            cuts.append(y)
    cuts.append(img.h)
    out = []
    for y0, y1 in zip(cuts, cuts[1:]):
        if y1 - y0 < 2:
            continue
        seg = img.crop_rows(y0, y1)
        out.append((y0, y1, palette(seg, 1)[0][0]))
    # merge tiny tail fragments
    merged = []
    for b in out:
        if merged and b[1] - b[0] < min_h:
            merged[-1] = (merged[-1][0], b[1], merged[-1][2])
        else:
            merged.append(b)
    return merged


# ---------- composition ----------

def fold(img, target_aspect=1.4, max_cols=4, gap=12):
    """Lay a very tall image out as side-by-side columns (like a contact sheet),
    so one picture shows the whole page at a readable scale."""
    cols = 1
    while cols < max_cols and (img.h / cols) / (img.w * cols) > 1 / target_aspect:
        cols += 1
    ch = -(-img.h // cols)
    W = img.w * cols + gap * (cols - 1)
    out = bytearray(b"\xff" * (W * ch * 3))
    for c in range(cols):
        for y in range(ch):
            sy = c * ch + y
            if sy >= img.h:
                break
            src = img.rgb[sy * img.w * 3:(sy + 1) * img.w * 3]
            o = (y * W + c * (img.w + gap)) * 3
            out[o:o + img.w * 3] = src
    return Img(W, ch, out), cols


def save_jpeg(img, path, max_dim, tmpdir):
    bmp = os.path.join(tmpdir, os.path.basename(path) + ".bmp")
    write_bmp(bmp, img)
    convert(bmp, path, max_dim=max_dim)
    return size(path)


def est_tokens(w, h):
    """Approximate vision tokens Claude spends on an image (≈ w·h/750, after the
    harness shrinks it to ≤2000px on the long edge, as seen in your transcripts)."""
    s = min(1.0, 2000 / max(w, h))
    return round(w * s * h * s / 750)


# ---------- OCR / faces ----------

def ocr(path):
    """[{text, x, y, w, h, conf}] with coords as fractions, origin top-left."""
    h = helper("tsvision")
    if h:
        return json.loads(run([h, "ocr", path]).stdout)
    if IS_WIN:
        lines = winocr(path)
        if lines is not None:
            return lines
    if have("tesseract"):
        W, H = size(path)
        out = run(["tesseract", path, "-", "tsv"]).stdout.splitlines()[1:]
        lines = {}
        for row in out:
            f = row.split("\t")
            if len(f) < 12 or not f[11].strip() or float(f[10]) < 40:
                continue
            key = (f[2], f[3], f[4])
            x, y, w, hh = map(int, f[6:10])
            L = lines.setdefault(key, {"words": [], "x0": x, "y0": y, "x1": x + w, "y1": y + hh})
            L["words"].append(f[11]); L["x1"] = max(L["x1"], x + w); L["y1"] = max(L["y1"], y + hh)
        return [{"text": " ".join(L["words"]), "x": L["x0"] / W, "y": L["y0"] / H,
                 "w": (L["x1"] - L["x0"]) / W, "h": (L["y1"] - L["y0"]) / H, "conf": 1}
                for L in lines.values()]
    return None


def winocr(path):
    """Windows built-in OCR (Windows 10/11). Returns lines like ocr(), or None
    when unavailable (no OCR language pack, PowerShell blocked, etc.)."""
    ps1 = os.path.join(HERE, "winocr.ps1")
    exe = shutil.which("powershell") or shutil.which("powershell.exe")
    if not (IS_WIN and exe and os.path.exists(ps1)):
        return None
    try:
        out = run([exe, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
                   "-File", ps1, os.path.abspath(path)], timeout=120).stdout.strip()
        data = json.loads(out[out.index("["):]) if "[" in out else None
        return data if data else None
    except Exception:
        return None


def faces(path):
    h = helper("tsvision")
    return json.loads(run([h, "faces", path]).stdout) if h else None
