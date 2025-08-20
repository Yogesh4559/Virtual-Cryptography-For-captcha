import os
from config import CAPTCHAConfig, OUT_DIR
from captcha_generator import random_text, render_captcha, to_binary
from visual_crypto import visual_crypto_split, overlay_shares

def main():
    cfg = CAPTCHAConfig()
    text = random_text(cfg)
    print(f"[INFO] Generated CAPTCHA Text: {text}")

    # 1) CAPTCHA image
    captcha_img = render_captcha(text, cfg)

    # 2) Binarize
    binary_img = to_binary(captcha_img, cfg.threshold)

    # 3) Visual cryptography shares
    shareA, shareB = visual_crypto_split(binary_img, cfg)

    # 4) Overlay preview
    stacked = overlay_shares(shareA, shareB)

    os.makedirs(OUT_DIR, exist_ok=True)
    captcha_img.save(os.path.join(OUT_DIR, "captcha.png"))
    binary_img.save(os.path.join(OUT_DIR, "captcha_binary.png"))
    shareA.save(os.path.join(OUT_DIR, "shareA.png"))
    shareB.save(os.path.join(OUT_DIR, "shareB.png"))
    stacked.save(os.path.join(OUT_DIR, "stacked.png"))

    print(f"[INFO] Saved images to: {OUT_DIR}")

if __name__ == "__main__":
    main()
