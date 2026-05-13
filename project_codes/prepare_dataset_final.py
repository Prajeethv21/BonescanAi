# prepare_dataset_final.py
"""
Robust preparation script:
- Chooses an Excel among two candidate paths
- Detects filename column and label(s)
- Uses 'type' column (train/val/test) if present, otherwise stratified split
- Produces prepared_dataset/train/<label> and prepared_dataset/val/<label>
"""

import os, shutil, pandas as pd

DATA_ROOT = r"C:\Users\praje\Documents\Majorproject\btxrd-v2.1"
EXCEL_CANDIDATES = [
    r"C:\Users\praje\Documents\Majorproject\classification.xlsx",
    r"C:\Users\praje\Documents\Majorproject\BTXRD\BTXRD\dataset.xlsx"
]
OUTPUT_DIR = r"C:\Users\praje\Documents\Majorproject\prepared_dataset"
# -------------------------------------------------------------------------

# Column name candidates (common names in your sheets)
FNAME_CANDIDATES = ['image_filename','image_id','image_id.jpeg','image_id.jpg','filename','file','image_id.png','image']
LABEL_STR_CANDIDATES = ['tumor_type','tumor_type','neoplasm','tumorclass','tumor_class','type_label','class','label']
ONE_HOT_COLS = ['benign','malignant','intermediate','tumor']  # if present as 0/1

def find_excel_path():
    for p in EXCEL_CANDIDATES:
        if os.path.exists(p):
            return p
    raise FileNotFoundError("No Excel file found. Edit EXCEL_CANDIDATES in script.")

def find_col(df, candidates):
    cols_low = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand.lower() in cols_low:
            return cols_low[cand.lower()]
    return None

def make_labels_from_onehot(df):
    present = [c for c in ONE_HOT_COLS if c in df.columns]
    if not present:
        return None
    def pick_label(row):
        for c in present:
            v = row.get(c)
            try:
                if int(v) == 1:
                    return c
            except:
                if str(v).strip().lower() in ('1','true','yes','y','t'):
                    return c
        return None
    labels = df.apply(pick_label, axis=1)
    if labels.isnull().all():
        return None
    return labels

def locate_image(images_root, fname):
    # try direct matches and common extensions and recursive basename search
    if pd.isna(fname):
        return None
    fname = str(fname).strip()
    # direct
    candidates = [fname, fname + '.png', fname + '.jpg', fname + '.jpeg']
    for c in candidates:
        p = os.path.join(images_root, c)
        if os.path.exists(p):
            return p
    base = os.path.basename(fname)
    for root, _, files in os.walk(images_root):
        if base in files:
            return os.path.join(root, base)
    return None

def copy_rows_to_split(df_rows, split_name, fname_col, labels_series, copied, missing):
    images_root = os.path.join(DATA_ROOT, split_name, 'images')
    if not os.path.isdir(images_root):
        print(f"Warning: images folder not found for split '{split_name}': {images_root}")
        return
    out_split = os.path.join(OUTPUT_DIR, split_name)
    os.makedirs(out_split, exist_ok=True)
    for idx, row in df_rows.iterrows():
        fname = row.get(fname_col) if fname_col in row.index else row.iloc[0]
        label = labels_series.loc[idx] if labels_series is not None else None
        if pd.isna(label) or label is None or str(label).strip()=='':
            missing.append((fname, 'no_label'))
            continue
        src = locate_image(images_root, fname)
        if src is None:
            missing.append((fname, images_root))
            continue
        labname = str(label).strip().replace('/', '_').replace(' ', '_')
        dest_dir = os.path.join(out_split, labname)
        os.makedirs(dest_dir, exist_ok=True)
        dst = os.path.join(dest_dir, os.path.basename(src))
        if not os.path.exists(dst):
            shutil.copyfile(src, dst)
            copied[split_name] = copied.get(split_name,0) + 1

if __name__ == "__main__":
    import pandas as pd, sys
    excel_path = find_excel_path()
    print("Using Excel:", excel_path)
    df = pd.read_excel(excel_path)
    print("Excel columns:", list(df.columns)[:40])

    # find filename
    fname_col = find_col(df, FNAME_CANDIDATES)
    if fname_col is None:
        fname_col = df.columns[0]
        print("Could not detect filename column; using first column:", fname_col)
    else:
        print("Detected filename column:", fname_col)

    # try string label
    label_col = find_col(df, LABEL_STR_CANDIDATES)
    labels_series = None
    if label_col:
        print("Detected label column:", label_col)
        labels_series = df[label_col].astype(str).str.strip()
    else:
        # try one-hot
        onehot_labels = make_labels_from_onehot(df)
        if onehot_labels is not None:
            print("Detected one-hot columns -> using derived labels from:", [c for c in ONE_HOT_COLS if c in df.columns])
            labels_series = onehot_labels.astype(str)
        else:
            print("No clear label column found. Please check which column holds 'benign/malignant' or 'tumor_type'.")
            sys.exit(1)

    # detect split column if available
    split_col = None
    for cand in ('type','split','set'):
        if cand in df.columns:
            split_col = cand
            break
    if split_col:
        print("Using split column:", split_col, "(will use existing train/val/test rows)")
    else:
        print("No split column found - will perform an 80/20 stratified split.")

    # make output dir fresh
    if os.path.exists(OUTPUT_DIR):
        print("WARNING: OUTPUT_DIR already exists; files may be overwritten:", OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    copied = {}
    missing = []

    if split_col:
        # use rows that map to train/val/test (case-insensitive)
        for s in ('train','val','test'):
            mask = df[split_col].astype(str).str.lower() == s
            subset = df[mask]
            if len(subset) > 0:
                print(f"Copying {len(subset)} rows to split '{s}' from folder: {os.path.join(DATA_ROOT,s,'images')}")
                copy_rows_to_split(subset, s, fname_col, labels_series, copied, missing)
    else:
        # stratified split by label
        from sklearn.model_selection import train_test_split
        temp = df.copy()
        temp['__lbl__'] = labels_series.fillna('unknown').astype(str)
        train_df, val_df = train_test_split(temp, test_size=0.2, stratify=temp['__lbl__'], random_state=42)
        print("Stratified split created:", len(train_df), "train rows and", len(val_df), "val rows")
        copy_rows_to_split(train_df, 'train', fname_col, labels_series, copied, missing)
        copy_rows_to_split(val_df, 'val', fname_col, labels_series, copied, missing)

    print("\nCopy summary:", copied)
    print("Missing examples count:", len(missing))
    if missing:
        print("First 40 missing examples (filename, reason_or_images_root):")
        for i, m in enumerate(missing[:40], 1):
            print(i, m)
    print("\nPrepared dataset at:", OUTPUT_DIR)
