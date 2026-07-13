path = "D:/桌面/项目资料/0248/需求设计/ai生成/index.html"
f = open(path, 'r', encoding='utf-8')
c = f.read()
f.close()
ss = c.find('<script>')
se = c.rfind('</script>')
sc = c[ss+8:se]
out = open('\tmp\test_script.js', 'w', encoding='utf-8')
out.write(sc)
out.close()
