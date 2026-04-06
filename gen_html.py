import re

with open('Projects.md', 'r', encoding='utf-8') as f:
    text = f.read()

style_match = re.search(r'(?s)<style>.*?</style>', text)
if style_match:
    style_block = style_match.group(0)
    body = text[:style_match.start()] + text[style_match.end():]
else:
    style_block = ''
    body = text

title_match = re.search(r'<title>(.*?)</title>', body)
if title_match:
    title_text = title_match.group(1)
    body = re.sub(r'<title>.*?</title>', '', body, count=1)
else:
    title_text = 'Projects'

html = '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n<title>' + title_text + '</title>\n' + style_block + '\n</head>\n<body>\n' + body + '\n</body>\n</html>\n'

with open('Projects.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Generated Projects.html with', len(html), 'characters')