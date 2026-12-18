import cv2, numpy as np, os, sys
R = r"X:/BiedronkaMojaMaWiecej2027_233050/vfx/shots/PRODUCTION/MOJA_MA_GROCERIES/groc0090/source/ref"
out = os.path.join(R, "groc0090_orig_labels_crop_f084_supercena_c.png")
if os.path.exists(out): sys.exit("exists")
c = cv2.imread(os.path.join(R, "groc0090_orig_yellow_labels_crop_f084.png")).astype(np.float32)
tag = cv2.imread(r"X:/BiedronkaMojaMaWiecej2027_233050/vfx/shots/PRODUCTION/MOJA_MA_HOME_CARE/home0210/source/ref/supercena_tag_100x39.png").astype(np.float32)
th, tw = tag.shape[:2]
b, g, r = tag[..., 0], tag[..., 1], tag[..., 2]
yellow = (((r + g + b) / 3 > 110) & ~((r > 150) & (g < 90))).astype(np.float32)
red = ((r > 150) & (g < 90)).astype(np.float32)
quads = [np.float32([[118, 52], [287, 88], [295, 172], [122, 131]]),
         np.float32([[376, 112], [575, 152], [580, 243], [385, 199]])]
res = c.copy()
for q in quads:
    m = np.zeros(c.shape[:2], np.uint8); cv2.fillConvexPoly(m, q.astype(np.int32), 255)
    px = c[m > 0]; L = px.sum(1)
    face = np.median(px[L > np.percentile(L, 55)], 0)          # BGR of the lit label face
    dark = face * 0.30
    rcol = np.array([face[0] * 0.45, face[1] * 0.45, face[2] * 1.0])  # muted red, same light
    graded = dark[None, None, :] * np.ones_like(tag)
    graded = graded * (1 - yellow[..., None]) + face[None, None, :] * yellow[..., None]
    graded = graded * (1 - red[..., None]) + rcol[None, None, :] * red[..., None]
    # light falloff inside the label as in the plate: brightness along x from the original face
    H = cv2.getPerspectiveTransform(np.float32([[0, 0], [tw, 0], [tw, th], [0, th]]), q)
    warped = cv2.warpPerspective(graded, H, (c.shape[1], c.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    mask = cv2.warpPerspective(np.ones((th, tw), np.float32), H, (c.shape[1], c.shape[0]))
    # local brightness of the original face (big blur of the label) -> keep its gradient
    lum = cv2.GaussianBlur(c.mean(2), (0, 0), 12); fl = np.median(lum[m > 0])
    shade = np.clip(lum / max(fl, 1), 0.75, 1.2)[..., None]
    warped = warped * shade
    warped = cv2.GaussianBlur(warped, (0, 0), 2.2)
    mask = cv2.GaussianBlur(mask, (0, 0), 1.0)[..., None]
    res = res * (1 - mask) + warped * mask
res += np.random.default_rng(5).normal(0, 1.8, res.shape)
cv2.imwrite(out, np.clip(res, 0, 255).astype(np.uint8))
cv2.imwrite("still_supercena_preview.png", cv2.resize(np.clip(res, 0, 255).astype(np.uint8), None, fx=1.5, fy=1.5))
print(out)
