from rembg import remove
from PIL import Image


lamorvick = 'IMG.jpg'  

input_path = lamorvick
output_path = 'output.png'


input_image = Image.open(input_path)


output_image = remove(input_image)


output_image.save(output_path)

print("Background removed successfully! Saved as:", output_path)