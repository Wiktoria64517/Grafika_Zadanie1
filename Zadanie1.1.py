from urllib.request import Request, urlopen
from PIL import Image
import io
import ssl

url = "https://upload.wikimedia.org/wikipedia/commons/b/ba/Raster_graphics_fruit_120px.png"

req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})

context = ssl._create_unverified_context()

with urlopen(req, context=context) as response:
    image_data = response.read()

image = Image.open(io.BytesIO(image_data))
image.show()