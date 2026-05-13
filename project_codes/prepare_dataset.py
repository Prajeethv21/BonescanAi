# prepare_dataset.py (updated)
import os
import shutil
import pandas as pd
from sklearn.model_selection import train_test_split

# ---------- UPDATE THESE PATHS (already set) ----------
DATA_ROOT = r"C:\Users\praje\Documents\Majorproject\btxrd-v2.1"
EXCEL_PATH = r"C:\Users\praje\Documents\Majorproject\classification.xlsx"
OUTPUT_DIR = r"C:\Users\praje\Documents\Majorproject\prepared_dataset"
# -------------------------------------------------------------------

def find_column(df, candidates):
    cols_low = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand.lower() in cols_low:
            return cols_low[cand.lower()]
    return None

def collect_from_excel(excel_path):
    df = pd.read_excel(excel_path)
    # candidate names for filename and label
    fname_candidates = ['image_filename', 'image_id', 'filename', 'file', 'name']
    label_candidates = ['type', 'tumor_type', 'neoplasm', 'label', 'class']

    fname_col = find_column(df, fname_candidates)
    label_col = find_column(df, label_candidates)

    if fname_col is None or label_col is None:
        raise ValueError(f"Couldn't find filename or label column. Found columns: {', '.join(df.columns)}\n"
                         f"Looked for filename candidates: {fname_candidates}\n"
                         f"label candidates: {label_candidates}")

    # Keep only these two columns and standardize names
    df = df[[fname_col, label_col]].dropna()
    df.columns = ['filename', 'label']
    return df

def copy_images(df, images_root, out_root):
    os.makedirs(out_root, exist_ok=True)
    missing = 0
    for _, row in df.iterrows():
        fname = str(row['filename']).strip()
        lbl = str(row['label']).strip()
        possible = [
            os.path.join(images_root, fname),
            os.path.join(images_root, fname + '.png'),
            os.path.join(images_root, fname + '.jpg'),
            os.path.join(images_root, fname + '.jpeg'),
        ]
        src = None
        for p in possible:
            if os.path.exists(p):
                src = p
                break
        # if still not found, try matching by basename (sometimes excel has full path or different folder)
        if src is None:
            # search images_root recursively for a matching basename
            for root, _, files in os.walk(images_root):
                if os.path.basename(fname) in files:
                    src = os.path.join(root, os.path.basename(fname))
                    break

        if src is None:
            missing += 1
            continue

        dst_dir = os.path.join(out_root, lbl)
        os.makedirs(dst_dir, exist_ok=True)
        dst = os.path.join(dst_dir, os.path.basename(src))
        if not os.path.exists(dst):
            shutil.copyfile(src, dst)
    if missing:
        print(f"...{missing} files were not found in {images_root}. They were skipped.")

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if EXCEL_PATH and os.path.exists(EXCEL_PATH):
        print("Preparing dataset from Excel:", EXCEL_PATH)
        df = collect_from_excel(EXCEL_PATH)
        print("Found", len(df), "rows in Excel")
        # split into train/val (80/20)
        train_df, val_df = train_test_split(df, test_size=0.2, stratify=df['label'], random_state=42)

        # Where original images live (from your dataset layout)
        train_images_root = os.path.join(DATA_ROOT, 'train', 'images')
        val_images_root = os.path.join(DATA_ROOT, 'val', 'images')

        print("Copying training images from:", train_images_root)
        copy_images(train_df, train_images_root, os.path.join(OUTPUT_DIR, "train"))
        print("Copying validation images from:", val_images_root)
        copy_images(val_df, val_images_root, os.path.join(OUTPUT_DIR, "val"))

        print("Prepared dataset at:", OUTPUT_DIR)
    else:
        raise SystemExit("Excel file not found at EXCEL_PATH. Edit EXCEL_PATH or provide the Excel file.")
