with open("song.wav", "rb") as f:
    f.seek(44)  # Skip the 44-byte WAV header
    pcm_data = f.read()

with open("audio_data.h", "w") as out:
    out.write("#include <pgmspace.h>\n\n")
    out.write(f"const uint32_t songLength = {len(pcm_data)};\n")
    out.write("const uint8_t songData[] PROGMEM = {\n")
    for i in range(0, len(pcm_data), 16):
        chunk = ", ".join(f"0x{b:02x}" for b in pcm_data[i:i+16])
        out.write(f"  {chunk},\n")
    out.write("};\n")

print(f"Done! Generated audio_data.h ({len(pcm_data)} bytes)")