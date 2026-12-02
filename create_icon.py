"""
Gera o arquivo icon.ico com múltiplas resoluções para o executável do Windows.
"""
import os
from PIL import Image, ImageDraw

ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)


def generate_ico():
    sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    images = []

    for size in sizes:
        w, h = size
        img = Image.new("RGBA", size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Fundo circular escuro com anel ciano
        pad = max(2, w // 20)
        draw.ellipse((pad, pad, w - pad, h - pad), fill=(11, 15, 25, 255), outline=(6, 182, 212, 255), width=max(2, w // 30))

        # Escudo estilizado central
        sx1 = int(w * 0.28)
        sy1 = int(h * 0.26)
        sx2 = int(w * 0.72)
        sy2 = int(h * 0.58)
        smid_x = w // 2
        smid_y = int(h * 0.78)

        draw.polygon(
            [(sx1, sy1), (sx2, sy1), (sx2, sy2), (smid_x, smid_y), (sx1, sy2)],
            fill=(6, 182, 212, 255)
        )

        # Núcleo violeta do escudo
        ix1 = int(w * 0.36)
        iy1 = int(h * 0.34)
        ix2 = int(w * 0.64)
        iy2 = int(h * 0.54)
        imid_y = int(h * 0.70)

        draw.polygon(
            [(ix1, iy1), (ix2, iy1), (ix2, iy2), (smid_x, imid_y), (ix1, iy2)],
            fill=(139, 92, 246, 255)
        )

        images.append(img)

    ico_path = os.path.join(ASSETS_DIR, "icon.ico")
    png_path = os.path.join(ASSETS_DIR, "icon.png")

    images[0].save(png_path, format="PNG")
    images[0].save(ico_path, format="ICO", sizes=sizes)
    print(f"Ícone gerado com sucesso em: {ico_path}")


if __name__ == "__main__":
    generate_ico()
