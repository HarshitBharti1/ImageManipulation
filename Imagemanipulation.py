from PIL import Image, ImageEnhance

image = Image.open("Colors.jpg")

rotated = image.rotate(45, expand=True)
rotated.show()
input("Press Enter for next image...")

cropped = rotated.crop((100, 100, 500, 500))
cropped.show()
input("Press Enter for next image...")

brightened = ImageEnhance.Brightness(cropped).enhance(1.5)
brightened.show()
input("Press Enter to end...")