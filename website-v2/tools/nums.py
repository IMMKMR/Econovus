import io, re, html

W = 'F:/COVANA/Econovus/website-v2/'
FILES = ['index.html', 'home-v2.html', 'about.html', 'solutions.html', 'solution.html', 'sustainability.html',
         'technology.html', 'insights.html', 'contact.html', 'legal.html']
PAT = re.compile(r'(\d{2}[A-Z]?\s*/\s*[^<\n]{2,60})')
for f in FILES:
    s = io.open(W + f, encoding='utf8').read()
    s = re.sub(r'(?s)<!--.*?-->', '', s)            # ignore HTML comments
    s = re.sub(r'(?s)<script.*?</script>', '', s)
    s = re.sub(r'(?s)<style.*?</style>', '', s)
    text = re.sub(r'<[^>]+>', '\n', s)
    found = []
    for line in text.split('\n'):
        line = html.unescape(line.strip())
        m = re.match(r'^(\d{2}[A-Z]?)\s*/\s*(.+)$', line)
        if m:
            found.append(f'{m.group(1)} / {m.group(2)[:50]}')
    print('==', f)
    for x in found:
        print('   ', x)
