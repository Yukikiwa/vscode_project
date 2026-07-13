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

def ascii_map(pixels, bpp, w, h, cols=80, rows=30):
    """Generate ASCII art of the image"""
    cw = w // cols
    ch = h // rows
    result = []
    for row in range(rows):
        line = ''
        for col in range(cols):
            x = col * cw + cw // 2
            y = row * ch + ch // 2
            if x >= w or y >= h:
                line += ' '
                continue
            r_val = pixels[y][x*bpp]
            g_val = pixels[y][x*bpp+1]
            b_val = pixels[y][x*bpp+2]
            brightness = (r_val + g_val + b_val) // 3
            # Map brightness to chars
            if brightness < 30: line += '#'
            elif brightness < 80: line += '@'
            elif brightness < 120: line += '+'
            elif brightness < 160: line += '.'
            elif brightness < 200: line += ' '
            else: line += ' '
        result.append(line)
    return '\n'.join(result)

import sys

files = [
    ('proj1', 'D:/vscode_project/tmp_screenshots/proj1.png'),
    ('proj2', 'D:/vscode_project/tmp_screenshots/proj2.png'),
    ('ds01', 'D:/vscode_project/tmp_screenshots/ds01.png'),
    ('ds02', 'D:/vscode_project/tmp_screenshots/ds02.png'),
    ('ds04', 'D:/vscode_project/tmp_screenshots/ds04.png'),
    ('ds08', 'D:/vscode_project/tmp_screenshots/ds08.png'),
    ('ds11', 'D:/vscode_project/tmp_screenshots/ds11.png'),
    ('ds14', 'D:/vscode_project/tmp_screenshots/ds14.png'),
    ('ds16', 'D:/vscode_project/tmp_screenshots/ds16.png'),
]

for name, path in files:
    w, h, pixels, bpp = read_png(path)
    if not pixels:
        print(f"{name}: failed")
        continue
    print(f"\n=== {name}: {w}x{h} ===")
    print(ascii_map(pixels, bpp, w, h, cols=100, rows=35))
    print()
