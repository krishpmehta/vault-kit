"""Build index.html: embed Vault Kit.md into site/page.src.html. Run from the repo root."""
import io
kit = io.open('Vault Kit.md', encoding='utf-8').read()
assert '</script' not in kit.lower()
src = io.open('site/page.src.html', encoding='utf-8').read()
assert src.count('@@KIT@@') == 1
io.open('index.html', 'w', encoding='utf-8', newline='\n').write(src.replace('@@KIT@@', '\n' + kit))
print('ok', len(kit), 'chars of kit')
