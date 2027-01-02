"""Składa klatki PROMOCJA: kolor + cień, zapis MOV (ProRes 4444 z alfą), WebM i MP4 na zielonym tle. python3 promo_koniec.py katalog wyj"""
import sys, glob, os, subprocess, numpy as np; from PIL import Image
K, W = sys.argv[1:3]; T = K + "_k"; os.makedirs(T, exist_ok=True)
for i, f in enumerate(sorted(glob.glob(K + "/*.png"))):
    a = np.asarray(Image.open(f)).astype("f4") / 255; c, al = a[..., :3], a[..., 3:]; l = (c @ np.array([.3, .59, .11]))[..., None]; c = (l + (c - l) * 1.30).clip(0, 1); c = c + .10 * (c - .5) * (1 - abs(2 * c - 1)); Image.fromarray((np.concatenate([c.clip(0, 1), al], 2) * 255).round().astype("u1"), "RGBA").save(f"{T}/{i:04d}.png")
if W != "-":
    I = ["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", T + "/%04d.png"]; im = Image.open(T + "/0000.png").size
    subprocess.run(I + ["-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-alpha_bits", "16", "-vendor", "apl0", "-qscale:v", "9", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", W + ".mov"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=0x00FF00:s=%dx%d:r=30" % im] + I[4:] + ["-filter_complex", "[0][1]overlay=shortest=1,format=yuv420p", "-c:v", "libx264", "-crf", "12", "-movflags", "+faststart", W + "_ZIELONE_TLO.mp4"], check=True)
