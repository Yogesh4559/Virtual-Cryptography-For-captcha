import random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from config import CAPTCHAConfig

def random_text(cfg: CAPTCHAConfig) -> str:
    return ''.join(random.choice(cfg.text_charset) for _ in range(cfg.length))

def _load_font(cfg: CAPTCHAConfig) -> ImageFont.FreeTypeFont:
    # Try a provided font path, then a common fallback, else default
    if cfg.font_path:
        try:
            return ImageFont.truetype(cfg.font_path, cfg.font_size)
        except Exception:
            pass
    try:
        return ImageFont.truetype("DejaVuSans-Bold.ttf", cfg.font_size)
    except Exception:
        return ImageFont.load_default()

def render_captcha(text: str, cfg: CAPTCHAConfig) -> Image.Image:
    img = Image.new("RGB", (cfg.width, cfg.height), cfg.bg_color)
    draw = ImageDraw.Draw(img)
    font = _load_font(cfg)

    # ✅ Pillow >=10: use textbbox (with fallback)
    try:
        bbox = draw.textbbox((0, 0), text, font=font)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
    except Exception:
        # very old Pillow fallback
        text_w, text_h = draw.textsize(text, font=font)

    x = (cfg.width - text_w) // 2
    y = (cfg.height - text_h) // 2
    draw.text((x, y), text, font=font, fill=cfg.fg_color)

    # Noise: lines
    for _ in range(cfg.noise_lines):
        x1, y1 = random.randint(0, cfg.width), random.randint(0, cfg.height)
        x2, y2 = random.randint(0, cfg.width), random.randint(0, cfg.height)
        draw.line((x1, y1, x2, y2), fill=cfg.fg_color, width=1)

    # Noise: dots
    for _ in range(cfg.noise_dots):
        draw.point(
            (random.randint(0, cfg.width - 1), random.randint(0, cfg.height - 1)),
            fill=cfg.fg_color
        )

    if cfg.blur_radius > 0:
        img = img.filter(ImageFilter.GaussianBlur(cfg.blur_radius))

    return img

def to_binary(img: Image.Image, threshold: int) -> Image.Image:
    """
    Return strictly black/white L-mode image with values {0,255}.
    0 = black (foreground), 255 = white (background)
    """
    gray = img.convert("L")
    arr = np.array(gray)
    bw = np.where(arr < threshold, 0, 255).astype(np.uint8)
    return Image.fromarray(bw, mode="L")
