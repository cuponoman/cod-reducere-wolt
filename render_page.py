import json
import pathlib
import markdown

pkg = json.load(open('package.json', encoding='utf-8'))
name = pkg['name']
# Human-readable title from package name: "cod-reducere-fashion-days" -> "Cod Reducere Fashion Days"
title_words = name.split('-')
special = {'answear': 'Answear', 'carvertical': 'carVertical', 'ccc': 'CCC', 'dvd': 'DVD'}
title_parts = []
for w in title_words:
    lw = w.lower()
    if lw == 'cod' or lw == 'reducere':
        title_parts.append(w.capitalize())
    elif lw == 'by':
        title_parts.append('by')
    elif lw in special:
        title_parts.append(special[lw])
    else:
        title_parts.append(w[0].upper() + w[1:])
title = ' '.join(title_parts)
# Brand names kept exact where they differ from naive title-casing
brand_fixes = {
    'cod-reducere-dr-max': 'Cod Reducere Dr Max',
    'cod-reducere-carvertical': 'Cod Reducere carVertical',
    'cod-reducere-lounge-by-zalando': 'Cod Reducere Lounge by Zalando',
    'cod-reducere-spy-shop': 'Cod reducere Spy-Shop',
}
title = brand_fixes.get(name, title)
text = pathlib.Path('README.md').read_text(encoding='utf-8')
body = markdown.markdown(text, extensions=['tables', 'fenced_code'])

style = """
body { font-family: system-ui, sans-serif; max-width: 820px; margin: 2rem auto; padding: 0 1rem; line-height: 1.7; color: #1f2328; }
h1, h2 { border-bottom: 1px solid #d0d7de; padding-bottom: .3em; }
pre { background: #f6f8fa; padding: 1em; border-radius: 8px; overflow-x: auto; }
code { background: #f6f8fa; padding: .15em .35em; border-radius: 4px; font-size: .92em; }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #d0d7de; padding: .45em .7em; text-align: left; }
th { background: #f6f8fa; }
a { color: #0969da; }
"""

page = f"""<!DOCTYPE html>
<html lang="ro">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{style}</style>
</head>
<body>
{body}
<p><a href="https://cuponoman.github.io/">&larr; Acasă</a></p>
</body>
</html>"""

pathlib.Path('out').mkdir(exist_ok=True)
pathlib.Path('out/index.html').write_text(page, encoding='utf-8')
