# Update all snav definitions in gen_all.py to Nexus V2.1 top-tab style
import re

with open('d:/vscode_project/gen_all.py', 'r', encoding='utf-8') as f:
    src = f.read()

# Pattern to match snav definitions
# Each snav starts with `    snav = '''<div class="snav">` and ends before the next variable assignment

# We'll manually define replacements for each function based on their position in the file

replacements = [
    # gen_proj_list
    ("""    snav = '''<div class="snav">
  <span style="font-size:14px;font-weight:600;color:#1d2129;padding:0 4px">我的项目</span>
  <div class="snav-right">
    <button class="btn btn-primary" onclick="document.getElementById('createModal').style.display='flex'">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新建项目
    </button>
  </div>
</div>'''""",
    """    snav = '''<div class="snav">
  <span class="snav-project">我的项目</span>
  <div class="snav-tab active">项目列表</div>
  <div class="snav-tab">设计空间</div>
  <div class="snav-tab">应用列表</div>
  <div class="snav-right">
    <button class="btn btn-primary" onclick="document.getElementById('createModal').style.display='flex'">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新建项目
    </button>
  </div>
</div>'''"""),

    # gen_func_model
    ("""    snav = '''<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">功能视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新增功能
    </button>
  </div>
</div>'''""",
    """    snav = '''<div class="snav">
  <span class="snav-project">电商平台</span>
  <div class="snav-tab active">功能视图</div>
  <div class="snav-tab">业务视图</div>
  <div class="snav-tab">服务视图</div>
  <div class="snav-tab">数据视图</div>
  <div class="snav-tab">综合视图</div>
  <div class="snav-tab">组件视图</div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新增功能
    </button>
  </div>
</div>'''"""),
]

for old, new in replacements:
    if old in src:
        src = src.replace(old, new, 1)
        print('replaced one snav')
    else:
        print('OLD NOT FOUND (skipping)')

with open('d:/vscode_project/gen_all.py', 'w', encoding='utf-8') as f:
    f.write(src)

print('done')
