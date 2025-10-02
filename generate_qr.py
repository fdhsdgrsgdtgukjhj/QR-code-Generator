import qrcode
from PIL import Image

img = qrcode.make('https://youtu.be/cu1rX4WeGyw?si=3i7x942WFskgWtVd')
img.save('qrcode.png')
img.show()