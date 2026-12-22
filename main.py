from PIL import Image, ImageDraw
from pathlib import Path

COLOR_MODE = "RGB"
IMAGE_SIZE = (1024, 1024)

# Set Color Palette Name (String)
color_palette_name = "Sunny Beach Day"

# https://coolors.co/?home -> Get Whichever Palette -> ... -> Export -> Code -> Object
hex_codes = {"Charcoal Blue":"264653","Verdigris":"2a9d8f","Tuscan Sun":"e9c46a","Sandy Brown":"f4a261","Burnt Peach":"e76f51"}

def generate_images(folder_path):
    for (name, hex) in hex_codes.items():
        temp_image = Image.new(COLOR_MODE, IMAGE_SIZE, "#" + hex)
        draw_context = ImageDraw.Draw(temp_image)

        # (0, 0) -> (1024, 1024). No Fill. Line Width = 4.
        draw_context.rectangle([0, 0, 1024, 1024], None, "#FFFFFF", 4)

        # Comment these two lines out to get a solid color + outline
        # Horizontal White Line
        draw_context.line([(0, 512), (1024, 512)], "#FFFFFF", 4, None)
        # Vertical White Line
        draw_context.line([(512, 0), (512, 1024)], "#FFFFFF", 4, None)

        # Name is the color hex without the hashtag
        file_path = Path(folder_path, name + ".png")
        temp_image.save(file_path)

        # print(name, hex)
        # print(file_path)

    print("Success!, Images created at: " + folder_path.as_uri())

def main():
    if (color_palette_name == None):
        raise RuntimeError("Please enter a color palette name. This will be the name of your folder.")

    if (hex_codes == None):
        raise RuntimeError("Please add a color palette object. You can get this by exporting as code on Coolors.")

    # Creates the folder wherever your script is located
    folder_path = Path(Path(__file__).parent, color_palette_name)
    folder_path.mkdir(parents = True, exist_ok = True)

    generate_images(folder_path)

main()