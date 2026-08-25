import os
import shutil
def move_jpg_files(source_dir, dest_dir):
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
        print(f"Created directory: {dest_dir}")
    moved_count = 0
    for filename in os.listdir(source_dir):
        if filename.lower().endswith(".jpg"):
            src_path = os.path.join(source_dir, filename)
            dest_path = os.path.join(dest_dir, filename)
            shutil.move(src_path, dest_path)
            print(f"Moved: {filename} -> {dest_dir}")
            moved_count += 1
    print(f"\nTask complete! Successfully moved {moved_count} .jpg file(s).")

if __name__ == "__main__":
    source_folder = r"d:\test_source"
    dest_folder = r"d:\destination"
    move_jpg_files(source_folder, dest_folder)
