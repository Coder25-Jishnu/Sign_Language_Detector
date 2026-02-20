import os
import cv2

# Path to your sign language dataset
DATA_DIR = r'E:\Final Year Project\sign language\sign language\sign_language_dataset'

# Valid image extensions
VALID_EXTENSIONS = ('.jpg', '.jpeg', '.png')

# Automatically detect all sign folders
signs = [
    name for name in os.listdir(DATA_DIR)
    if os.path.isdir(os.path.join(DATA_DIR, name))
]

print(f'Signs detected: {signs}')

# Data storage
data = []
labels = []

IMG_SIZE = 64  # resize to 64x64 to save memory

for sign in signs:
    sign_dir = os.path.join(DATA_DIR, sign)

    for img_name in os.listdir(sign_dir):

        # Skip non-image files
        if not img_name.lower().endswith(VALID_EXTENSIONS):
            continue

        img_path = os.path.join(sign_dir, img_name)

        img = cv2.imread(img_path)

        # Safety check
        if img is None:
            print(f'Skipping unreadable image: {img_path}')
            continue

        # Resize image to avoid memory issues
        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))

        data.append(img)
        labels.append(sign)

print('Data loading complete')
print(f'Total images loaded: {len(data)}')
print(f'Total labels loaded: {len(labels)}')

