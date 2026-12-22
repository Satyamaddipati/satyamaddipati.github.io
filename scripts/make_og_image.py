"""Render the 1200x630 social-sharing card to assets/images/og-card.png.

Development-only helper (needs Pillow and macOS system fonts). The PNG is
committed, so the site itself has no build-time image dependency.
Run: python3 scripts/make_og_image.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = Path('/System/Library/Fonts')
PAPER, INK, MUTED, ACCENT, LINE = '#F2E8D8', '#1F1A16', '#5F4A38', '#8A430F', '#D9C7A8'


def font(name, size, index=0):
    for base in (FONTS / 'Supplemental', FONTS):
        path = base / name
        if path.exists():
            return ImageFont.truetype(str(path), size, index=index)
    raise SystemExit(f'Font not found: {name}')


serif = lambda s: font('Iowan Old Style.ttc', s)
mono = lambda s: font('Menlo.ttc', s)

img = Image.new('RGB', (1200, 630), PAPER)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 1200, 10], fill=ACCENT)
d.text((72, 78), 'BACKEND & AI SYSTEMS ENGINEER  ·  M.S. COMPUTER SCIENCES, UW–MADISON', font=mono(22), fill=ACCENT)
d.text((70, 128), 'Satya Bhargav Maddipati', font=serif(78), fill=INK)
d.text((72, 246), 'Backend software engineer who builds', font=serif(40), fill=INK)
d.text((72, 298), 'production AI systems. Seeking roles from mid-2027.', font=serif(40), fill=INK)
d.line([72, 392, 1128, 392], fill=LINE, width=2)
stats = [('50K+', 'users served by a', 'production RAG assistant'), ('0.8 s', 'p95 latency at', '99.5% uptime'),
         ('35%', 'less manual review,', 'agentic claims workflows'), ('2M+', 'customer records behind', 'a recommendation engine')]
for i, (big, a, b) in enumerate(stats):
    x = 72 + i * 270
    d.text((x, 420), big, font=serif(56), fill=INK)
    d.text((x, 496), a, font=mono(17), fill=MUTED)
    d.text((x, 520), b, font=mono(17), fill=MUTED)
d.text((72, 574), 'satyamaddipati.github.io', font=mono(20), fill=ACCENT)
out = ROOT / 'assets/images/og-card.png'
img.save(out, optimize=True)
print('wrote', out.relative_to(ROOT), out.stat().st_size, 'bytes')
