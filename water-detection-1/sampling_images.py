import os
import random
import shutil

img_dir = './dataset/images/train'
lbl_dir = './dataset/labels/train'

out_img = './dataset_subset/images/train'
out_lbl = './dataset_subset/labels/train'

os.makedirs(out_img, exist_ok=True)
os.makedirs(out_lbl, exist_ok=True)

images = [f for f in os.listdir(img_dir) if f.endswith('.jpg')]

sampled = random.sample(images, 800)

for img in sampled:
    shutil.copy(os.path.join(img_dir, img), os.path.join(out_img, img))
    
    label = img.replace('.jpg', '.txt')
    shutil.copy(os.path.join(lbl_dir, label), os.path.join(out_lbl, label))