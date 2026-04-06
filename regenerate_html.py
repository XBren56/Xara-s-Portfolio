with open('Projects.md', 'r', encoding='utf-8') as f:
    text = f.read()

style_start = text.find('<style>')
style_end = text.find('</style>') + 8
style_block = text[style_start:style_end]
body = text[:style_start] + text[style_end:]

title_start = body.find('<title>')
if title_start != -1:
    title_end = body.find('</title>', title_start) + 8
    title_text = body[title_start + 7:title_end - 8]
    body = body[:title_start] + body[title_end:]
else:
    title_text = 'Projects'

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{title_text}</title>
{style_block}
</head>
<body>
{body}
</body>
</html>
"""

with open('Projects.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Regenerated Projects.html')