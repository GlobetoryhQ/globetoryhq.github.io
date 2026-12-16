# Ícono 1024x1024 de la app de TikTok de Globetory HQ: degradado azul océano a verde, círculo blanco con "G" y texto "GLOBETORY".
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = 1024; F = 'C:/Windows/Fonts/'
bg = Image.new('RGB', (S, S)); d = ImageDraw.Draw(bg)
for y in range(S):
    t = y / S; d.line([(0, y), (S, y)], fill=(int(10 + 20 * t), int(80 + 90 * t), int(170 - 60 * t)))
mask = Image.new('L', (S, S), 0); m = ImageDraw.Draw(mask)
m.ellipse([292, 130, 732, 570], fill=255)
m.text((S / 2, 350), 'G', font=ImageFont.truetype(F + 'ariblk.ttf', 300), anchor='mm', fill=0)
m.text((S / 2, 800), 'GLOBETORY', font=ImageFont.truetype(F + 'ariblk.ttf', 105), anchor='mm', fill=255)
sh = mask.filter(ImageFilter.GaussianBlur(18)).point(lambda v: v * 0.5)
bg.paste(Image.new('RGB', (S, S), (5, 30, 40)), (14, 14), sh); bg.paste(Image.new('RGB', (S, S), (255, 255, 255)), (0, 0), mask)
bg.save(sys.argv[1]); assert Image.open(sys.argv[1]).size == (S, S)
