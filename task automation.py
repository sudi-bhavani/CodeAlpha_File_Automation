
import os
import shutil

source_folder = "Images"
destination_folder = "JPG_Files"

# Check whether source folder exists
if not os.path.exists(source_folder):
    print("Images folder does not exist!")
    exit()

# Create destination folder
os.makedirs(destination_folder, exist_ok=True)

# Get all files
files = os.listdir(source_folder)

count = 0

for file in files:
    if file.lower().endswith((".jpg", ".jpeg")):

        source_path = os.path.join(source_folder, file)
        destination_path = os.path.join(destination_folder, file)

        shutil.move(source_path, destination_path)

        print(file, "moved successfully!")
        count += 1

if count == 0:
    print("No JPG images found in Images folder.")
else:
    print("\nTotal images moved:", count)

print("Task completed!")
