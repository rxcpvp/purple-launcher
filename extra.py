import pathlib, re
from PIL import Image

root = pathlib.Path('app/app_mojo')
icon = Image.open('icon.webp').convert('RGBA')

# Discord
link = re.compile(r'https?://(?:www\.)?discord(?:\.gg|(?:app)?\.com/invite)/[\w-]+')
for f in root.rglob('*'):
    if f.suffix in ('.java', '.kt', '.xml', '.gradle'):
        old = f.read_text(encoding='utf-8', errors='surrogateescape')
        new = link.sub('https://discord.gg/egomc', old)
        if new != old:
            f.write_text(new, encoding='utf-8', errors='surrogateescape')
            print('Discord:', f)

# Images
name = re.compile(r'pojav|mojo|mjl|logo', re.I)
for f in list(root.glob('src/main/**/*')):
    if not f.is_file() or not name.search(f.stem) or '.9.' in f.name:
        continue
    if 'discord' in f.name.lower():
        continue
    if f.suffix in ('.png', '.webp'):
        icon.resize(Image.open(f).size).save(f)
        print('Image:', f)
    elif f.suffix == '.xml' and f.parent.name.startswith('drawable') \
            and '<vector' in f.read_text(encoding='utf-8'):
        target = root / 'src/main/res/drawable-nodpi'
        target.mkdir(parents=True, exist_ok=True)
        f.unlink()
        icon.save(target / (f.stem + '.png'))
        print('Vector:', f)
# Names
brand = re.compile(r'(?<![\w/.])(?:(?:mojo|mj) ?launcher|mojo)(?![\w/]|\.\w)', re.I)
for f in root.glob('src/main/res/values*/*.xml'):
    old = f.read_text(encoding='utf-8')
    new = re.sub(r'>[^<]+<',
                 lambda m: brand.sub(
                     lambda b: 'EgoMC' if b[0].lower() == 'mojo' else 'EgoMC Launcher', m[0]),
                 old)
    if new != old:
        f.write_text(new, encoding='utf-8')
        print('Name:', f)
