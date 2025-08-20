import random
import numpy as np
from PIL import Image
from config import CAPTCHAConfig

def _two_by_two_patterns():
    positions = [(0, 0), (0, 1), (1, 0), (1, 1)]
    patterns = []
    for i in range(4):
        for j in range(i + 1, 4):
            g = np.zeros((2, 2), dtype=np.uint8)
            (r1, c1) = positions[i]
            (r2, c2) = positions[j]
            g[r1, c1] = 1
            g[r2, c2] = 1
            patterns.append(g)
    return patterns  # 6 patterns

def visual_crypto_split(binary_img: Image.Image, cfg: CAPTCHAConfig):
    w, h = binary_img.size
    out_w, out_h = w * 2, h * 2

    shareA = np.ones((out_h, out_w), dtype=np.uint8) * 255
    shareB = np.ones((out_h, out_w), dtype=np.uint8) * 255

    src = np.array(binary_img, dtype=np.uint8)
    patterns = _two_by_two_patterns()

    for y in range(h):
        for x in range(w):
            is_white = (src[y, x] == 255)
            p = random.choice(patterns)

            if is_white:
                pA, pB = p, p
            else:
                pA, pB = p, 1 - p

            oy, ox = y * 2, x * 2
            blockA = np.where(pA == 1, 0, 255).astype(np.uint8)
            blockB = np.where(pB == 1, 0, 255).astype(np.uint8)

            shareA[oy:oy + 2, ox:ox + 2] = blockA
            shareB[oy:oy + 2, ox:ox + 2] = blockB

    return Image.fromarray(shareA, mode="L"), Image.fromarray(shareB, mode="L")

def overlay_shares(shareA: Image.Image, shareB: Image.Image):
    """
    Simulate stacking: black is dominant.
    """
    a = np.array(shareA, dtype=np.uint8)
    b = np.array(shareB, dtype=np.uint8)
    stacked = np.minimum(a, b)
    return Image.fromarray(stacked, mode="L")
