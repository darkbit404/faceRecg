# Importing the libraries
import os
import shutil

# Defining the Paths.
images_path = 'lfw/images'

# Defining the folder structure.
# Create the folder structure
positive_path = os.path.join("data", "positive")
negative_path = os.path.join("data", "negative")
anchor_path = os.path.join("data", "anchor")

# Create the folders
for path in [positive_path, negative_path, anchor_path]:
    os.makedirs(path)
    print("Created ", path)

print("Folder structure created successfully")

# Extracting the lfw dataset
if os.path.exists("lfw"):
    print("lfw dataset already exists. Skipping extraction.")
else:
    shutil.unpack_archive('lfw.zip')
    print("lfw dataset extracted successfully.")

# Moving images from lfw/images to data/negative
moved_count = 0
for directory in os.listdir(images_path):
    dir_path = os.path.join(images_path, directory)
    if os.path.isdir(dir_path):
        for file in os.listdir(dir_path):
            ex_path = os.path.join(dir_path, file)
            new_path = os.path.join(negative_path, file)
            os.replace(ex_path, new_path)
            moved_count += 1
print(f"Moved {moved_count} images from lfw/images to data/negative.")

# Clean up the extracted lfw folder
shutil.rmtree("lfw")
print("Removed the lfw directory.")

print("1) Images moved successfully from lfw/images to data/negative. \n2) Cleared the lfw directory.")