import argparse
from collections import deque
import math
import threading
import time
import joblib
import numpy as np
import requests
import serial

from features import extract_window_features, filter_eeg


def parse_tgam_raw_stream(ser, callback, stop_flag):
    """อ่านแพ็กเก็ต Raw EEG (0x80, len=2) จาก ThinkGear Stream"""
    buf = bytearray()
    while not stop_flag["stop"]:
        chunk = ser.read(ser.in_waiting or 1)
        if not chunk:
            continue
        buf.extend(chunk)
        while len(buf) >= 4:
            if buf[0] == 0xAA and buf[1] == 0xAA:
                plen = buf[2]
                if plen == 0xAA:
                    del buf[0]
                    continue
                if len(buf) < 3 + plen + 1:
                    break
                payload = buf[3 : 3 + plen]
                checksum = buf[3 + plen]
                calc = (~sum(payload)) & 0xFF
                del buf[: 4 + plen]
                if calc == checksum:
                    i = 0
                    while i < len(payload):
                        code = payload[i]
                        i += 1
                        if code >= 0x80:
                            if i >= len(payload):
                                break
                            vlen = payload[i]
                            i += 1
                            val_bytes = payload[i : i + vlen]
                            i += vlen
                            if code == 0x80 and vlen == 2:
                                raw = int.from_bytes(val_bytes, byteorder="big", signed=True)
                                callback(raw)
                        else:
                            i += 1
            else:
                del buf[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="artifacts/eeg_model.joblib")
    parser.add_argument("--user-id", default="friend_a")
    parser.add_argument("--port", default="COM3")
    parser.add_argument("--baud", type=int, default=57600)
    parser.add_argument("--fs", type=int, default=512)
    parser.add_argument("--win-sec", type=float, default=4.0)
    parser.add_argument("--step-sec", type=float, default=1.0)
    parser.add_argument("--dashboard-url", default="http://127.0.0.1:5000/api/update")
    parser.add_argument("--mock", action="store_true")
    args = parser.parse_args()

    bundle = joblib.load(args.model)
    clf, scaler, cols = bundle["model"], bundle["scaler"], bundle["columns"]

    win_len = int(args.win_sec * args.fs)
    step_len = int(args.step_sec * args.fs)
    buf = deque(maxlen=win_len)
    stop_flag = {"stop": False}

    if not args.mock:
        ser = serial.Serial(args.port, args.baud, timeout=0.2)
        th = threading.Thread(
            target=parse_tgam_raw_stream,
            args=(ser, lambda raw: buf.append(raw), stop_flag),
            daemon=True,
        )
        th.start()
        print(f"กำลังรอรับสัญญาณจริงจาก {args.port}...")

    t0 = time.time()
    k = 0
    try:
        while True:
            if args.mock:
                for _ in range(step_len):
                    t = k / args.fs
                    val = 120 * math.sin(2 * math.pi * 10 * t) + 50 * math.sin(2 * math.pi * 20 * t)
                    buf.append(val)
                    k += 1

            if len(buf) == win_len:
                arr = np.array(buf, dtype=np.float64)
                signal_ok = bool(np.max(np.abs(arr)) <= 4000)
                if signal_ok:
                    filt = filter_eeg(arr, fs=args.fs)
                    feat_dict = extract_window_features(filt, fs=args.fs)
                    x = np.array([[feat_dict.get(c, 0.0) for c in cols]], dtype=np.float64)
                    x_scaled = scaler.transform(x)
                    probs = clf.predict_proba(x_scaled)[0]
                    pred_idx = int(np.argmax(probs))
                    emotion = "Positive" if pred_idx == 1 else "Negative"
                    conf = float(probs[pred_idx])
                else:
                    emotion, conf = "Poor Signal", 0.0

                payload = {
                    "user_id": args.user_id,
                    "timestamp": round(time.time() - t0, 2),
                    "emotion": emotion,
                    "confidence": round(conf, 3),
                    "signal_ok": signal_ok,
                }
                print(payload)
                try:
                    requests.post(args.dashboard_url, json=payload, timeout=0.5)
                except requests.RequestException:
                    pass
            else:
                print(f"กำลังเก็บสัญญาณเริ่มต้น: {len(buf)}/{win_len} samples")

            time.sleep(args.step_sec)
    finally:
        stop_flag["stop"] = True
        if not args.mock:
            ser.close()


if __name__ == "__main__":
    main()