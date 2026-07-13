# Update tree panels and add legends in gen_all.py
with open('d:/vscode_project/gen_all.py', 'r', encoding='utf-8') as f:
    src = f.read()

# 1. Replace tree panel inline styles with class="tree-panel"
# The exact pattern varies slightly between pages
src = src.replace(
    '''tree = \'\'\'<div style="width:220px;background:#fff;border-right:1px solid #f0f0f0;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto">''',
    '''tree = \'\'\'<div class="tree-panel">''', 4)  # 4 pages have this exact pattern

# 2. Add legends to canvas pages
# For gen_func_model: add legend before closing </div></div> of canvas
func_legend = '''<div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#8c8c8c"></div>未开始</div>
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>进行中</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>已完成</div>
    <div class="legend-item"><div class="legend-dot" style="background:#ff4d4f"></div>已停用</div>
  </div>'''

# For gen_biz_orch
biz_legend = '''<div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>用户操作</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>系统操作</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>完成节点</div>
  </div>'''

# For gen_svc_model
svc_legend = '''<div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>用户域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>订单域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>支付域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#fa8c16"></div>商品域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#13c2c2"></div>消息域</div>
  </div>'''

# For gen_comp_view
comp_legend = '''<div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>用户域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>订单域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>支付域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#fa8c16"></div>商品域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#13c2c2"></div>消息域</div>
  </div>'''

# For gen_deploy_view
deploy_legend = '''<div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>前端</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>网关</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>服务</div>
  </div>'''

# Insert legends by finding the canvas closing tags
# Each canvas ends with `</div>\'\'\'` followed by body assignment

# gen_func_model: find the F3 group closing
src = src.replace(
    '''  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>\'\'\'
    html = page_wrap(\'功能视图\'''',
    f'''  </div>\n{func_legend}\n</div>\'\'\'\n\n    body = f\'<div style="flex:1;display:flex;overflow:hidden">{{tree}}{{canvas}}</div>\'\'\'\n    html = page_wrap(\'功能视图\'''')

# gen_biz_orch: find the canvas closing before body
src = src.replace(
    '''  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>\'\'\'
    html = page_wrap(\'业务视图\'''',
    f'''  </div>\n{biz_legend}\n</div>\'\'\'\n\n    body = f\'<div style="flex:1;display:flex;overflow:hidden">{{tree}}{{canvas}}</div>\'\'\'\n    html = page_wrap(\'业务视图\'''')

# gen_svc_model
src = src.replace(
    '''  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>\'\'\'
    html = page_wrap(\'服务视图\'''',
    f'''  </div>\n{svc_legend}\n</div>\'\'\'\n\n    body = f\'<div style="flex:1;display:flex;overflow:hidden">{{tree}}{{canvas}}</div>\'\'\'\n    html = page_wrap(\'服务视图\'''')

# gen_comp_view
src = src.replace(
    '''  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{canvas}</div>\'\'\'
    html = page_wrap(\'综合视图\'''',
    f'''  </div>\n{comp_legend}\n</div>\'\'\'\n\n    body = f\'<div style="flex:1;display:flex;overflow:hidden">{{canvas}}</div>\'\'\'\n    html = page_wrap(\'综合视图\'''')

# gen_deploy_view
src = src.replace(
    '''  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{canvas}</div>\'\'\'
    html = page_wrap(\'组件视图\'''',
    f'''  </div>\n{deploy_legend}\n</div>\'\'\'\n\n    body = f\'<div style="flex:1;display:flex;overflow:hidden">{{canvas}}</div>\'\'\'\n    html = page_wrap(\'组件视图\'''')

with open('d:/vscode_project/gen_all.py', 'w', encoding='utf-8') as f:
    f.write(src)

print('Canvas and tree updates done')
