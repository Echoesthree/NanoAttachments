# -*- coding: utf-8 -*-
"""纳米配件 Mod 封面 v2：浅蓝底 简约风"""
from PIL import Image, ImageDraw, ImageFont
import os, math

W, H = 256, 256
# 浅蓝色背景
bg = (176, 216, 240)
img = Image.new('RGB', (W, H), bg)
draw = ImageDraw.Draw(img)

# 字体
font_paths = ['C:/Windows/Fonts/msyh.ttc', 'C:/Windows/Fonts/simhei.ttf',
              'C:/Windows/Fonts/arial.ttf', 'C:/Windows/Fonts/arialbd.ttf']
title_font = sub_font = None
for p in font_paths:
    if os.path.exists(p):
        try:
            title_font = ImageFont.truetype(p, 26)
            sub_font = ImageFont.truetype(p, 13)
            break
        except Exception:
            pass
if title_font is None:
    title_font = sub_font = ImageFont.load_default()

# 简约元素：中央一个细线六边形 + 中心点（深蓝色）
navy = (40, 90, 140)
cx, cy = 128, 142
r = 30
pts = [(cx + r * math.cos(math.radians(60 * i - 90)), cy + r * math.sin(math.radians(60 * i - 90))) for i in range(6)]
for i in range(6):
    draw.line([pts[i], pts[(i + 1) % 6]], fill=navy, width=2)
draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=navy)

# 中文标题（深蓝）
cn_text = "纳米配件"
bbox = draw.textbbox((0, 0), cn_text, font=title_font)
x = (W - (bbox[2] - bbox[0])) // 2
draw.text((x, 40), cn_text, fill=(30, 70, 115), font=title_font)

# 英文副标题（深灰蓝）
en_text = "Nano Attachments"
bbox = draw.textbbox((0, 0), en_text, font=sub_font)
x = (W - (bbox[2] - bbox[0])) // 2
draw.text((x, 80), en_text, fill=(70, 105, 140), font=sub_font)

out = 'C:/Users/xyx/.openclaw/workspace/NanoAttachments/preview.png'
img.save(out, 'PNG')
game = 'C:/Program Files (x86)/Steam/steamapps/common/Escape from Duckov/Duckov_Data/Mods/NanoAttachments/preview.png'
img.save(game, 'PNG')
print('OK:', out, img.size)
