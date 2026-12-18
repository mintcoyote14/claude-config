import cv2, numpy as np, subprocess
M = np.load("M.npy"); S = np.load("S.npy"); N = len(M)
ref = 84
n, lab, st, _ = cv2.connectedComponentsWithStats((M[ref] > 0).astype(np.uint8))
quads = []
for c in (16, 17):
    x, y, w, h = st[c][:4]
    quads.append(np.float32([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]).reshape(-1, 1, 2))
orb = cv2.ORB_create(3000)
g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in S]
kp = [orb.detectAndCompute(im, None) for im in g]
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
def H(a, b):
    ka, da = kp[a]; kb, db = kp[b]
    if da is None or db is None: return None
    m = bf.match(da, db)
    if len(m) < 25: return None
    pa = np.float32([ka[x.queryIdx].pt for x in m]); pb = np.float32([kb[x.trainIdx].pt for x in m])
    Hm, inl = cv2.findHomography(pa, pb, cv2.RANSAC, 3.0)
    return Hm if inl is not None and inl.sum() > 20 else None
pos = {ref: quads}
for rng, d in ((range(ref + 1, N), -1), (range(ref - 1, -1, -1), 1)):
    for i in rng:
        Hm = H(i + d, i)
        if Hm is None: print("lost at", i); break
        pos[i] = [cv2.perspectiveTransform(q, Hm) for q in pos[i + d]]
drop = np.zeros_like(M); M2 = M.copy(); log = {}
for i in range(N):
    m = (M[i] > 0).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    reg = np.zeros_like(m)
    for q in pos.get(i, []):
        cv2.fillConvexPoly(reg, q.reshape(-1, 2).astype(np.int32), 1)
    reg = cv2.dilate(reg, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    cnt = 0
    for c in range(1, n):
        x, y, w, h, a = st[c]
        comp = lab == c
        inside = (comp & (reg > 0)).sum() / a
        thin = w < 0.8 * h
        if inside > 0.5 or thin:
            drop[i][comp] = 255; cnt += 1
    log[i] = cnt
M2[drop > 0] = 0
np.save("M2.npy", M2); np.save("drop2.npy", drop)
print("tracked frames", min(pos), max(pos), "dropped per frame", [log[i] for i in range(0, N, 6)])
FF = r"C:\Program Files\FFmpeg\bin\ffmpeg.exe"
for f in (30, 45, 55, 65, 75, 84, 96):
    p = subprocess.run([FF, "-v", "error", "-i", r"X:/BiedronkaMojaMaWiecej2027_233050/vfx/shots/PRODUCTION/MOJA_MA_GROCERIES/groc0090/genai/MG090_cena_4k_v7.mov", "-vf", f"select=eq(n\\,{f}),scale=854:480", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    t = np.frombuffer(p, np.uint8).reshape(480, 854, 3).copy()
    t[drop[f] > 0] = (0, 0, 255)
    t[cv2.Canny(M2[f], 50, 150) > 0] = (255, 0, 255)
    cv2.imwrite(f"drop2_f{f:03d}.png", cv2.resize(t, (1708, 960)))
