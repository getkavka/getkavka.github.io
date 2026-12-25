"""Render 4K60 press films on macOS with Pillow, rsvg-convert and FFmpeg.

For private launch masters pass --bezels DIR containing the four original PNGs
from https://developer.apple.com/design/resources/#product-bezels and --output DIR.
"""
from argparse import ArgumentParser
from io import BytesIO
from pathlib import Path
from subprocess import PIPE, Popen, check_output
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont, ImageOps

PUBLIC = Path(__file__).resolve().parents[1] / 'src/public'
SIZE = (3840, 2160)
FPS = 60
INK = '#241e40'
BIRD = Image.open(BytesIO(check_output(['rsvg-convert', '-w', '216', PUBLIC / 'media/kavka.svg'])))

# Native display apertures in Apple's transparent PNG files.
FRAMES = {
    'Apple Watch': ('Apple Watch S11 - 46mm - Aluminum Jet Black + Sport Band Black.png', (72, 192, 488, 688)),
    'iPad': ('iPad Pro (M5) 13" - Space Black - Landscape.png', (124, 118, 2876, 2182)),
    'iPhone': ('iPhone 18 Pro Max - Black - Portrait.png', (75, 66, 1395, 2934)),
    'Mac': ('MacBook Pro with PROLED XDR Display 16-inch Space Black.png', (394, 287, 3866, 2553)),
}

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
    draw.text(tuple(2*v for v in xy), text, font=ImageFont.truetype(face, 2*size), fill=color, anchor='lm')


def product(screen, device, bezels):
    file, (x, y, right, bottom) = FRAMES[device]
    frame = Image.open(bezels / file).convert('RGBA')
    aperture = (right-x, bottom-y)
    if device == 'Mac':
        # Show the full window below the camera on a plain desktop.
        desktop = Image.new('RGB', aperture, '#d6cef5')
        window = ImageOps.contain(screen, (aperture[0]-220, aperture[1]-240), Image.Resampling.LANCZOS)
        desktop.paste(window, ((aperture[0]-window.width)//2, 154))
        screen = desktop
    else:
        screen = ImageOps.fit(screen, aperture, Image.Resampling.LANCZOS)
    composite = Image.new('RGBA', frame.size)
    composite.paste(screen, (x, y))
    composite.alpha_composite(frame)
    return ImageOps.contain(composite, (2090, 1970), Image.Resampling.LANCZOS)


def scene(folder, spec, bezels):
    name, device, tint, crop, width, radius, focus, en, pl = spec
    title, detail = pl if folder.name == 'pl' else en
    base = Image.new('RGB', SIZE, '#f9f5eb')
    draw = ImageDraw.Draw(base)
    draw.ellipse((1872, -160, 4360, 2328), fill=tint)
    base.paste(BIRD, (208, 168), BIRD)
    label(draw, (228, 135), 'Kavka', 68)
    label(draw, (112, 325), device, 41, 'Arial Bold.ttf', '#634696')
    for i, line in enumerate(title.splitlines()):
        label(draw, (105, 467 + i * 122), line, 84)
    label(draw, (112, 752), detail, 43, 'Arial.ttf')

    screen = Image.open(folder / f'{name}.png').convert('RGB')
    if bezels:
        device_image = product(screen, device, bezels)
        base.paste(device_image, (2730-device_image.width//2, 1080-device_image.height//2), device_image)
        return base
    width *= 2
    radius *= 2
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
    bezel = 36 if not crop else 0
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
    x, y = 2820 - size[0] // 2, 1080 - size[1] // 2
    base.paste(tile, (x, y), mask)
    if focus:
        a, b, c, d = [round(coord * scale) for coord in focus]
        draw.rounded_rectangle((x+a, y+b, x+c, y+d), 36, outline='#714db1', width=12)
    return base


def end_card(lang):
    card = Image.new('RGB', SIZE, '#f9f5eb')
    draw = ImageDraw.Draw(card)
    bird = Image.open(BytesIO(check_output(['rsvg-convert', '-w', '520', PUBLIC / 'media/kavka.svg'])))
    card.paste(bird, ((SIZE[0]-bird.width)//2, 330), bird)
    draw.text((1920, 1100), 'Kavka', font=ImageFont.truetype('Georgia Bold.ttf', 352), fill=INK, anchor='mm')
    subtitle = 'Twoje subskrypcje i rachunki' if lang == 'pl' else 'Your subscriptions and recurring bills'
    draw.text((1920, 1480), subtitle, font=ImageFont.truetype('Arial.ttf', 100), fill=INK, anchor='mm')
    return card


def progress_frames():
    # Animate only the small strip below the captions, not the 4K scene.
    strip = Image.new('RGB', (972, 16), '#f9f5eb')
    draw = ImageDraw.Draw(strip)
    for left in range(0, strip.width, 252):
        draw.rounded_rectangle((left, 0, left+215, 15), 8, '#dcd6cf')
    frames = FPS * 9 // 2
    for left in range(0, strip.width, 252):
        for n in range(1, frames+1):
            width = max(16, round(216*n/frames))
            draw.rounded_rectangle((left, 0, left+width-1, 15), 8, INK)
            yield strip.tobytes()


def render(lang, bezels, output):
    folder = PUBLIC / 'press' / lang
    target = output / f'Kavka-{lang}-4K60.mp4' if output else folder / 'kavka.mp4'
    target.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target.parent) as tmp:
        work = Path(tmp)
        for i, spec in enumerate(SCENES):
            scene(folder, spec, bezels).save(work / f'{i}.png')
        end_card(lang).save(work / '4.png')
        # Four 4.5-second shots and a two-second sign-off. Only the captions
        # and four progress segments move; product images stay fixed.
        graph = (
            f'[0:v]format=yuv420p,fps={FPS},split[base][type];'
            '[type]crop=1632:1080:0:550[caption];'
            "[base]drawbox=x=0:y=550:w=1632:h=1080:c=0xf9f5eb:t=fill:enable='lt(t,18)'[paper];"
            "[paper][caption]overlay=x=0:y='550+110*pow(max(0,1-mod(t,4.5)/0.55),3)':enable='lt(t,18)'[shot];"
            '[shot][1:v]overlay=x=224:y=1878:eof_action=pass[out]'
        )
        command = [
            'ffmpeg', '-loglevel', 'error', '-framerate', '2/9', '-i', work / '%d.png',
            '-f', 'rawvideo', '-pixel_format', 'rgb24', '-video_size', '972x16',
            '-framerate', str(FPS), '-i', 'pipe:0', '-filter_complex', graph,
            '-map', '[out]', '-frames:v', str(20*FPS), '-an', '-c:v', 'libx264',
            '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p',
            '-movflags', '+faststart', work / 'film.mp4',
        ]
        with Popen(command, stdin=PIPE) as encoder:
            for frame in progress_frames():
                encoder.stdin.write(frame)
        if encoder.returncode:
            raise SystemExit(encoder.returncode)
        (work / 'film.mp4').replace(target)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--bezels', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.bezels and not args.output:
        parser.error('Choose an explicit private --output directory for framed launch masters.')
    for locale in ('en', 'pl'):
        render(locale, args.bezels, args.output)
