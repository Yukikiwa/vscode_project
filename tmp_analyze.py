import struct, zlib

def read_png(path):
    with open(path, 'rb') as f:
        data = f.read()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        return None, None, None, None
    chunks = {}
    pos = 8
    while pos < len(data):
        length = struct.unpack('>I', data[pos:pos+4])[0]
        ctype = data[pos+4:pos+8].decode('ascii')
        cdata = data[pos+8:pos+8+length]
        if ctype not in chunks: chunks[ctype] = []
        chunks[ctype].append(cdata)
        pos += 12 + length
    ihdr = chunks['IHDR'][0]
    w, h = struct.unpack('>II', ihdr[:8])
    color_type = ihdr[9]
    raw = b''.join(chunks.get('IDAT', []))
    raw = zlib.decompress(raw)
    if color_type == 2: bpp = 3
    elif color_type == 6: bpp = 4
    else: return w, h, None, None
    stride = w * bpp
    pixels = []
    prev = bytes(stride)
    def paeth(a, b, c):
        p = a + b - c
        pa, pb, pc = abs(p-a), abs(p-b), abs(p-c)
        if pa <= pb and pa <= pc: return a
        elif pb <= pc: return b
        return c
    for y in range(h):
        rs = y * (stride + 1)
        ftype = raw[rs]
        row = bytearray(raw[rs+1:rs+1+stride])
        if ftype == 1:
            for x in range(bpp, len(row)): row[x] = (row[x] + row[x-bpp]) & 0xFF
        elif ftype == 2:
            for x in range(len(row)): row[x] = (row[x] + prev[x]) & 0xFF
        elif ftype == 3:
            for x in range(len(row)):
                a = row[x-bpp] if x >= bpp else 0
                row[x] = (row[x] + (a + prev[x]) // 2) & 0xFF
        elif ftype == 4:
            for x in range(len(row)):
                a = row[x-bpp] if x >= bpp else 0
                b = prev[x]; c = prev[x-bpp] if x >= bpp else 0
                row[x] = (row[x] + paeth(a, b, c)) & 0xFF
        pixels.append(bytes(row))
        prev = bytes(row)
    return w, h, pixels, bpp

def px(pixels, bpp, x, y):
    r = pixels[y]
    return '#{:02x}{:02x}{:02x}'.format(r[x*bpp], r[x*bpp+1], r[x*bpp+2])

def analyze(name, path):
    w, h, pixels, bpp = read_png(path)
    if not pixels:
        print(f"{name}: failed to read")
        return
    print(f"\n=== {name}: {w}x{h} bpp={bpp} ===")
    # Top bar scan
    print("Top bar (y=5,15,25,35):")
    for y in [5, 15, 25, 35]:
        row = [px(pixels, bpp, x, y) for x in [10, 50, 100, 200, 400, 800, 1200, 1600, 1800]]
        print(f"  y={y}: {row}")
    # Sidebar width detection - scan y=100 horizontally
    print("Horiz scan y=100:")
    row = [px(pixels, bpp, x, 100) for x in [0, 50, 100, 150, 200, 220, 240, 260, 280, 300, 350, 400, 500]]
    print(f"  {row}")
    # Sidebar content
    print("Sidebar x=100 vertical:")
    col = [px(pixels, bpp, 100, y) for y in [40, 60, 80, 100, 120, 140, 160, 180, 200, 250, 300, 400, 500, 600, 700, 800]]
    print(f"  {col}")
    # Content area
    print("Content x=500 vertical:")
    col = [px(pixels, bpp, 500, y) for y in [40, 60, 80, 100, 120, 140, 160, 180, 200, 250, 300, 400, 500, 600, 700, 800]]
    print(f"  {col}")
    # Content area x=900
    print("Content x=900 vertical:")
    col = [px(pixels, bpp, 900, y) for y in [40, 60, 80, 100, 120, 140, 160, 180, 200, 250, 300, 400, 500, 600, 700, 800]]
    print(f"  {col}")

analyze("fwck", "D:/vscode_project/tmp_screenshots/fwck.png")
analyze("sjck", "D:/vscode_project/tmp_screenshots/sjck.png")
analyze("ywck", "D:/vscode_project/tmp_screenshots/ywck.png")
