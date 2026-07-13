# Update remaining snav definitions in gen_all.py to Nexus V2.1 top-tab style
with open('d:/vscode_project/gen_all.py', 'r', encoding='utf-8') as f:
    src = f.read()

# For design-space pages: all share the same tab strip
design_tabs = '''<span class="snav-project">电商平台</span>
  <div class="snav-tab">功能视图</div>
  <div class="snav-tab">业务视图</div>
  <div class="snav-tab">服务视图</div>
  <div class="snav-tab">数据视图</div>
  <div class="snav-tab">综合视图</div>
  <div class="snav-tab">组件视图</div>'''

# 3. gen_biz_orch
src = src.replace(
    """    snav = '''<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">业务视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增链路</button>
  </div>
</div>'''""",
    f"""    snav = '''<div class="snav">\n  {design_tabs.replace('业务视图', '<div class="snav-tab active">业务视图</div>').replace('<div class="snav-tab">业务视图</div>', '<div class="snav-tab active">业务视图</div>')}
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增链路</button>
  </div>
</div>'''""", 1)

# 4. gen_svc_model
src = src.replace(
    """    snav = '''<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">服务视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增服务</button>
  </div>
</div>'''""",
    f"""    snav = '''<div class="snav">\n  {design_tabs.replace('服务视图', '<div class="snav-tab active">服务视图</div>').replace('<div class="snav-tab">服务视图</div>', '<div class="snav-tab active">服务视图</div>')}
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增服务</button>
  </div>
</div>'''""", 1)

# 5. gen_data_model
src = src.replace(
    """    snav = '''<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">数据视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增实体</button>
  </div>
</div>'''""",
    f"""    snav = '''<div class="snav">\n  {design_tabs.replace('数据视图', '<div class="snav-tab active">数据视图</div>').replace('<div class="snav-tab">数据视图</div>', '<div class="snav-tab active">数据视图</div>')}
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增实体</button>
  </div>
</div>'''""", 1)

# 6. gen_comp_view
src = src.replace(
    """    snav = '''<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">综合视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
  </div>
</div>'''""",
    f"""    snav = '''<div class="snav">\n  {design_tabs.replace('综合视图', '<div class="snav-tab active">综合视图</div>').replace('<div class="snav-tab">综合视图</div>', '<div class="snav-tab active">综合视图</div>')}
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
  </div>
</div>'''""", 1)

# 7. gen_deploy_view
src = src.replace(
    """    snav = '''<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">组件视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增组件</button>
  </div>
</div>'''""",
    f"""    snav = '''<div class="snav">\n  {design_tabs.replace('组件视图', '<div class="snav-tab active">组件视图</div>').replace('<div class="snav-tab">组件视图</div>', '<div class="snav-tab active">组件视图</div>')}
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增组件</button>
  </div>
</div>'''""", 1)

# 8. gen_biz_repo
repo_tabs = '''<span class="snav-project">公共仓库</span>
  <div class="snav-tab active">业务仓库</div>
  <div class="snav-tab">数据仓库</div>
  <div class="snav-tab">服务仓库</div>'''
src = src.replace(
    """    snav = '''<div class="snav">
  <span style="font-size:13px;font-weight:600;color:#1d2129;padding:0 4px">业务仓库</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''""",
    f"""    snav = '''<div class="snav">\n  {repo_tabs}
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''""", 1)

# 9. gen_data_repo
repo_tabs_data = '''<span class="snav-project">公共仓库</span>
  <div class="snav-tab">业务仓库</div>
  <div class="snav-tab active">数据仓库</div>
  <div class="snav-tab">服务仓库</div>'''
src = src.replace(
    """    snav = '''<div class="snav">
  <span style="font-size:13px;font-weight:600;color:#1d2129;padding:0 4px">数据仓库</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''""",
    f"""    snav = '''<div class="snav">\n  {repo_tabs_data}
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''""", 1)

# 10. gen_svc_repo
repo_tabs_svc = '''<span class="snav-project">公共仓库</span>
  <div class="snav-tab">业务仓库</div>
  <div class="snav-tab">数据仓库</div>
  <div class="snav-tab active">服务仓库</div>'''
src = src.replace(
    """    snav = '''<div class="snav">
  <span style="font-size:13px;font-weight:600;color:#1d2129;padding:0 4px">服务仓库</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''""",
    f"""    snav = '''<div class="snav">\n  {repo_tabs_svc}
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''""", 1)

with open('d:/vscode_project/gen_all.py', 'w', encoding='utf-8') as f:
    f.write(src)

print('All snav replacements done')
