import sys
from PIL import Image
a, b = [Image.open(p).convert('RGB').crop((120, 205, 340, 232)).tobytes() for p in sys.argv[1:3]]
sys.exit(0 if a == b else 1)
