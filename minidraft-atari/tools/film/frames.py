import re, sys
FRAME = re.compile(rb'00dc.{4}\x89PNG\r\n', re.S)
class Frames:
    """counts the video frames of a growing Hatari AVI (PNG codec). Chunk sizes are filled in late, so they aren't used."""
    def __init__(self, path):
        self.path = path; self.off = 0; self.n = 0
    def count(self):
        try:
            with open(self.path, 'rb') as f:
                f.seek(self.off); d = f.read()
        except FileNotFoundError:
            return 0
        last = 0
        for m in FRAME.finditer(d):
            self.n += 1; last = m.end()
        self.off += last
        return self.n
if __name__ == '__main__':
    print(Frames(sys.argv[1]).count())
