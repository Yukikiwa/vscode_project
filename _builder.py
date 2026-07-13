# _builder.py - builds gen_ywbp.py with full HTML content
import os

OUT = 'D:/vscode_project/gen_ywbp.py'

HEADER = '''\
# gen_ywbp.py
# Generates the Business Orchestration (NR-3) HTML prototype for Nexus Workbench
import os

# Build output path using chr() to avoid encoding issues in source
_d = chr(26684)+chr(38754)
_r = chr(38656)+chr(27714)+chr(35774)+chr(35745)
_p = chr(21407)+chr(22411)+chr(36755)+chr(20986)
_f = ("0520-"+chr(35774)+chr(35745)+chr(31354)+chr(38388)+"-"
      +chr(19994)+chr(21153)+chr(32534)+chr(25490)+".html")
OUTPUT_PATH = "D:"+chr(92)+_d+chr(92)+_r+chr(92)+_p+chr(92)+_f

HTML = """\
'''

FOOTER = '''"""

os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(HTML)
print(f"Written: {OUTPUT_PATH}")
'''

with open(OUT, 'w', encoding='utf-8') as f:
    f.write(HEADER)

print("header written")
