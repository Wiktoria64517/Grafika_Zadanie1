import matplotlib.image as mpimg
import os
import numpy as np

img_path = 'Sunflower.JPG'

try:

    img_array = mpimg.imread(img_path)

    print("--- INFORMACJE O MACIERZY OBRAZU ---")

    print(f"Kształt macierzy (wymiary obrazu): {img_array.shape}")

    print(f"Typ danych pikseli (dtype): {img_array.dtype}")

    print("\n--- PRZYKŁADOWE WARTOSCI PIKSELI (Macierz Obrazu) ---")

    print(img_array)

    print(f"\nWartości pierwszego piksela [0, 0]: {img_array[0, 0]}")

except FileNotFoundError:
    print(f"Błąd: Plik '{img_path}' nie został znaleziony.")

except Exception as e:
    print(f"Wystąpił błąd: {e}")