import argparse
import glob
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler

from features import signal_to_feature_rows


def load_subject_dataset(data_dir: str, subject_id: str, fs: float = 512.0):
    pattern = os.path.join(data_dir, f"{subject_id}_*.csv")
    files = sorted(glob.glob(pattern))
    if not files:
        raise FileNotFoundError(f"ไม่พบไฟล์สำหรับ {subject_id} ใน {data_dir}")

    X_rows, y_rows = [], []
    for path in files:
        df = pd.read_csv(path)
        label = 1 if str(df["emotion"].iloc[0]).lower() == "positive" else 0
        raw_sig = df["raw_eeg"].to_numpy(dtype=np.float64)
        feats = signal_to_feature_rows(raw_sig, fs=fs)
        X_rows.extend(feats)
        y_rows.extend([label] * len(feats))

    X_df = pd.DataFrame(X_rows).fillna(0.0)
    return X_df, np.array(y_rows, dtype=np.int64)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="data")
    parser.add_argument("--train-subject", default="sub01")
    parser.add_argument("--test-subject", default="sub02")
    parser.add_argument("--fs", type=float, default=512.0)
    parser.add_argument("--out-dir", default="artifacts")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    X_train_df, y_train = load_subject_dataset(args.data_dir, args.train_subject, args.fs)
    X_test_df, y_test = load_subject_dataset(args.data_dir, args.test_subject, args.fs)

    # Align columns & fit scaler เฉพาะ Train กัน leakage
    X_test_df = X_test_df.reindex(columns=X_train_df.columns, fill_value=0.0)

    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train_df.to_numpy())
    X_test = scaler.transform(X_test_df.to_numpy())

    clf = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    clf.fit(X_train, y_train)

    y_pred = clf.predict(X_test)
    print(f"Cross-subject Accuracy ({args.train_subject} -> {args.test_subject}): {accuracy_score(y_test, y_pred):.4f}")
    print("Confusion Matrix [rows=true, cols=pred; 0=Negative, 1=Positive]:")
    print(confusion_matrix(y_test, y_pred))
    print(classification_report(y_test, y_pred, target_names=["Negative", "Positive"], digits=4))

    joblib.dump(
        {"model": clf, "scaler": scaler, "columns": list(X_train_df.columns)},
        os.path.join(args.out_dir, "eeg_model.joblib"),
    )
    print("บันทึกโมเดลเรียบร้อยที่ artifacts/eeg_model.joblib")


if __name__ == "__main__":
    main()