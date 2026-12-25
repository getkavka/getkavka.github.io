"""Render both press films on macOS with Pillow, rsvg-convert and FFmpeg."""
from io import BytesIO
from pathlib import Path
from subprocess import Popen, PIPE, check_output

from PIL import Image, ImageDraw, ImageFont, ImageFilter

PUBLIC = Path(__file__).resolve().parents[1] / 'src/public'
SIZE = (1920, 1080)
FPS = 24
INK = '#241e40'
BIRD = Image.open(BytesIO(check_output(['rsvg-convert', '-w', '108', PUBLIC / 'media/kavka.svg'])))

# Screen crops and focus areas in source pixels. The calendar, deadline and
# forecast all come from the same fictional library as the Watch summary.
SCENES = [
    ('watch-renewals', 'Apple Watch', '#ffce63', None, 570, 138, None,
     ('What renews\ntoday?', 'Cove Cinema  ·  $15.99'),
     ('Co odnawia się\ndzisiaj?', 'Cove Cinema  ·  49,99 zł')),
    ('ipad-calendar', 'iPad', '#cfeae0', (1536, 144, 2260, 1000), 748, 32, (17, 172, 704, 302),
     ('The next\n30 days', '$232.46 in scheduled payments'),
     ('Najbliższe\n30 dni', 'Opłaty na łączną kwotę 744,79 zł')),
    ('iphone-deadline', 'iPhone', '#e7def9', (0, 591, 976, 1864), 680, 36, (37, 899, 939, 1147),
     ('Contract ends\nApril 2.', 'Give notice by March 3.'),
     ('Koniec umowy:\n2 kwietnia', 'Złóż wypowiedzenie do 3 marca.')),
    ('mac-insights', 'Mac', '#ffdfbe', (287, 107, 1207, 1027), 842, 32, (14, 775, 899, 880),
     ('The next\n12 months', '$1,597.52 in projected payments'),
     ('Najbliższe\n12 miesięcy', 'Prognoza opłat: 4 118,69 zł')),
]


def label(draw, xy, text, size, face='Georgia Bold.ttf', color=INK):
    draw.text(xy, text, font=ImageFont.truetype(face, size), fill=color, anchor='lm')


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def scene(folder, index, spec):
    name, device, tint, crop, width, radius, focus, en, pl = spec
    title, detail = pl if folder.name == 'pl' else en
    base = Image.new('RGB', SIZE, '#f9f5eb')
    draw = ImageDraw.Draw(base)
    draw.ellipse((936, -80, 2180, 1164), fill=tint)
    base.paste(BIRD, (104, 84), BIRD)
    label(draw, (228, 135), 'Kavka', 68)
    label(draw, (112, 325), device, 41, 'Arial Bold.ttf', '#634696')
    for i, line in enumerate(title.splitlines()):
        label(draw, (105, 467 + i * 122), line, 98)
    label(draw, (112, 752), detail, 48, 'Arial.ttf')

    screen = Image.open(folder / f'{name}.png').convert('RGB')
    if crop:
        screen = screen.crop(crop)
    if name == 'iphone-deadline':
        # The crop starts just below the icon. Add room above the gym name.
        padded = Image.new('RGB', (screen.width, screen.height + 44), screen.getpixel((4, 4)))
        padded.paste(screen, (0, 44))
        screen = padded
    scale = width / screen.width
    height = round(screen.height * scale)
    screen = screen.resize((width, height), Image.Resampling.LANCZOS)
    bezel = 18 if not crop else 0
    size = (width + 2 * bezel, height + 2 * bezel)
    if bezel:
        tile = Image.new('RGB', size, '#29282c')
        display = Image.new('L', screen.size)
        ImageDraw.Draw(display).rounded_rectangle((0, 0, width-1, height-1), radius, fill=255)
        tile.paste(screen, (bezel, bezel), display)
    else:
        tile = screen
    mask = Image.new('L', size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0]-1, size[1]-1), radius + bezel, fill=255)
    shadow = Image.new('L', (size[0]+180, size[1]+180))
    shadow.paste(mask, (90, 90))
    shadow = shadow.filter(ImageFilter.GaussianBlur(34)).point(lambda v: v * .18)
    x, y = 1410 - size[0] // 2, 540 - size[1] // 2
    for n in range(108):
        t = n / FPS
        top = y + round(64 * (1 - ease(t / .6)) - 16 * ease(t / 4.5))
        frame = base.copy()
        frame.paste(INK, (x-90, top-65, x-90+shadow.width, top-65+shadow.height), shadow)
        frame.paste(tile, (x, top), mask)
        pen = ImageDraw.Draw(frame)
        if focus and t > .75:
            a, b, c, d = [round(coord * scale) for coord in focus]
            pen.rounded_rectangle((x+a, top+b, x+c, top+d), 18, outline='#714db1', width=round(6 * ease((t-.75)/.35)))
        for step in range(4):
            left = 112 + step * 126
            pen.rounded_rectangle((left, 939, left+108, 947), 4, '#dcd6cf')
            progress = min(1, max(0, index - step + (n+1)/108))
            if progress:
                pen.rounded_rectangle((left, 939, left+round(108*progress), 947), 4, INK)
        yield frame


def render(folder):
    command = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
               '-s', '1920x1080', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264',
               '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', folder / 'kavka.mp4']
    with Popen(command, stdin=PIPE) as encoder:
        previous = None
        for i, spec in enumerate(SCENES):
            for n, frame in enumerate(scene(folder, i, spec)):
                if previous and n < 8:
                    frame = Image.blend(previous, frame, ease((n+1)/8))
                encoder.stdin.write(frame.tobytes())
            previous = frame
        end = Image.open(folder / 'kavka.png').convert('RGB').resize(SIZE, Image.Resampling.LANCZOS)
        still = end.tobytes()
        for n in range(2 * FPS):
            encoder.stdin.write(Image.blend(previous, end, ease((n+1)/10)).tobytes() if n < 10 else still)
    if encoder.returncode:
        raise SystemExit(encoder.returncode)


for locale in ('en', 'pl'):
    render(PUBLIC / 'press' / locale)
