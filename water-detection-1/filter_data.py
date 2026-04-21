from pycocotools.coco import COCO
import os
import shutil
from tqdm import tqdm

import os
print("Current working dir:", os.getcwd())

ann_file = './coco-raw/annotations/annotations_val_train_2017/instances_train2017.json'
img_dir = './coco-raw/train2017'

output_img = './dataset/images/train'
output_lbl = './dataset/labels/train'

os.makedirs(output_img, exist_ok=True)
os.makedirs(output_lbl, exist_ok=True)

coco = COCO(ann_file)

cat_ids = coco.getCatIds(catNms=['cup'])

img_ids = coco.getImgIds(catIds=cat_ids)
images = coco.loadImgs(img_ids)

print(f"Total images with cup: {len(images)}")

for img in tqdm(images):
    src = os.path.join(img_dir, img['file_name'])
    dst = os.path.join(output_img, img['file_name'])

    if not os.path.exists(src):
        continue

    if not os.path.exists(dst):
        shutil.copy(src, dst)

    ann_ids = coco.getAnnIds(imgIds=img['id'], catIds=cat_ids)
    anns = coco.loadAnns(ann_ids)

    w, h = img['width'], img['height']

    label_path = os.path.join(output_lbl, img['file_name'].replace('.jpg', '.txt'))

    with open(label_path, 'w') as f:
        for ann in anns:
            x, y, bw, bh = ann['bbox']

            x_center = (x + bw / 2) / w
            y_center = (y + bh / 2) / h
            bw /= w
            bh /= h

            f.write(f"0 {x_center} {y_center} {bw} {bh}\n")