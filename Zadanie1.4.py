import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

img_pil = Image.open('Sunflower.JPG')

img_pil = img_pil.transpose(Image.ROTATE_90)

img_np = np.array(img_pil)

plt.imshow(img_np)
plt.title('Wyświetlanie za pomocą PIL + Matplotlib')
plt.axis('off')
plt.show()