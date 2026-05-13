import os
import shutil
import pandas as pd
from sklearn.model_selection import train_test_split

# ==== CONFIG (edit if needed) ====
BTXRD_ROOT = r"C:\Users\praje\Documents\Majorproject\BTXRD\BTXRD"
IMAGES_ROOT = os.path.join(BTXRD_ROOT, "images")
EXCEL_PATH = os.path.join(BTXRD_ROOT, "dataset.xlsx")
OUTPUT_DIR = r"C:\Users\praje\Documents\Majorproject\prepared_dataset"
# =================================

# tumor-type columns from your dataset.xlsx
TUMOR_TYPE_COLS = [
    "osteochondroma",
    "multiple osteochondromas",
    "simple bone cyst",
    "giant cell tumor",
    "osteofibroma",
    "synovial osteochondroma",
    "other bt",
    "osteosarcoma",
    "other mt",
]

def is_pos(v):
    if pd.isna(v): return False
    v = str(v).strip().lower()
    return v in ["1", "1.0", "true", "yes", "y", "t"]

def derive_tumor_type(row):
    for col in TUMOR_TYPE_COLS:
        if col in row.index and is_pos(row[col]):
            return col.replace(" ", "_")
    return None

def locate_image(image_id):
    image_id = str(image_id).strip()
    candidates = [
        image_id, image_id + ".jpg", image_id + ".jpeg", image_id + ".png",
        "IMG" + str(image_id).zfill(6) + ".jpg",
        "IMG" + str(image_id).zfill(6) + ".jpeg",
    ]
    for c in candidates:
        p = os.path.join(IMAGES_ROOT, c)
        if os.path.exists(p):
            return p

    for root, _, files in os.walk(IMAGES_ROOT):
        if image_id in files:
            return os.path.join(root, image_id)

    return None

def copy_split(df_split, split):
    out = os.path.join(OUTPUT_DIR, split)
    os.makedirs(out, exist_ok=True)

    copied = 0
    missing = 0

    for _, row in df_split.iterrows():
        img_id = row["image_id"]
        label = row["label"]

        src = locate_image(img_id)
        if src is None:
            missing += 1
            continue

        dst_dir = os.path.join(out, label)
        os.makedirs(dst_dir, exist_ok=True)

        dst = os.path.join(dst_dir, os.path.basename(src))
        if not os.path.exists(dst):
            shutil.copyfile(src, dst)
            copied += 1

    return copied, missing

if __name__ == "__main__":
    print("Reading Excel:", EXCEL_PATH)
    df = pd.read_excel(EXCEL_PATH)
    print("Columns:", list(df.columns))

    if "image_id" not in df.columns:
        raise SystemExit("No 'image_id' column found.")

    df["label"] = df.apply(derive_tumor_type, axis=1)
    df = df[~df["label"].isna()]

    print("Rows with tumor-type labels:", len(df))
    print("Tumor types detected:", df["label"].unique())

    train_df, val_df = train_test_split(
        df[["image_id", "label"]],
        test_size=0.2,
        stratify=df["label"],
        random_state=42
    )

    print("Train:", len(train_df))
    print("Val:", len(val_df))

    print("\nCopying TRAIN images...")
    tcopy, tmiss = copy_split(train_df, "train")
    print("Train copied:", tcopy, "missing:", tmiss)

    print("\nCopying VAL images...")
    vcopy, vmiss = copy_split(val_df, "val")
    print("Val copied:", vcopy, "missing:", vmiss)

    print("\nDataset ready at:", OUTPUT_DIR)
