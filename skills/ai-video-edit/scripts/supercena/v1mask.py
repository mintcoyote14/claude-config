import cv2, numpy as np, subprocess, sys
FF = r"C:\Program Files\FFmpeg\bin\ffmpeg.exe"
src, v1 = sys.argv[1], sys.argv[2]
W, H, N = 854, 480, 97
def frames(path):
    p = subprocess.run([FF, "-v", "error", "-i", path, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
S, A = frames(src), frames(v1)
print(S.shape, A.shape)
np.save("S.npy", S); np.save("A.npy", A)
masks = []
for i in range(N):
    s = S[i].astype(np.int16); a = A[i].astype(np.int16)
    hs = cv2.cvtColor(A[i], cv2.COLOR_BGR2HSV)
    yel = (hs[..., 0] >= 12) & (hs[..., 0] <= 35) & (hs[..., 1] > 120) & (hs[..., 2] > 150)
    brighter = (a.sum(2) - s.sum(2)) > 90
    m = (yel & brighter).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    masks.append(m)
M = np.stack(masks); np.save("M.npy", M)
for f in (40, 62, 84, 96):
    vis = S[f].copy(); ov = vis.copy(); ov[M[f] > 0] = (255, 0, 255)
    vis = cv2.addWeighted(vis, 0.5, ov, 0.5, 0)
    cv2.imwrite(f"mask_f{f:03d}.png", np.vstack([S[f], vis]))
print("coverage %", [round(float((M[f] > 0).mean() * 100), 2) for f in range(0, 97, 8)])
