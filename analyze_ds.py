import struct, zlib, os

def read_png(path):
    with open(path, 'rb') as f:
        data = f.read()
    if data[:8] != b'\x89PNG\r\n\x1a\n': return None, None, None, None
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

def ascii_map(pixels, bpp, w, h, cols=100, rows=30):
    cw = w // cols; ch = h // rows
    result = []
    for row in range(rows):
        line = ''
        for col in range(cols):
            x = col * cw + cw // 2; y = row * ch + ch // 2
            if x >= w or y >= h: line += ' '; continue
            rv = pixels[y][x*bpp]; gv = pixels[y][x*bpp+1]; bv = pixels[y][x*bpp+2]
            br = (rv + gv + bv) // 3
            is_blue = bv > rv + 30 and bv > gv + 10
            is_dark = br < 80
            if br < 40: line += '#'
            elif br < 90: line += '@'
            elif br < 140: line += '+'
            elif br < 185:
                if is_blue: line += 'b'
                else: line += '.'
            elif br < 220:
                if is_blue: line += 'B'
                else: line += '-'
            else: line += ' '
        result.append(line)
    return '\n'.join(result)

# Analyze all 设计空间 screenshots
base = "D:/桌面/需求设计/系统原型截图/项目设计/设计空间/"
files = sorted(os.listdir(base))
for i, fname in enumerate(files):
    path = base + fname
    w, h, pixels, bpp = read_png(path)
    if not pixels:
        print(f"ds{i+1:02d} ({fname}): failed")
        continue
    print(f"\n=== ds{i+1:02d} ({fname}) {w}x{h} ===")
    print(ascii_map(pixels, bpp, w, h, cols=100, rows=25))
    # Sample key colors
    print(f"  topbar y=24: {[px(pixels,bpp,x,24) for x in [10,100,300,600,900,1200,1500,1800]]}")
    print(f"  sidebar x=100 y=[50,100,150,200,250]: {[px(pixels,bpp,100,y) for y in [50,100,150,200,250]]}")
    print(f"  content x=400 y=[50,100,150,200,300,400,500]: {[px(pixels,bpp,400,y) for y in [50,100,150,200,300,400,500]]}")
