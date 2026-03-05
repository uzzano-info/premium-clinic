import os
import shutil

src_dir = os.path.expanduser('~/Downloads')
dest_dir = '/Users/yummy/Documents/VS Code/premium-clinic/images/'

files_to_move = {
    '8459996': 'hero.jpg',
    '7789616': 'doctor.jpg',
    '305567': 'clinic.jpg'
}

try:
    for file in os.listdir(src_dir):
        for id_str, new_name in files_to_move.items():
            if id_str in file:
                shutil.move(os.path.join(src_dir, file), os.path.join(dest_dir, new_name))
                print(f"Moved {file} to {new_name}")
except Exception as e:
    print(f"Error: {e}")
