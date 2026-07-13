path = "D:/桌面/项目资料/0248/需求设计/ai生成/index.html"
f = open(path, 'r', encoding='utf-8')
c = f.read()
f.close()
ss = c.find('<script>')
se = c.rfind('</script>')
sc = c[ss+8:se]
# Check key functions exist
checks = ['function showPage', 'function toggleL1', 'function toggleL2', 'var DB =', 
          'function toast', 'var Modal =', 'var RF =', 'var RFunc =', 'var RModel =', 
          'var RInterface =', 'DOMContentLoaded', 'RF.init()']
for ch in checks:
    found = ch in sc
    print(f'  {"OK" if found else "MISSING"}: {ch}')
print('\nScript lines:', len(sc.split('\n')))
print('Script chars:', len(sc))
