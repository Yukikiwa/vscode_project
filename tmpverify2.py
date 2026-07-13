path = "D:/桌面/项目资料/0248/需求设计/ai生成/index.html"
f = open(path, 'r', encoding='utf-8')
c = f.read()
f.close()
ss = c.find('<script>')
se = c.rfind('</script>')
sc = c[ss+8:se]
lines = sc.split('\n')
# Check for odd-quote lines
odd_lines = []
for i, line in enumerate(lines):
    stripped = line.strip()
    if not stripped or stripped.startswith('//'):
        continue
    # Count unescaped double quotes
    count = 0
    j = 0
    while j < len(stripped):
        if stripped[j] == '"' and (j == 0 or stripped[j-1] != chr(92)):
            count += 1
        j += 1
    if count % 2 != 0:
        odd_lines.append((i+1, count, stripped[:100]))
print('Lines with odd quote count:', len(odd_lines))
for lineno, cnt, text in odd_lines[:15]:
    print(f'  Line {lineno} (quotes={cnt}): {text}')
