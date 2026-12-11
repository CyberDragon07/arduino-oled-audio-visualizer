from PIL import Image

def image_to_cpp_array(image_path, array_name, width=128, height=64, threshold=128):
    img = Image.open(image_path).convert("L").resize((width, height))  # Converts the image into 8-bit grayscale
    pixels = img.load()  # Loads the pixel access object into memory
    byte_array = []


    for y in range(height):
        for x_byte in range(0, width, 8):   # Steps across the current row in chunks of 8 pixels
            byte = 0

            for bit in range(8):
                if x_byte + bit < width:
                    if pixels[x_byte + bit, y] > threshold:
                        byte |= (1 << (7 - bit))
                
            byte_array.append(f"0x{byte:02x}")

    print(f"const unsigned char {array_name}[] PROGMEM = {{")
    for i in range(0, len(byte_array), 16):
        print("  " + ", ".join(byte_array[i:i+16]) + ",")
    print("};")





# main()
image_to_cpp_array("frame1.png", "frame1", 128, 64)