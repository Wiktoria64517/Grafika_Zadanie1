import matplotlib.pyplot as plt
import numpy as np

obraz_wynikowy = np.random.randint(0, 256, size=(100, 150, 3), dtype=np.uint8)

plt.imshow(obraz_wynikowy)

plt.title('Wynikowy Obraz')
plt.axis('off')

plt.show()