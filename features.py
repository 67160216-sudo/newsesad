import numpy as np
from scipy.signal import butter, filtfilt, iirnotch, welch

BANDS = {
    "delta": (0.5, 4.0),
    "theta": (4.0, 8.0),
    "alpha": (8.0, 13.0),
    "beta": (13.0, 30.0),
    "gamma": (30.0, 45.0),
}


def filter_eeg(signal: np.ndarray, fs: float = 512.0) -> np.ndarray:
    sig = np.asarray(signal, dtype=np.float64)
    if len(sig) < int(fs * 2):
        return sig

    # 1. Notch 50 Hz (ไฟบ้าน)
    b_notch, a_notch = iirnotch(50.0, Q=30.0, fs=fs)
    sig = filtfilt(b_notch, a_notch, sig)

    # 2. Bandpass 1 - 45 Hz
    b_bp, a_bp = butter(4, [1.0 / (fs / 2), 45.0 / (fs / 2)], btype="band")
    return filtfilt(b_bp, a_bp, sig)


def extract_window_features(win: np.ndarray, fs: float = 512.0) -> dict:
    eps = 1e-8
    freqs, psd = welch(win, fs=fs, nperseg=min(len(win), int(fs)))

    band_powers = {}
    for name, (low, high) in BANDS.items():
        mask = (freqs >= low) & (freqs < high)
        band_powers[name] = float(np.trapezoid(psd[mask], freqs[mask])) if np.any(mask) else 0.0

    total_p = sum(band_powers.values()) + eps
    feats = {f"bp_{k}": v for k, v in band_powers.items()}
    feats.update({f"rel_{k}": v / total_p for k, v in band_powers.items()})

    feats["ratio_beta_alpha"] = (band_powers["beta"] + eps) / (band_powers["alpha"] + eps)
    feats["ratio_theta_alpha"] = (band_powers["theta"] + eps) / (band_powers["alpha"] + eps)
    feats["rms"] = float(np.sqrt(np.mean(win**2)))
    feats["std"] = float(np.std(win))
    return feats


def signal_to_feature_rows(
    signal: np.ndarray,
    fs: float = 512.0,
    win_sec: float = 4.0,
    overlap: float = 0.5,
    trim_sec: float = 8.0,
):
    trim_samples = int(trim_sec * fs)
    if len(signal) > trim_samples * 2:
        signal = signal[trim_samples:]

    filtered = filter_eeg(signal, fs=fs)
    win_len = int(win_sec * fs)
    step = max(1, int(win_len * (1.0 - overlap)))

    rows = []
    for start in range(0, len(filtered) - win_len + 1, step):
        win = filtered[start : start + win_len]
        # กันค่าหลุด/artifact รุนแรง
        if np.max(np.abs(win)) > 4000:
            continue
        rows.append(extract_window_features(win, fs=fs))
    return rows