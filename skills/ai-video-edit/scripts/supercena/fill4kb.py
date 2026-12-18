import cv2, numpy as np, subprocess, sys, os
FF = r"C:\Program Files\FFmpeg\bin\ffmpeg.exe"
src, out = sys.argv[1], sys.argv[2]
if os.path.exists(out): sys.exit("exists")
W, H = 3840, 2160
M = np.load("M.npy")                          # 97 x 480 x 854, from the v1 draft
ochre = np.array([12, 67, 115], np.float32)   # BGR of the lit yellow labels in the plate
ref_l = 65.0
rd = subprocess.Popen([FF, "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen([FF, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                       "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p",
                       "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
rng = np.random.default_rng(7)
for i in range(M.shape[0]):
    buf = rd.stdout.read(W * H * 3)
    f = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
    m = cv2.resize(cv2.GaussianBlur(M[i].astype(np.float32) / 255, (0, 0), 0.9), (W, H), interpolation=cv2.INTER_CUBIC)
    m = (m > 0.42).astype(np.float32); m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    # smooth brightness of the original label face (normalized blur inside the mask, removes the digits)
    lum = f.mean(2)
    num = cv2.GaussianBlur(lum * m, (0, 0), 30); den = cv2.GaussianBlur(m, (0, 0), 30) + 1e-4
    shade = np.clip((num / den) / ref_l, 0.55, 1.15)
    fill = ochre[None, None, :] * shade[..., None]
    fill += rng.normal(0, 2.0, fill.shape).astype(np.float32)
    a = cv2.GaussianBlur(m, (0, 0), 3.0)[..., None]
    o = f * (1 - a) + fill * a
    wr.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    if i in (40, 62, 84, 96):
        cv2.imwrite(f"fill4kb_f{i:03d}.jpg", cv2.resize(np.clip(o, 0, 255).astype(np.uint8), (1920, 1080)), [cv2.IMWRITE_JPEG_QUALITY, 92])
        cv2.imwrite(f"fill4kb_crop_f{i:03d}.png", np.clip(o, 0, 255).astype(np.uint8)[700:1300, 1900:3100])
wr.stdin.close(); wr.wait(); rd.wait()
print("done", out)
