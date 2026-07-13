path = "D:/桌面/项目资料/0248/需求设计/ai生成/index.html"
f = open(path, 'r', encoding='utf-8')
c = f.read()
f.close()
# Check nav onclick patterns
import re
nav_calls = re.findall(r'onclick="[^"]*"', c[:5000])
for n in nav_calls[:20]:
    print(n)
