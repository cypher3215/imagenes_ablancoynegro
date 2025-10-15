import cv2
import numpy as np
from PIL import Image
import os

def convertir_a_dibujo(img_pil):
    print("🎨 Procesando imagen...")
    # Convertir a escala de grises
    img = np.array(img_pil.convert("L"))

    # Invertir colores
    img_invertida = cv2.bitwise_not(img)

    # Suavizar para efecto de lápiz
    img_suavizada = cv2.GaussianBlur(img_invertida, (21, 21), 0)

    # Efecto dibujo
    dibujo = cv2.divide(img, 255 - img_suavizada, scale=256)

    # Invertir para fondo negro y líneas blancas
    dibujo_invertido = cv2.bitwise_not(dibujo)

    return Image.fromarray(dibujo_invertido)

def main():
    ruta = input("📁 Arrastra o escribe la ruta de tu imagen: ").strip('"')
    if not os.path.exists(ruta):
        print("❌ No se encontró la imagen.")
        return

    img = Image.open(ruta)
    dibujo = convertir_a_dibujo(img)
    dibujo.show()
    dibujo.save("dibujo_resultado.png")
    print("✅ Dibujo guardado como 'dibujo_resultado.png'")

if __name__ == "__main__":
    main()
