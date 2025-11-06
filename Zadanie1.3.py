import cv2
import matplotlib.pyplot as plt
import os
import numpy as np

img_path = 'Sunflower.JPG'

if not os.path.exists(img_path):
    print(f"Błąd: Plik '{img_path}' nie został znaleziony w katalogu: {os.getcwd()}")
    print("Upewnij się, że plik obrazu jest w tym samym katalogu co skrypt.")
    exit()

original_img = cv2.imread(img_path)

if original_img is None:
    print(f"Błąd: Nie udało się wczytać obrazu '{img_path}'. Sprawdź, czy plik nie jest uszkodzony.")
    exit()

original_height, original_width = original_img.shape[:2]
new_width = int(original_width * 0.5)
new_height = int(original_height * 0.5)

resized_img = cv2.resize(original_img, (new_width, new_height), interpolation=cv2.INTER_AREA)

gray_img = cv2.cvtColor(resized_img, cv2.COLOR_BGR2GRAY)

plt.figure(figsize=(15, 6))

plt.subplot(1, 3, 1)
plt.imshow(cv2.cvtColor(original_img, cv2.COLOR_BGR2RGB))
plt.title('Oryginalny obraz')
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(cv2.cvtColor(resized_img, cv2.COLOR_BGR2RGB))
plt.title(f'Zmieniona rozdzielczość (50%)\n{new_width}x{new_height}')
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(gray_img, cmap='gray')
plt.title('Rozdzielczość 50% & Grayscale')
plt.axis('off')

plt.tight_layout()
plt.show()