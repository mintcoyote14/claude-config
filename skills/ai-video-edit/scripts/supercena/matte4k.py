import cv2, numpy as np, subprocess, sys, os
FF = r"C:\Program Files\FFmpeg\bin\ffmpeg.exe"
out = sys.argv[1]
if os.path.exists(out): sys.exit("exists")
W, H = 3840, 2160
M = np.load("M.npy")
wr = subprocess.Popen([FF, "-v", "error", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                       "-c:v", "prores_ks", "-profile:v", "3", "-pix_fmt", "yuv422p10le", out], stdin=subprocess.PIPE)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))
for i in range(M.shape[0]):
    m = cv2.resize(cv2.GaussianBlur(M[i].astype(np.float32) / 255, (0, 0), 0.9), (W, H), interpolation=cv2.INTER_CUBIC)
    m = (m > 0.42).astype(np.float32)
    m = cv2.dilate(m, k)                      # a bit wider than the v7 fill so the card edge is inside
    a = cv2.GaussianBlur(m, (0, 0), 3.0)
    wr.stdin.write((np.clip(a, 0, 1) * 255).astype(np.uint8).tobytes())
wr.stdin.close(); wr.wait(); print("done", out)
