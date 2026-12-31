import os
import struct
import zlib
import binascii

BACKGROUND = (22, 101, 52)
CANOPY = (187, 247, 208)
TRUNK = (120, 53, 15)


def create_image(size):
    pixels = bytearray(BACKGROUND * (size * size))
    scale = size / 512

    def set_pixel(x, y, color):
        if 0 <= x < size and 0 <= y < size:
            index = (y * size + x) * 3
            pixels[index:index + 3] = bytes(color)

    def circle(cx, cy, radius, color):
        cx = int(cx * scale)
        cy = int(cy * scale)
        radius = int(radius * scale)

        for y in range(max(0, cy - radius), min(size, cy + radius + 1)):
            for x in range(max(0, cx - radius), min(size, cx + radius + 1)):
                if (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2:
                    set_pixel(x, y, color)

    def rectangle(x1, y1, x2, y2, color):
        x1, y1 = int(x1 * scale), int(y1 * scale)
        x2, y2 = int(x2 * scale), int(y2 * scale)

        for y in range(y1, min(y2, size)):
            for x in range(x1, min(x2, size)):
                set_pixel(x, y, color)

    # Tree canopy
    circle(256, 175, 112, CANOPY)
    circle(180, 245, 88, CANOPY)
    circle(332, 245, 88, CANOPY)

    # Tree trunk
    rectangle(226, 255, 286, 405, TRUNK)

    # Ground
    rectangle(145, 405, 367, 430, CANOPY)

    return pixels


def save_png(path, size):
    pixels = create_image(size)

    raw = b''.join(
        b'\x00' + pixels[y * size * 3:(y + 1) * size * 3]
        for y in range(size)
    )

    def chunk(chunk_type, data):
        return (
            struct.pack('>I', len(data))
            + chunk_type
            + data
            + struct.pack(
                '>I',
                binascii.crc32(chunk_type + data) & 0xffffffff
            )
        )

    png = (
        b'\x89PNG\r\n\x1a\n'
        + chunk(
            b'IHDR',
            struct.pack('>2I5B', size, size, 8, 2, 0, 0, 0)
        )
        + chunk(b'IDAT', zlib.compress(raw, 9))
        + chunk(b'IEND', b'')
    )

    with open(path, 'wb') as file:
        file.write(png)


os.makedirs('public/icons', exist_ok=True)

for size in (180, 192, 512):
    filename = f'public/icons/icon-{size}.png'
    save_png(filename, size)
    print(f'Created {filename}')