import os
import sys
import subprocess
import shutil
import venv

VENV_DIR = ".venv_steel_race"
TEMP_DIR = ".temp_steel_assets"


def create_venv():
    if not os.path.exists(VENV_DIR):
        print("[1/5] Creating isolated virtual environment (.venv_steel_race)...")
        venv.create(VENV_DIR, with_pip=True)


def get_venv_python():
    if sys.platform == "win32":
        return os.path.join(VENV_DIR, "Scripts", "python.exe")
    return os.path.join(VENV_DIR, "bin", "python")


def run_bootstrap():
    print("=====================================================================")
    print("  3D VIDEO GENERATOR: GLOBAL CRUDE STEEL PRODUCTION (1950 - 2026)    ")
    print("=====================================================================")

    os.makedirs(TEMP_DIR, exist_ok=True)
    create_venv()
    venv_python = get_venv_python()

    print("[2/5] Installing required libraries and portable FFmpeg into virtual environment...")
    subprocess.check_call([venv_python, "-m", "pip", "install", "--upgrade", "pip", "-q"])
    subprocess.check_call([
        venv_python, "-m", "pip", "install",
        "pandas", "numpy", "matplotlib", "requests", "pillow", "imageio-ffmpeg", "-q"
    ])

    try:
        print("[3/5] Launching forged 3D billet rendering, audio synthesis, and MP4 assembly...")
        subprocess.check_call([venv_python, os.path.abspath(__file__), "--worker"])
    finally:
        print("[4/5] Self-cleanup: removing virtual environment and temporary assets...")
        shutil.rmtree(TEMP_DIR, ignore_errors=True)
        shutil.rmtree(VENV_DIR, ignore_errors=True)
        print("[5/5] Cleanup complete! Final MP4 video and license files are ready in the project folder.")


def create_forged_flag(code, width=80, height=52, radius=5):
    from PIL import Image, ImageDraw
    import numpy as np

    canvas = Image.new("RGBA", (width + 8, height + 8), (0, 0, 0, 0))

    mask = Image.new("L", (width, height), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=radius, fill=255)

    shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    sh_draw = ImageDraw.Draw(shadow)
    sh_draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=radius, fill=(5, 7, 12, 225))
    canvas.paste(shadow, (4, 4))

    img = Image.new("RGBA", (width, height), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)
    w, h = width, height

    if code == "us":
        stripe_h = h / 13.0
        for i in range(13):
            color = (178, 34, 52) if i % 2 == 0 else (245, 247, 250)
            draw.rectangle([0, int(i * stripe_h), w, int((i + 1) * stripe_h)], fill=color)
        draw.rectangle([0, 0, int(w * 0.42), int(h * 7 / 13.0)], fill=(40, 53, 107))
        for r in range(3):
            for c in range(4):
                cx = int(w * 0.06 + c * (w * 0.09))
                cy = int(h * 0.08 + r * (h * 0.16))
                draw.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=(255, 255, 255))
    elif code == "cn":
        draw.rectangle([0, 0, w, h], fill=(222, 41, 16))
        draw.ellipse([int(w * 0.1), int(h * 0.15), int(w * 0.28), int(h * 0.42)], fill=(255, 222, 0))
    elif code == "in":
        draw.rectangle([0, 0, w, h // 3], fill=(255, 153, 51))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(248, 250, 252))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(19, 136, 8))
        r = int(h * 0.12)
        draw.ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], outline=(0, 0, 128), width=2)
    elif code == "jp":
        draw.rectangle([0, 0, w, h], fill=(248, 250, 252))
        r = int(h * 0.3)
        draw.ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], fill=(188, 0, 45))
    elif code == "ru":
        draw.rectangle([0, 0, w, h // 3], fill=(248, 250, 252))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(0, 57, 166))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(213, 43, 30))
    elif code == "kr":
        draw.rectangle([0, 0, w, h], fill=(248, 250, 252))
        r = int(h * 0.22)
        draw.ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], fill=(205, 46, 58))
        draw.chord([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], start=0, end=180, fill=(0, 71, 160))
    elif code == "de":
        draw.rectangle([0, 0, w, h // 3], fill=(20, 20, 20))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(210, 16, 26))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(255, 206, 0))
    elif code == "tr":
        draw.rectangle([0, 0, w, h], fill=(227, 10, 23))
        r = int(h * 0.22)
        draw.ellipse([w // 2 - r - 4, h // 2 - r, w // 2 + r - 4, h // 2 + r], fill=(255, 255, 255))
        r2 = int(h * 0.17)
        draw.ellipse([w // 2 - r2, h // 2 - r2, w // 2 + r2, h // 2 + r2], fill=(227, 10, 23))
    elif code == "br":
        draw.rectangle([0, 0, w, h], fill=(0, 156, 59))
        draw.polygon([(w // 2, int(h * 0.12)), (int(w * 0.88), h // 2), (w // 2, int(h * 0.88)), (int(w * 0.12), h // 2)], fill=(255, 223, 0))
        r = int(h * 0.18)
        draw.ellipse([w // 2 - r, h // 2 - r, w // 2 + r, h // 2 + r], fill=(0, 39, 118))
    elif code == "ir":
        draw.rectangle([0, 0, w, h // 3], fill=(35, 159, 64))
        draw.rectangle([0, h // 3, w, 2 * h // 3], fill=(248, 250, 252))
        draw.rectangle([0, 2 * h // 3, w, h], fill=(218, 0, 0))
        draw.ellipse([w // 2 - 4, h // 2 - 4, w // 2 + 4, h // 2 + 4], fill=(218, 0, 0))
    elif code == "it":
        draw.rectangle([0, 0, w // 3, h], fill=(0, 140, 69))
        draw.rectangle([w // 3, 0, 2 * w // 3, h], fill=(248, 250, 252))
        draw.rectangle([2 * w // 3, 0, w, h], fill=(205, 33, 42))
    elif code == "mx":
        draw.rectangle([0, 0, w // 3, h], fill=(0, 104, 71))
        draw.rectangle([w // 3, 0, 2 * w // 3, h], fill=(248, 250, 252))
        draw.rectangle([2 * w // 3, 0, w, h], fill=(206, 17, 38))
        draw.ellipse([w // 2 - 4, h // 2 - 4, w // 2 + 4, h // 2 + 4], fill=(139, 69, 19))
    elif code == "fr":
        draw.rectangle([0, 0, w // 3, h], fill=(0, 38, 84))
        draw.rectangle([w // 3, 0, 2 * w // 3, h], fill=(248, 250, 252))
        draw.rectangle([2 * w // 3, 0, w, h], fill=(237, 41, 57))
    elif code == "gb":
        draw.rectangle([0, 0, w, h], fill=(1, 33, 105))
        draw.line([(0, 0), (w, h)], fill=(255, 255, 255), width=7)
        draw.line([(0, h), (w, 0)], fill=(255, 255, 255), width=7)
        draw.line([(0, 0), (w, h)], fill=(200, 16, 46), width=3)
        draw.line([(0, h), (w, 0)], fill=(200, 16, 46), width=3)
        draw.rectangle([w // 2 - 6, 0, w // 2 + 6, h], fill=(255, 255, 255))
        draw.rectangle([0, h // 2 - 6, w, h // 2 + 6], fill=(255, 255, 255))
        draw.rectangle([w // 2 - 3, 0, w // 2 + 3, h], fill=(200, 16, 46))
        draw.rectangle([0, h // 2 - 3, w, h // 2 + 3], fill=(200, 16, 46))
    elif code == "ca":
        draw.rectangle([0, 0, w // 4, h], fill=(216, 6, 33))
        draw.rectangle([w // 4, 0, 3 * w // 4, h], fill=(248, 250, 252))
        draw.rectangle([3 * w // 4, 0, w, h], fill=(216, 6, 33))
        r = int(h * 0.18)
        draw.polygon([(w // 2, h // 2 - r), (w // 2 - r, h // 2 + r // 2), (w // 2 + r, h // 2 + r // 2)], fill=(216, 6, 33))
    elif code == "es":
        draw.rectangle([0, 0, w, h // 4], fill=(170, 21, 27))
        draw.rectangle([0, h // 4, w, 3 * h // 4], fill=(241, 191, 0))
        draw.rectangle([0, 3 * h // 4, w, h], fill=(170, 21, 27))
    elif code == "pl":
        draw.rectangle([0, 0, w, h // 2], fill=(248, 250, 252))
        draw.rectangle([0, h // 2, w, h], fill=(220, 20, 60))
    elif code == "be":
        draw.rectangle([0, 0, w // 3, h], fill=(20, 20, 20))
        draw.rectangle([w // 3, 0, 2 * w // 3, h], fill=(253, 218, 36))
        draw.rectangle([2 * w // 3, 0, w, h], fill=(239, 51, 64))

    rounded_flag = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    rounded_flag.paste(img, (0, 0), mask=mask)
    rim_draw = ImageDraw.Draw(rounded_flag)
    rim_draw.rounded_rectangle([0, 0, width - 1, height - 1], radius=radius, outline=(249, 115, 22, 185), width=2)
    canvas.paste(rounded_flag, (0, 0), mask=rounded_flag)
    return np.array(canvas)


def make_forged_billet_polygon(x0, y0, width, height, cx_left, cx_right, cy):
    import numpy as np

    cy_r = min(cy, height * 0.24)
    cy_l = cy_r * 0.35
    cx_r = min(cx_right, width * 0.32)
    cx_l = min(cx_left, max(0.0, width - cx_r) * 0.25)

    verts = [
        (x0 + cx_l, y0),
        (x0 + width - cx_r, y0),
        (x0 + width, y0 + cy_r),
        (x0 + width, y0 + height - cy_r),
        (x0 + width - cx_r, y0 + height),
        (x0 + cx_l, y0 + height),
        (x0, y0 + height - cy_l),
        (x0, y0 + cy_l)
    ]
    return np.array(verts)


def build_molten_steel_3d_texture(norm_rank, delta_rate, heat_phase, alpha=1.0, h_px=64, w_px=220):
    import numpy as np

    y_norm = np.linspace(0.0, 1.0, h_px)[:, None]
    x_norm = np.linspace(0.0, 1.0, w_px)[None, :]

    heat_surge = float(np.clip(delta_rate * 8.0, 0.0, 1.0))

    # Brushed gunmetal steel body on left/middle
    r_steel = 0.24 + 0.16 * norm_rank + 0.14 * x_norm
    g_steel = 0.29 + 0.18 * norm_rank + 0.16 * x_norm
    b_steel = 0.36 + 0.20 * norm_rank + 0.18 * x_norm

    # Molten forge heat zone at the right nose of the billet
    heat_zone = np.clip((x_norm - 0.45) / 0.55, 0.0, 1.0) ** 1.6
    r_molten = 0.98
    g_molten = 0.38 + 0.32 * (heat_zone ** 1.5) + 0.22 * heat_surge
    b_molten = 0.06 + 0.45 * (heat_zone ** 3.0) + 0.30 * heat_surge

    blend = heat_zone * (0.65 + 0.35 * max(norm_rank, heat_surge))
    r_base = r_steel * (1.0 - blend) + r_molten * blend
    g_base = g_steel * (1.0 - blend) + g_molten * blend
    b_base = b_steel * (1.0 - blend) + b_molten * blend

    # Travelling induction forge heat wave
    wave_pos = heat_phase % 1.0
    induction_wave = 0.14 * np.exp(-((x_norm - wave_pos) ** 2) / (2 * 0.018))

    # 3D Forged Billet Y-profile (4 metallic facets + twin specular ridges)
    profile_y = (
        0.62
        + 0.38 * np.sin(np.pi * (y_norm ** 0.85))
        + 0.26 * np.exp(-((y_norm - 0.76) ** 2) / (2 * 0.0035))
        + 0.12 * np.exp(-((y_norm - 0.22) ** 2) / (2 * 0.0040))
    )

    r = np.clip(r_base * profile_y + induction_wave * 1.0, 0.0, 1.0)
    g = np.clip(g_base * profile_y + induction_wave * 0.65, 0.0, 1.0)
    b = np.clip(b_base * profile_y + induction_wave * 0.25, 0.0, 1.0)
    a = np.full_like(r, alpha)

    return np.dstack([r, g, b, a])


def run_worker():
    import math
    import wave
    import pandas as pd
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.ticker as ticker
    import matplotlib.animation as animation
    from matplotlib.patches import Polygon, FancyBboxPatch
    from matplotlib.offsetbox import OffsetImage, AnnotationBbox
    import imageio_ffmpeg

    FPS = 30
    DURATION_SEC = 40
    TOTAL_FRAMES = FPS * DURATION_SEC

    COUNTRIES_ISO = {
        "China": "cn", "India": "in", "Japan": "jp", "United States": "us",
        "Russia / USSR": "ru", "South Korea": "kr", "Turkey": "tr", "Germany": "de",
        "Brazil": "br", "Iran": "ir", "Italy": "it", "Mexico": "mx",
        "France": "fr", "United Kingdom": "gb", "Canada": "ca", "Spain": "es",
        "Poland": "pl", "Belgium": "be"
    }

    START_YEAR = 1950.0
    END_YEAR = 2026.83
    TITLE_MAIN = "STEEL BACKBONE OF THE PLANET"
    TITLE_SUB = "ANNUAL CRUDE STEEL PRODUCTION IN MILLION TONNES (1950 - OCT 2026)"
    FINAL_OUTPUT = "global_steel_production_1950_2026_shorts.mp4"

    # Historical Annual Crude Steel Production in Million Metric Tonnes (Mt) — World Steel Association (worldsteel)
    ANCHORS = {
        "United States":  {1950: 87.8, 1960: 90.1, 1970: 119.3, 1980: 101.5, 1990: 89.7, 2000: 101.8, 2010: 80.5, 2020: 72.7, 2026: 81.0},
        "Russia / USSR":  {1950: 27.3, 1960: 65.3, 1970: 115.9, 1980: 147.9, 1988: 163.0, 1995: 51.6, 2000: 59.1, 2010: 66.9, 2020: 71.6, 2026: 75.0},
        "China":          {1950: 0.6,  1960: 18.7, 1970: 17.8,  1980: 37.1,  1990: 66.3,  2000: 128.5, 2010: 638.7, 2020: 1064.7, 2026: 1015.0},
        "Japan":          {1950: 4.8,  1960: 22.1, 1970: 93.3,  1980: 111.4, 1990: 110.3, 2000: 106.4, 2010: 109.6, 2020: 83.2, 2026: 84.5},
        "India":          {1950: 1.5,  1960: 3.3,  1970: 6.3,   1980: 9.5,   1990: 15.0,  2000: 26.9,  2010: 68.3,  2020: 100.3, 2026: 152.0},
        "Germany":        {1950: 14.0, 1960: 37.9, 1970: 50.1,  1980: 51.1,  1990: 44.0,  2000: 46.4,  2010: 43.8,  2020: 35.7,  2026: 36.5},
        "South Korea":    {1950: 0.02, 1960: 0.05, 1970: 0.5,   1980: 8.6,   1990: 23.1,  2000: 43.1,  2010: 58.9,  2020: 67.1,  2026: 66.0},
        "United Kingdom": {1950: 16.6, 1960: 24.7, 1970: 28.3,  1980: 11.3,  1990: 17.8,  2000: 15.2,  2010: 9.7,   2020: 7.1,   2026: 5.8},
        "France":         {1950: 8.7,  1960: 17.3, 1970: 23.8,  1980: 23.2,  1990: 19.0,  2000: 21.0,  2010: 15.4,  2020: 11.6,  2026: 10.8},
        "Italy":          {1950: 2.4,  1960: 8.2,  1970: 17.3,  1980: 26.5,  1990: 25.5,  2000: 26.8,  2010: 25.8,  2020: 20.4,  2026: 21.5},
        "Brazil":         {1950: 0.8,  1960: 2.3,  1970: 5.4,   1980: 15.3,  1990: 20.6,  2000: 27.9,  2010: 32.9,  2020: 31.4,  2026: 33.5},
        "Turkey":         {1950: 0.1,  1960: 0.3,  1970: 1.3,   1980: 2.5,   1990: 9.4,   2000: 14.3,  2010: 29.1,  2020: 35.8,  2026: 38.5},
        "Iran":           {1950: 0.0,  1960: 0.0,  1970: 0.1,   1980: 0.6,   1990: 1.4,   2000: 6.6,   2010: 12.0,  2020: 29.0,  2026: 33.0},
        "Mexico":         {1950: 0.4,  1960: 1.5,  1970: 3.9,   1980: 7.2,   1990: 8.7,   2000: 15.6,  2010: 16.9,  2020: 16.8,  2026: 19.5},
        "Canada":         {1950: 3.1,  1960: 5.3,  1970: 11.2,  1980: 15.9,  1990: 12.3,  2000: 16.6,  2010: 13.0,  2020: 11.0,  2026: 12.5},
        "Spain":          {1950: 0.8,  1960: 1.9,  1970: 7.4,   1980: 12.6,  1990: 12.9,  2000: 15.9,  2010: 16.3,  2020: 11.0,  2026: 11.8},
        "Poland":         {1950: 2.5,  1960: 6.7,  1970: 11.8,  1980: 19.5,  1990: 13.6,  2000: 10.5,  2010: 8.0,   2020: 7.9,   2026: 7.4},
        "Belgium":        {1950: 3.8,  1960: 7.2,  1970: 12.6,  1980: 12.3,  1990: 11.5,  2000: 11.6,  2010: 8.0,   2020: 6.1,   2026: 6.4}
    }

    print(" -> Generating industrial forged 3D flags for all countries...")
    flags = {country: create_forged_flag(code, 80, 52, 5) for country, code in COUNTRIES_ISO.items()}

    print(" -> Synthesizing royalty-free soundtrack (Forge of Titans - CC0 License)...")
    audio_path = os.path.join(TEMP_DIR, "forge_of_titans.wav")
    license_lines = [
        "MUSIC LICENSE CERTIFICATE (CC0 1.0 Universal - Public Domain Dedication)",
        "=======================================================================",
        "Track Title: Forge of Titans (Industrial Foundry Synth & Anvil Percussion Score)",
        "License: Creative Commons Zero (CC0 1.0 Universal)",
        "Status: 100% Royalty-Free / Safe for YouTube Shorts, Instagram Reels, TikTok monetization.",
        "Permissions: Commercial and non-commercial use, modification, and distribution permitted without attribution."
    ]
    with open("MUSIC_LICENSE_CC0.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(license_lines) + "\n")

    sample_rate = 44100
    n_samples = sample_rate * DURATION_SEC
    t = np.linspace(0, DURATION_SEC, n_samples, endpoint=False)

    # Heavy metallurgical progression: D minor -> Bb major -> G minor -> A7
    freqs_base = np.select(
        [(t % 10) < 2.5, (t % 10) < 5.0, (t % 10) < 7.5, (t % 10) >= 7.5],
        [73.42, 58.27, 49.00, 55.00]
    )

    # Driving foundry furnace bass pulse (3 Hz rhythmic industrial throb)
    furnace_gate = 0.58 + 0.42 * np.sin(2 * math.pi * 3.0 * t)
    foundry_bass = (
        0.25 * np.sin(2 * math.pi * freqs_base * t)
        + 0.11 * np.tanh(2.2 * np.sin(2 * math.pi * (freqs_base * 1.5) * t))
    ) * furnace_gate

    # Warm molten-steel harmonic pad
    pad_l = 0.13 * np.sin(2 * math.pi * (freqs_base * 2.0) * t + 0.35 * np.sin(2 * math.pi * 0.4 * t))
    pad_r = 0.13 * np.sin(2 * math.pi * (freqs_base * 3.0) * t + 0.7)

    # Metallic anvil chime strikes every 0.5s (resonant inharmonic bell-steel partials)
    strike_phase = (t * 2.0) % 1.0
    anvil_env = np.exp(-10.0 * strike_phase) * (1.0 - np.exp(-150.0 * strike_phase))
    anvil_ring = 0.10 * (
        0.6 * np.sin(2 * math.pi * 587.33 * t)
        + 0.4 * np.sin(2 * math.pi * 880.0 * t)
        + 0.25 * np.sin(2 * math.pi * 1396.9 * t)
    ) * anvil_env

    envelope = np.ones_like(t)
    fade_len = sample_rate * 2
    envelope[:fade_len] = np.linspace(0, 1, fade_len)
    envelope[-fade_len:] = np.linspace(1, 0, fade_len)

    stereo_left = np.clip((foundry_bass + pad_l + anvil_ring) * envelope, -0.95, 0.95)
    stereo_right = np.clip((foundry_bass + pad_r + anvil_ring * 0.88) * envelope, -0.95, 0.95)

    interleaved = np.empty((n_samples * 2,), dtype=np.int16)
    interleaved[0::2] = (stereo_left * 32767).astype(np.int16)
    interleaved[1::2] = (stereo_right * 32767).astype(np.int16)

    with wave.open(audio_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(interleaved.tobytes())

    print(" -> Building 1950-2026 crude steel production matrix with smooth Hann-window rank transitions...")
    fine_years = np.linspace(START_YEAR, END_YEAR, TOTAL_FRAMES)
    val_dict = {}
    for country, anchors in ANCHORS.items():
        yrs = sorted(list(anchors.keys()))
        vals = [anchors[y] for y in yrs]
        val_dict[country] = np.interp(fine_years, yrs, vals)

    df_values = pd.DataFrame(val_dict, index=fine_years)
    df_values = df_values.where(df_values > 0.05, np.nan)

    df_deltas = df_values.pct_change(periods=15).fillna(0.0)
    df_deltas_smooth = df_deltas.rolling(window=20, min_periods=1, center=True).mean().fillna(0.0)

    df_ranks = df_values.rank(axis=1, method='first', ascending=True).fillna(0.0)
    win_size = 35
    hann_win = np.hanning(win_size)
    hann_win /= hann_win.sum()
    df_ranks_smooth = df_ranks.apply(
        lambda col: np.convolve(np.pad(col.values, (win_size // 2, win_size // 2), mode='edge'), hann_win, mode='valid')[:len(col)]
    )

    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    plt.rcParams['animation.ffmpeg_path'] = ffmpeg_exe

    print(f" -> Rendering 40-second forged 3D HD 9:16 video ({TOTAL_FRAMES} frames at {FPS} FPS)...")
    BG_OUTER = '#090b10'
    BG_PLOT = '#10141d'

    fig = plt.figure(figsize=(9, 16), dpi=120)
    fig.patch.set_facecolor(BG_OUTER)

    # Rising incandescent forge sparks in background
    spark_ax = fig.add_axes([0, 0, 1, 1], frameon=False)
    spark_ax.set_xlim(0, 1)
    spark_ax.set_ylim(0, 1)
    spark_ax.set_xticks([])
    spark_ax.set_yticks([])

    np.random.seed(88)
    n_sparks = 90
    base_px = np.random.uniform(0.03, 0.97, n_sparks)
    base_py = np.random.uniform(0.03, 0.97, n_sparks)
    base_ps = np.random.uniform(3, 28, n_sparks)
    base_pa = np.random.uniform(0.10, 0.45, n_sparks)
    spark_colors = ['#fef08a' if i % 3 == 0 else '#f97316' for i in range(n_sparks)]
    spark_scatter = spark_ax.scatter(base_px, base_py, s=base_ps, c=spark_colors, alpha=0.28, edgecolors='none')

    # Industrial Foundry Header Box
    header_box = FancyBboxPatch(
        (0.04, 0.882), 0.92, 0.092,
        boxstyle="round,pad=0.01,rounding_size=0.015",
        transform=fig.transFigure,
        facecolor='#161b26', edgecolor='#f97316', linewidth=1.8, alpha=0.96, zorder=2
    )
    fig.patches.append(header_box)

    fig.text(
        0.5, 0.946, TITLE_MAIN,
        color='#f8fafc', fontsize=20.0, fontweight='bold', fontfamily='DejaVu Sans', ha='center', va='center', zorder=4
    )
    fig.text(
        0.5, 0.916, TITLE_SUB,
        color='#fb923c', fontsize=9.3, fontweight='bold', fontfamily='DejaVu Sans Mono', ha='center', va='center', zorder=4
    )

    prog_bg = FancyBboxPatch(
        (0.10, 0.893), 0.80, 0.006,
        boxstyle="round,pad=0,rounding_size=0.002",
        transform=fig.transFigure,
        facecolor='#1e293b', edgecolor='none', alpha=0.9, zorder=3
    )
    prog_fg = FancyBboxPatch(
        (0.10, 0.893), 0.01, 0.006,
        boxstyle="round,pad=0,rounding_size=0.002",
        transform=fig.transFigure,
        facecolor='#f97316', edgecolor='none', alpha=0.95, zorder=4
    )
    fig.patches.extend([prog_bg, prog_fg])

    ax = fig.add_axes([0.38, 0.06, 0.58, 0.79])

    top_n = 12
    max_rank = len(COUNTRIES_ISO)
    min_visible_rank = max_rank - top_n + 1.0

    ax_w_in = 0.58 * 9.0
    ax_h_in = 0.79 * 16.0
    bar_h = 0.55
    cy = bar_h * 0.20

    def update(frame_idx):
        ax.clear()
        ax.set_facecolor(BG_PLOT)

        progress = (frame_idx + 1) / float(TOTAL_FRAMES)
        prog_fg.set_width(max(0.01, 0.80 * progress))

        # Fast upward drift of forge sparks with lateral thermal turbulence
        cur_py = (base_py + frame_idx * 0.0014) % 1.0
        cur_px = (base_px + 0.012 * np.sin(frame_idx * 0.07 + np.arange(n_sparks))) % 1.0
        spark_scatter.set_offsets(np.column_stack([cur_px, cur_py]))
        twinkle = base_pa * (0.55 + 0.45 * np.sin(frame_idx * 0.18 + np.arange(n_sparks)))
        spark_scatter.set_alpha(twinkle)

        current_time = df_values.index[frame_idx]
        year_int = int(current_time)
        month_int = min(12, max(1, int((current_time - year_int) * 12) + 1))
        month_names = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
        date_str = f"{month_names[month_int - 1]} {year_int}"

        vals_row = df_values.iloc[frame_idx]
        ranks_row = df_ranks_smooth.iloc[frame_idx]
        deltas_row = df_deltas_smooth.iloc[frame_idx]

        visible = ranks_row[ranks_row >= min_visible_rank - 0.7].dropna()
        max_val = max(vals_row.max(), 10.0)

        x_max = max_val * 1.35
        y_min, y_max = min_visible_rank - 0.65, max_rank + 0.65
        ax.set_xlim(0, x_max)
        ax.set_ylim(y_min, y_max)

        ax.xaxis.grid(True, color='#1e293b', linestyle='--', linewidth=1.0, alpha=0.75, zorder=0)
        ax.set_axisbelow(True)

        cx_right = cy * (x_max / (y_max - y_min)) * (ax_h_in / ax_w_in) * 0.75
        cx_left = cx_right * 0.15
        dx_3d = max_val * 0.012
        dy_3d = 0.065
        heat_global = (frame_idx * 0.025) % 1.0

        for country, smooth_y in visible.items():
            val = vals_row[country]
            if pd.isna(val) or val <= 0:
                continue

            alpha = 1.0
            if smooth_y < min_visible_rank:
                alpha = max(0.0, min(1.0, (smooth_y - (min_visible_rank - 0.7)) / 0.7))

            norm_rank = np.clip((smooth_y - min_visible_rank) / max(1, top_n - 1), 0, 1)
            rank_num = max(1, min(top_n, int(round(max_rank - smooth_y + 1))))
            y0 = smooth_y - bar_h / 2.0
            d_rate = float(deltas_row[country])

            vis_val = max(val, max_val * 0.055) + (max_val * 0.06) * ((val / max_val) ** 0.45)

            # 1. Heavy 3D Cast Shadow
            shadow_verts = make_forged_billet_polygon(
                dx_3d * 1.4, y0 - dy_3d * 1.45, vis_val, bar_h, cx_left, cx_right, cy
            )
            shadow_poly = Polygon(
                shadow_verts, closed=True, facecolor='#030407', alpha=0.88 * alpha, edgecolor='none', zorder=2
            )
            ax.add_patch(shadow_poly)

            # 2. 3D Extruded Bottom-Right Forged Slag/Gunmetal Block
            side_color = '#7c2d12' if d_rate > 0.025 else '#1e293b'
            side_verts = make_forged_billet_polygon(
                dx_3d * 0.75, y0 - dy_3d * 0.75, vis_val, bar_h, cx_left, cx_right, cy
            )
            side_poly = Polygon(
                side_verts, closed=True, facecolor=side_color, edgecolor='#475569',
                linewidth=0.8, alpha=0.95 * alpha, zorder=2.5
            )
            ax.add_patch(side_poly)

            # 3. Main Chamfered 3D Steel Billet with Brushed Steel -> Molten Orange Gradient
            bar_verts = make_forged_billet_polygon(0, y0, vis_val, bar_h, cx_left, cx_right, cy)
            clip_poly = Polygon(bar_verts, closed=True, facecolor='none', edgecolor='none', zorder=3)
            ax.add_patch(clip_poly)

            tex = build_molten_steel_3d_texture(
                norm_rank, d_rate, heat_phase=heat_global - norm_rank * 0.35, alpha=alpha
            )
            im = ax.imshow(
                tex, extent=[0, vis_val, y0, y0 + bar_h],
                aspect='auto', origin='lower', interpolation='bicubic', zorder=3.5
            )
            im.set_clip_path(clip_poly)

            # 4. Crisp Metallic / Molten Rim Outline
            rim_color = '#fdba74' if (d_rate > 0.025 or rank_num <= 2) else '#94a3b8'
            rim_poly = Polygon(
                bar_verts, closed=True, facecolor='none',
                edgecolor=rim_color, linewidth=1.15, alpha=0.80 * alpha, zorder=4.5
            )
            ax.add_patch(rim_poly)

            # 5. Rank Badge
            rank_color = '#fb923c' if rank_num <= 3 else '#64748b'
            ax.text(
                -0.62, smooth_y, f"#{rank_num:02d}",
                transform=ax.get_yaxis_transform(),
                color=rank_color, fontsize=10.5, fontweight='bold', fontfamily='DejaVu Sans Mono',
                va='center', ha='left', alpha=alpha, zorder=6, clip_on=False
            )

            # 6. Country Name
            ax.text(
                -0.165, smooth_y, country,
                transform=ax.get_yaxis_transform(),
                color='#f1f5f9', fontsize=12.0, fontweight='bold', fontfamily='DejaVu Sans',
                va='center', ha='right', alpha=alpha, zorder=6, clip_on=False
            )

            # 7. Forged Flag
            if country in flags:
                imagebox = OffsetImage(flags[country], zoom=0.44, alpha=alpha)
                ab = AnnotationBbox(
                    imagebox, (-0.078, smooth_y),
                    xycoords=('axes fraction', 'data'),
                    frameon=False,
                    box_alignment=(0.5, 0.5),
                    zorder=5,
                    annotation_clip=False
                )
                ax.add_artist(ab)

            # 8. Value Label in Mt
            if d_rate > 0.025:
                tag = " ▲"
                lbl_col = '#fed7aa'
            elif d_rate < -0.012:
                tag = " ▼"
                lbl_col = '#94a3b8'
            else:
                tag = ""
                lbl_col = '#e2e8f0'

            ax.text(
                vis_val + dx_3d + max_val * 0.018, smooth_y, f"{val:,.1f} Mt{tag}",
                color=lbl_col, fontsize=11.5, fontweight='bold', fontfamily='DejaVu Sans Mono',
                va='center', ha='left', alpha=alpha, zorder=6
            )

        ax.set_yticks([])
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('#f97316')
        ax.spines['left'].set_linewidth(1.6)
        ax.spines['bottom'].set_color('#334155')
        ax.tick_params(axis='x', colors='#94a3b8', labelsize=9.5)
        ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, pos: f"{int(x)}Mt"))

        # Industrial Foundry HUD Box in bottom-right corner
        hud_box = FancyBboxPatch(
            (0.46, 0.025), 0.50, 0.15,
            boxstyle="round,pad=0.015,rounding_size=0.016",
            transform=ax.transAxes,
            facecolor='#161b26', edgecolor='#f97316', linewidth=1.6, alpha=0.95, zorder=5
        )
        ax.add_patch(hud_box)

        ax.text(
            0.93, 0.125, f"{year_int}", transform=ax.transAxes,
            color='#ffffff', fontsize=38, fontweight='bold', fontfamily='DejaVu Sans Mono',
            ha='right', va='center', zorder=6
        )
        ax.text(
            0.93, 0.075, f"{date_str}", transform=ax.transAxes,
            color='#fb923c', fontsize=13.5, fontweight='bold', fontfamily='DejaVu Sans Mono',
            ha='right', va='center', zorder=6
        )
        total_mt = float(vals_row.dropna().sum())
        ax.text(
            0.93, 0.043, f"WORLD OUTPUT: {total_mt:,.0f} Mt", transform=ax.transAxes,
            color='#cbd5e1', fontsize=8.8, fontweight='bold', fontfamily='DejaVu Sans Mono',
            ha='right', va='center', zorder=6
        )

        if frame_idx % 120 == 0 or frame_idx == TOTAL_FRAMES - 1:
            pct = int((frame_idx + 1) / TOTAL_FRAMES * 100)
            print(f"    Rendering progress: {pct}% ({frame_idx + 1}/{TOTAL_FRAMES} frames)")

    temp_video = os.path.join(TEMP_DIR, "silent_steel_video.mp4")
    writer = animation.FFMpegWriter(fps=FPS, codec='libx264', bitrate=5500, extra_args=['-pix_fmt', 'yuv420p'])
    anim = animation.FuncAnimation(fig, update, frames=TOTAL_FRAMES, interval=1000 / FPS, repeat=False)
    anim.save(temp_video, writer=writer)
    plt.close(fig)

    print(" -> Mixing audio track and encoding final MP4...")
    subprocess.check_call([
        ffmpeg_exe, "-y",
        "-i", temp_video,
        "-i", audio_path,
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        FINAL_OUTPUT
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(f" -> SUCCESS! Final video saved as: {FINAL_OUTPUT}")


if __name__ == "__main__":
    if "--worker" in sys.argv:
        run_worker()
    else:
        run_bootstrap()
