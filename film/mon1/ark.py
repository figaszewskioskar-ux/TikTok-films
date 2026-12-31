"""python3 ark.py kolumny szer plik…  → scratchpad/x.png"""
import sys; from PIL import Image
k, w = int(sys.argv[1]), int(sys.argv[2]); A = [Image.open(f'proby/{q}.png').convert('RGB') for q in sys.argv[3:]]; h = w * 16 // 9; o = Image.new('RGB', (k * w, -(-len(A) // k) * h)); [o.paste(a.resize((w, h), Image.LANCZOS), (i % k * w, i // k * h)) for i, a in enumerate(A)]; o.save('/tmp/claude-0/s/730368322119/scratchpad/x.png')
