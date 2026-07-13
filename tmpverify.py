path = "D:/桌面/项目资料/0248/需求设计/ai生成/index.html"
f = open(path, 'r', encoding='utf-8')
c = f.read()
f.close()
ss = c.find('<script>')
se = c.rfind('</script>')
sc = c[ss+8:se]
lines = sc.split('\n')
issues = []
for i, line in enumerate(lines):
    stripped = line.strip()
    if ('class="' in stripped or 'style="' in stripped or 'onclick="' in stripped) and \
       (stripped.startswith('return "') or stripped.startswith('+ "') or stripped.startswith('+= "')):
        issues.append((i+1, stripped[:100]))
print('Remaining issues:', len(issues))
for lineno, text in issues[:10]:
    print(f'  Line {lineno}: {text}')
