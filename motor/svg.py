"""Rasteriza SVG em memória (librsvg + cairo), sem abrir um processo por quadro. Sem as bibliotecas, usa o rsvg-convert."""
import ctypes, ctypes.util, io, subprocess
import numpy as np
from PIL import Image
try:
    import cairocffi as cairo
    _r = ctypes.CDLL("librsvg-2.so.2"); _g = ctypes.CDLL("libgobject-2.0.so.0")
    class _Ret(ctypes.Structure): _fields_ = [(k, ctypes.c_double) for k in ("x", "y", "w", "h")]
    _r.rsvg_handle_new_from_data.restype = ctypes.c_void_p; _r.rsvg_handle_new_from_data.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p]
    _r.rsvg_handle_render_document.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(_Ret), ctypes.c_void_p]; _r.rsvg_handle_render_document.restype = ctypes.c_int
    _g.g_object_unref.argtypes = [ctypes.c_void_p]; RAPIDO = True
except (ImportError, OSError): RAPIDO = False

def raster(svg, w, h):
    w, h = max(1, round(w)), max(1, round(h)); b = svg.encode()
    if not RAPIDO:
        p = subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h)], input=b, stdout=subprocess.PIPE, check=True); return Image.open(io.BytesIO(p.stdout)).convert("RGBA")
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    hd = _r.rsvg_handle_new_from_data(b, len(b), None)
    if not hd: raise ValueError("SVG inválido")
    ok = _r.rsvg_handle_render_document(hd, int(cairo.ffi.cast("uintptr_t", c._pointer)), ctypes.byref(_Ret(0, 0, w, h)), None); _g.g_object_unref(hd)
    if not ok: raise ValueError("falha ao desenhar o SVG")
    s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h, s.get_stride() // 4, 4)[:, :w].copy()
    al = a[..., 3].astype(np.uint16); m = (al > 0) & (al < 255); rgb = a[..., :3]
    if m.any(): rgb[m] = np.minimum(255, (rgb[m].astype(np.uint16) * 255 + al[m, None] // 2) // al[m, None])
    return Image.fromarray(np.dstack([a[..., 2], a[..., 1], a[..., 0], a[..., 3]]), "RGBA")
