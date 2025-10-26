import struct
import os

def get_gif_size(file_path):
    if not os.path.exists(file_path):
        print(f"Error: The file {file_path} was not found.")
        return None, None

    try:
        with open(file_path, 'rb') as f:
            f.seek(6)  
            data = f.read(4)  
            width, height = struct.unpack('<HH', data)
            return width, height
            
    except Exception as e:
        print(f"Error reading GIF header: {e}")
        return None, None