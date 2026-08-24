# Importing the libraries
import os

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