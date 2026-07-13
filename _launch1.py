import os

src = open('D:/vscode_project/gen_fwmx.py', 'r', encoding='utf-8').read()
css_block = '\n'.join(src.splitlines()[17:111])

script_head = (
'# gen_ywbp.py\n'
'# Business Orchestration (NR-3) HTML prototype for Nexus Workbench\n'
'import os\n\n'
'OUT = ("D:"+chr(92)+chr(26684)+chr(38754)+chr(92)\n'
'       +chr(38656)+chr(27714)+chr(35774)+chr(35745)+chr(92)\n'
'       +chr(21407)+chr(22411)+chr(36755)+chr(20986)+chr(92)\n'
'       +"0520-"+chr(35774)+chr(35745)+chr(31354)+chr(38388)\n'
'       +"-"+chr(19994)+chr(21153)+chr(32534)+chr(25490)+".html")\n'
'os.makedirs(os.path.dirname(OUT), exist_ok=True)\n\n'
'L = []\nA = L.append\n\n'
'A("<!DOCTYPE html>")\n'
'A("<html lang=\\"zh-CN\\">")\n'
'A("<head>")\n'
'A("<meta charset=\\"UTF-8\\">")\n'
'A("<meta name=\\"viewport\\" content=\\"width=device-width, initial-scale=1.0\\">")\n'
'A("<title>"+chr(19994)+chr(21153)+chr(32534)+chr(25490)+" - Nexus Workbench</title>")\n'
'A("<style>")\n'
)

open('D:/vscode_project/_make_ywbp.py', 'w', encoding='utf-8').write(script_head + css_block + '\n')
print('head written, len:', len(script_head + css_block))

with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('.canvas-toolbar{height:40px;background:#fff;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;padding:0 16px;gap:8px;flex-shrink:0}')\n")
    f.write("A('.view-toggle{display:flex;border:1px solid #e5e6eb;border-radius:6px;overflow:hidden}')\n")
    f.write("A('.view-btn{padding:5px 14px;font-size:13px;color:#4e5969;background:#fff;border:none;cursor:pointer;transition:all .15s;white-space:nowrap}')\n")
    f.write("A('.view-btn.active{background:#1a6fe8;color:#fff}')\n")
    f.write("A('.view-btn:not(.active):hover{background:#f2f4f7}')\n")
    f.write("A('.toolbar-sep{width:1px;height:20px;background:#e5e6eb;margin:0 4px}')\n")
    f.write("A('.zoom-group{display:flex;align-items:center;gap:2px}')\n")
    f.write("A('.zoom-btn{width:28px;height:28px;border-radius:5px;border:1px solid #e5e6eb;background:#fff;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#4e5969;font-size:16px;font-weight:300}')\n")
    f.write("A('.zoom-btn:hover{border-color:#1a6fe8;color:#1a6fe8}')\n")
    f.write("A('.zoom-val{min-width:44px;text-align:center;font-size:13px;color:#4e5969;padding:0 4px}')\n")
    f.write("A('.toolbar-icon-btn{width:28px;height:28px;border-radius:5px;border:1px solid #e5e6eb;background:#fff;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#4e5969}')\n")
    f.write("A('.toolbar-icon-btn:hover{border-color:#1a6fe8;color:#1a6fe8}')\n")
    f.write("A('.canvas-toolbar-right{margin-left:auto;display:flex;align-items:center;gap:8px}')\n")
    f.write("A('.canvas-wrap{flex:1;overflow:auto;background:#f0f0f0;position:relative}')\n")
    f.write("A('.canvas-bg{background-image:radial-gradient(circle,#c0c0c0 1px,transparent 1px);background-size:20px 20px;min-width:1200px;min-height:700px;position:relative}')\n")
    f.write("A('.canvas-content{transform-origin:top left;transition:transform .15s}')\n")
    f.write("A('.swimlane-container{display:flex;flex-direction:column;padding:40px 60px;gap:0;min-width:1100px}')\n")
    f.write("A('.swimlane{display:flex;border:1px solid #d0d0d0;border-bottom:none;position:relative}')\n")
    f.write("A('.swimlane:last-child{border-bottom:1px solid #d0d0d0}')\n")
    f.write("A('.swimlane-label{width:80px;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:600;border-right:1px solid #d0d0d0;padding:12px 6px;writing-mode:vertical-rl;text-orientation:mixed;letter-spacing:2px}')\n")
    f.write("A('.swimlane-body{flex:1;min-height:130px;position:relative;padding:20px 16px}')\n")
    f.write("A('.sl-blue .swimlane-label{background:#d0e8ff;color:#1a6fe8}.sl-blue .swimlane-body{background:#f0f7ff}')\n")
    f.write("A('.sl-green .swimlane-label{background:#c8f0cc;color:#00b42a}.sl-green .swimlane-body{background:#f0fff2}')\n")
    f.write("A('.sl-orange .swimlane-label{background:#ffe8c0;color:#ff7d00}.sl-orange .swimlane-body{background:#fffbf0}')\n")
    f.write("A('.node{position:absolute;width:130px;height:52px;background:#fff;border:1.5px solid #e5e6eb;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,.08);cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:6px 10px;transition:border-color .15s,box-shadow .15s;user-select:none}')\n")
    f.write("A('.node:hover{border-color:#1a6fe8;box-shadow:0 4px 12px rgba(26,111,232,.15)}')\n")
    f.write("A('.node.selected{border-color:#1a6fe8;box-shadow:0 0 0 3px rgba(26,111,232,.2)}')\n")
    f.write("A('.node-name{font-size:13px;font-weight:600;color:#1d2129;text-align:center;line-height:1.3}')\n")
    f.write("A('.node-svc{font-size:11px;color:#86909c;text-align:center;margin-top:2px}')\n")
    f.write("A('.node-start{position:absolute;width:36px;height:36px;border-radius:50%;background:#00b42a;cursor:pointer;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,180,42,.3)}')\n")
    f.write("A('.node-end{position:absolute;width:36px;height:36px;border-radius:50%;background:#f53f3f;cursor:pointer;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(245,63,63,.3)}')\n")
    f.write("A('.arrows-svg{position:absolute;top:0;left:0;pointer-events:none;overflow:visible}')\n")
print('css1 appended')

with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('.timeline-view{padding:40px 60px;min-width:900px}')\n")
    f.write("A('.tl-header{display:flex;margin-bottom:8px;padding-left:120px;gap:0}')\n")
    f.write("A('.tl-step{flex:1;text-align:center;font-size:12px;color:#86909c;padding:4px 0;border-bottom:2px solid #e5e6eb}')\n")
    f.write("A('.tl-row{display:flex;align-items:center;margin-bottom:12px}')\n")
    f.write("A('.tl-svc{width:120px;flex-shrink:0;font-size:13px;font-weight:600;color:#1d2129;padding-right:12px;text-align:right}')\n")
    f.write("A('.tl-cells{flex:1;display:flex;gap:0;border-left:1px solid #e5e6eb}')\n")
    f.write("A('.tl-cell{flex:1;height:52px;display:flex;align-items:center;justify-content:center;border-right:1px solid #e5e6eb;border-bottom:1px solid #f2f4f7;position:relative}')\n")
    f.write("A('.tl-node{background:#fff;border:1.5px solid #e5e6eb;border-radius:6px;padding:5px 10px;font-size:12px;font-weight:500;color:#1d2129;white-space:nowrap;cursor:pointer;text-align:center}')\n")
    f.write("A('.tl-node:hover{border-color:#1a6fe8;color:#1a6fe8}')\n")
    f.write("A('.tl-arrow{position:absolute;right:-8px;top:50%;transform:translateY(-50%);color:#86909c;font-size:14px;z-index:1}')\n")
    f.write("A('.right-panel{width:300px;background:#fff;border-left:1px solid #e5e6eb;display:flex;flex-direction:column;flex-shrink:0;transform:translateX(100%);transition:transform .25s ease}')\n")
    f.write("A('.right-panel.open{transform:translateX(0)}')\n")
    f.write("A('.panel-header{padding:14px 16px;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;justify-content:space-between;flex-shrink:0}')\n")
    f.write("A('.panel-title{font-size:15px;font-weight:600;color:#1d2129}')\n")
    f.write("A('.close-btn{width:28px;height:28px;border-radius:5px;border:none;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#86909c}')\n")
    f.write("A('.close-btn:hover{background:#f2f4f7;color:#1d2129}')\n")
    f.write("A('.panel-body{flex:1;overflow-y:auto;padding:16px}')\n")
    f.write("A('.form-row{margin-bottom:14px}')\n")
    f.write("A('.form-label{font-size:12px;color:#86909c;margin-bottom:5px;display:block}')\n")
    f.write("A('.form-label.req::after{content:\" *\";color:#f53f3f}')\n")
    f.write("A('.form-input{width:100%;padding:7px 10px;border:1px solid #e5e6eb;border-radius:5px;font-size:13px;color:#1d2129;outline:none;background:#fff;transition:border-color .15s}')\n")
    f.write("A('.form-input:focus{border-color:#1a6fe8;box-shadow:0 0 0 2px rgba(26,111,232,.1)}')\n")
    f.write("A('.form-textarea{width:100%;padding:7px 10px;border:1px solid #e5e6eb;border-radius:5px;font-size:13px;color:#1d2129;outline:none;resize:vertical;min-height:72px;font-family:inherit}')\n")
    f.write("A('.form-textarea:focus{border-color:#1a6fe8;box-shadow:0 0 0 2px rgba(26,111,232,.1)}')\n")
    f.write("A('.panel-footer{padding:12px 16px;border-top:1px solid #e5e6eb;display:flex;gap:8px;justify-content:flex-end}')\n")
    f.write("A('.sidebar-hd{padding:12px 16px 8px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #f2f4f7}')\n")
    f.write("A('.sidebar-hd-title{font-size:13px;font-weight:600;color:#1d2129}')\n")
    f.write("A('.sidebar-add-btn{width:24px;height:24px;border-radius:4px;border:none;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#86909c}')\n")
    f.write("A('.sidebar-add-btn:hover{background:#f2f4f7;color:#1a6fe8}')\n")
    f.write("A('.sidebar-list{flex:1;overflow-y:auto;padding:6px 0}')\n")
    f.write("A('.chain-item{position:relative;display:flex;align-items:center;padding:8px 16px;font-size:13px;color:#4e5969;cursor:pointer;transition:background .15s;gap:8px}')\n")
    f.write("A('.chain-item:hover{background:#f7f8fa}')\n")
    f.write("A('.chain-item.active{background:#e6f4ff;color:#1a6fe8;font-weight:500}')\n")
    f.write("A('.chain-item .chain-icon{width:16px;height:16px;flex-shrink:0}')\n")
    f.write("A('.chain-item .chain-name{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}')\n")
    f.write("A('.chain-item .more-btn{width:22px;height:22px;border-radius:4px;border:none;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#86909c;opacity:0;flex-shrink:0;transition:opacity .15s}')\n")
    f.write("A('.chain-item:hover .more-btn,.chain-item.active .more-btn{opacity:1}')\n")
    f.write("A('.more-btn:hover{background:#d9e8ff;color:#1a6fe8}')\n")
    f.write("A('.sidebar-footer{padding:12px 16px;border-top:1px solid #e5e6eb}')\n")
    f.write("A('.btn-new-chain{width:100%;padding:7px 0;border:1px dashed #c9cdd4;border-radius:6px;background:transparent;color:#4e5969;font-size:13px;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:4px;transition:all .15s}')\n")
    f.write("A('.btn-new-chain:hover{border-color:#1a6fe8;color:#1a6fe8;background:#e6f4ff}')\n")
    f.write("A('</style>')\n")
    f.write("A('</head>')\n")
    f.write("A('<body>')\n")
print('css2 appended')

# TOPBAR
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("# TOPBAR\n")
    f.write("A('<div class=\"topbar\">')\n")
    f.write("A('  <span class=\"topbar-logo\"><svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"#1a6fe8\" stroke-width=\"1.5\" style=\"vertical-align:-3px;margin-right:4px\"><rect x=\"3\" y=\"3\" width=\"7\" height=\"7\" rx=\"1.5\"/><rect x=\"14\" y=\"3\" width=\"7\" height=\"7\" rx=\"1.5\"/><rect x=\"3\" y=\"14\" width=\"7\" height=\"7\" rx=\"1.5\"/><rect x=\"14\" y=\"14\" width=\"7\" height=\"7\" rx=\"1.5\"/></svg>Nexus Workbench</span>')\n")
    f.write("A('  <div class=\"topbar-divider\"></div>')\n")
    f.write("A('  <nav class=\"breadcrumb\">')\n")
    f.write("A('    <span>'+chr(39033)+chr(30446)+chr(35774)+chr(35745)+'</span>')\n")
    f.write("A('    <span class=\"breadcrumb-sep\">\u203a</span>')\n")
    f.write("A('    <span>'+chr(30005)+chr(21830)+chr(24179)+chr(21488)+chr(37325)+chr(26500)+chr(39033)+chr(30446)+'</span>')\n")
    f.write("A('    <span class=\"breadcrumb-sep\">\u203a</span>')\n")
    f.write("A('    <span class=\"current\">'+chr(19994)+chr(21153)+chr(32534)+chr(25490)+'</span>')\n")
    f.write("A('  </nav>')\n")
    f.write("A('  <div class=\"topbar-right\">')\n")
    f.write("A('    <button class=\"icon-btn\"><svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><path d=\"M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9\"/><path d=\"M13.73 21a2 2 0 0 1-3.46 0\"/></svg></button>')\n")
    f.write("A('    <div class=\"avatar\">'+chr(24352)+'</div>')\n")
    f.write("A('  </div>')\n")
    f.write("A('</div>')\n")
    f.write("A('<div class=\"body-layout\">')\n")
print('topbar written')

# SIDEBAR
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("# SIDEBAR\n")
    f.write("A('<aside class=\"sidebar\">')\n")
    f.write("A('  <div class=\"sidebar-hd\">')\n")
    f.write("A('    <span class=\"sidebar-hd-title\">'+chr(19994)+chr(21153)+chr(38142)+'</span>')\n")
    f.write("A('    <button class=\"sidebar-add-btn\" onclick=\"openNewChainModal()\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><line x1=\"12\" y1=\"5\" x2=\"12\" y2=\"19\"/><line x1=\"5\" y1=\"12\" x2=\"19\" y2=\"12\"/></svg></button>')\n")
    f.write("A('  </div>')\n")
    f.write("A('  <div class=\"sidebar-list\" id=\"chainList\">')\n")
    # Chain items
    chains = [
        (chr(29992)+chr(25143)+chr(27880)+chr(20876)+chr(28608)+chr(27963), True),
        (chr(21830)+chr(21697)+chr(19979)+chr(21333)+chr(25903)+chr(20184), False),
        (chr(36864)+chr(27454)+chr(36864)+chr(36135)+chr(22788)+chr(29702), False),
        (chr(20248)+chr(24459)+chr(20238)+chr(21457)+chr(25918), False),
    ]
    for name, active in chains:
        cls = 'chain-item active' if active else 'chain-item'
        f.write("A('    <div class=\"" + cls + "\" onclick=\"selectChain(this)\">')\n")
        f.write("A('      <svg class=\"chain-icon\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><path d=\"M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z\"/><polyline points=\"13 2 13 9 20 9\"/></svg>')\n")
        f.write("A('      <span class=\"chain-name\">" + name + "</span>')\n")
        f.write("A('      <button class=\"more-btn\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><circle cx=\"12\" cy=\"5\" r=\"1\"/><circle cx=\"12\" cy=\"12\" r=\"1\"/><circle cx=\"12\" cy=\"19\" r=\"1\"/></svg></button>')\n")
        f.write("A('    </div>')\n")
    f.write("A('  </div>')\n")
    f.write("A('  <div class=\"sidebar-footer\">')\n")
    f.write("A('    <button class=\"btn-new-chain\" onclick=\"openNewChainModal()\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><line x1=\"12\" y1=\"5\" x2=\"12\" y2=\"19\"/><line x1=\"5\" y1=\"12\" x2=\"19\" y2=\"12\"/></svg>'+chr(26032)+chr(24314)+chr(19994)+chr(21153)+chr(38142)+'</button>')\n")
    f.write("A('  </div>')\n")
    f.write("A('</aside>')\n")
print('sidebar written')

# MAIN AREA - canvas toolbar
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("# MAIN\n")
    f.write("A('<div class=\"main\">')\n")
    f.write("A('  <div class=\"canvas-toolbar\">')\n")
    f.write("A('    <div class=\"view-toggle\">')\n")
    f.write("A('      <button class=\"view-btn active\" id=\"btnCall\" onclick=\"switchView('+chr(39)+'call'+chr(39)+')\">'+chr(35843)+chr(29992)+chr(35270)+chr(35282)+'</button>')\n")
    f.write("A('      <button class=\"view-btn\" id=\"btnSeq\" onclick=\"switchView('+chr(39)+'seq'+chr(39)+')\">'+chr(26102)+chr(24207)+chr(35270)+chr(35282)+'</button>')\n")
    f.write("A('    </div>')\n")
    f.write("A('    <div class=\"toolbar-sep\"></div>')\n")
    f.write("A('    <div class=\"zoom-group\">')\n")
    f.write("A('      <button class=\"zoom-btn\" onclick=\"zoom(-1)\">-</button>')\n")
    f.write("A('      <span class=\"zoom-val\" id=\"zoomVal\">100%</span>')\n")
    f.write("A('      <button class=\"zoom-btn\" onclick=\"zoom(1)\">+</button>')\n")
    f.write("A('    </div>')\n")
    f.write("A('    <button class=\"toolbar-icon-btn\" title=\"'+chr(36866)+chr(24212)+chr(26174)+chr(31034)+'\" onclick=\"fitView()\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><path d=\"M8 3H5a2 2 0 0 0-2 2v3m18 0V5a2 2 0 0 0-2-2h-3m0 18h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3\"/></svg></button>')\n")
    f.write("A('    <div class=\"toolbar-sep\"></div>')\n")
    f.write("A('    <button class=\"toolbar-icon-btn\" title=\"'+chr(25764)+chr(38144)+'\" onclick=\"undo()\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><polyline points=\"9 14 4 9 9 4\"/><path d=\"M20 20v-7a4 4 0 0 0-4-4H4\"/></svg></button>')\n")
    f.write("A('    <button class=\"toolbar-icon-btn\" title=\"'+chr(37325)+chr(20570)+'\" onclick=\"redo()\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><polyline points=\"15 14 20 9 15 4\"/><path d=\"M4 20v-7a4 4 0 0 1 4-4h12\"/></svg></button>')\n")
    f.write("A('    <div class=\"canvas-toolbar-right\">')\n")
    f.write("A('      <button class=\"btn btn-default\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.5\"><polyline points=\"9 11 12 14 22 4\"/><path d=\"M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11\"/></svg>'+chr(26657)+chr(39564)+'</button>')\n")
    f.write("A('      <button class=\"btn btn-primary\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><path d=\"M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4\"/><polyline points=\"17 8 12 3 7 8\"/><line x1=\"12\" y1=\"3\" x2=\"12\" y2=\"15\"/></svg>'+chr(21457)+chr(24067)+chr(20837)+chr(24211)+'</button>')\n")
    f.write("A('    </div>')\n")
    f.write("A('  </div>')\n")
print('canvas toolbar written')

# CANVAS AREA with swimlane diagram
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('  <div class=\"canvas-wrap\" id=\"canvasWrap\">')\n")
    f.write("A('    <div class=\"canvas-bg\">')\n")
    f.write("A('      <div class=\"canvas-content\" id=\"canvasContent\">')\n")
    # Call view (swimlane)
    f.write("A('        <div id=\"callView\" class=\"swimlane-container\">')\n")
    # START node
    f.write("A('          <div style=\"position:relative;height:50px;margin-bottom:8px\">')\n")
    f.write("A('            <div class=\"node-start\" style=\"left:30px;top:7px\" title=\"START\"><svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"#fff\" stroke-width=\"2.5\"><polygon points=\"5 3 19 12 5 21 5 3\"/></svg></div>')\n")
    f.write("A('            <svg class=\"arrows-svg\" style=\"width:100%;height:50px\"><defs><marker id=\"ah\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"3\" orient=\"auto\"><path d=\"M0,0 L0,6 L8,3 z\" fill=\"#86909c\"/></marker></defs><line x1=\"66\" y1=\"25\" x2=\"160\" y2=\"25\" stroke=\"#86909c\" stroke-width=\"1.5\" marker-end=\"url(#ah)\"/></svg>')\n")
    f.write("A('          </div>')\n")
    # Swimlane 1: 用户服务
    f.write("A('          <div class=\"swimlane sl-blue\">')\n")
    f.write("A('            <div class=\"swimlane-label\">'+chr(29992)+chr(25143)+chr(26381)+chr(21153)+'</div>')\n")
    f.write("A('            <div class=\"swimlane-body\" style=\"height:140px\">')\n")
    f.write("A('              <div class=\"node\" style=\"left:80px;top:44px\" id=\"n1\" onclick=\"selectNode(this,'+chr(39)+'n1'+chr(39)+','+chr(39)+chr(27880)+chr(20876)+chr(25509)+chr(21475)+chr(39)+','+chr(39)+chr(29992)+chr(25143)+chr(26381)+chr(21153)+chr(39)+')\"><div class=\"node-name\">'+chr(27880)+chr(20876)+chr(25509)+chr(21475)+'</div><div class=\"node-svc\">'+chr(29992)+chr(25143)+chr(26381)+chr(21153)+'</div></div>')\n")
    f.write("A('              <div class=\"node\" style=\"left:280px;top:44px\" id=\"n2\" onclick=\"selectNode(this,'+chr(39)+'n2'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(29992)+chr(25143)+chr(26381)+chr(21153)+chr(39)+')\"><div class=\"node-name\">'+chr(39564)+chr(35777)+chr(29992)+chr(25143)+chr(20449)+chr(24687)+'</div><div class=\"node-svc\">'+chr(29992)+chr(25143)+chr(26381)+chr(21153)+'</div></div>')\n")
    f.write("A('              <div class=\"node\" style=\"left:480px;top:44px\" id=\"n3\" onclick=\"selectNode(this,'+chr(39)+'n3'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(29992)+chr(25143)+chr(26381)+chr(21153)+chr(39)+')\"><div class=\"node-name\">'+chr(21019)+chr(24314)+chr(29992)+chr(25143)+chr(36134)+chr(21495)+'</div><div class=\"node-svc\">'+chr(29992)+chr(25143)+chr(26381)+chr(21153)+'</div></div>')\n")
    f.write("A('              <svg class=\"arrows-svg\" style=\"width:700px;height:140px\">')\n")
    f.write("A('                <defs><marker id=\"ah1\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"3\" orient=\"auto\"><path d=\"M0,0 L0,6 L8,3 z\" fill=\"#1a6fe8\"/></marker><marker id=\"ah2\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"3\" orient=\"auto\"><path d=\"M0,0 L0,6 L8,3 z\" fill=\"#86909c\"/></marker></defs>')\n")
    f.write("A('                <line x1=\"210\" y1=\"70\" x2=\"280\" y2=\"70\" stroke=\"#1a6fe8\" stroke-width=\"1.5\" marker-end=\"url(#ah1)\"/>')\n")
    f.write("A('                <text x=\"230\" y=\"64\" font-size=\"11\" fill=\"#1a6fe8\">'+chr(35831)+chr(27714)+'</text>')\n")
    f.write("A('                <line x1=\"410\" y1=\"70\" x2=\"480\" y2=\"70\" stroke=\"#86909c\" stroke-width=\"1.5\" stroke-dasharray=\"4,3\" marker-end=\"url(#ah2)\"/>')\n")
    f.write("A('                <text x=\"425\" y=\"64\" font-size=\"11\" fill=\"#86909c\">'+chr(21709)+chr(24212)+'</text>')\n")
    f.write("A('              </svg>')\n")
    f.write("A('            </div>')\n")
    f.write("A('          </div>')\n")
print('swimlane1 written')

# Swimlane 2: 账号服务
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('          <div class=\"swimlane sl-green\">')\n")
    f.write("A('            <div class=\"swimlane-label\">'+chr(36134)+chr(21495)+chr(26381)+chr(21153)+'</div>')\n")
    f.write("A('            <div class=\"swimlane-body\" style=\"height:140px\">')\n")
    f.write("A('              <div class=\"node\" style=\"left:280px;top:44px\" id=\"n4\" onclick=\"selectNode(this,'+chr(39)+'n4'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(36134)+chr(21495)+chr(26381)+chr(21153)+chr(39)+')\"><div class=\"node-name\">'+chr(21457)+chr(36865)+chr(39564)+chr(35777)+chr(30721)+'</div><div class=\"node-svc\">'+chr(36134)+chr(21495)+chr(26381)+chr(21153)+'</div></div>')\n")
    f.write("A('              <div class=\"node\" style=\"left:480px;top:44px\" id=\"n5\" onclick=\"selectNode(this,'+chr(39)+'n5'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(36134)+chr(21495)+chr(26381)+chr(21153)+chr(39)+')\"><div class=\"node-name\">'+chr(28608)+chr(27963)+chr(36134)+chr(21495)+'</div><div class=\"node-svc\">'+chr(36134)+chr(21495)+chr(26381)+chr(21153)+'</div></div>')\n")
    f.write("A('              <svg class=\"arrows-svg\" style=\"width:700px;height:140px\">')\n")
    f.write("A('                <defs><marker id=\"ah3\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"3\" orient=\"auto\"><path d=\"M0,0 L0,6 L8,3 z\" fill=\"#86909c\"/></marker></defs>')\n")
    # Cross-lane arrow from n2 (swimlane1) to n4 (swimlane2) - shown as vertical dashed
    f.write("A('                <line x1=\"345\" y1=\"0\" x2=\"345\" y2=\"44\" stroke=\"#86909c\" stroke-width=\"1.5\" stroke-dasharray=\"4,3\" marker-end=\"url(#ah3)\"/>')\n")
    f.write("A('                <text x=\"350\" y=\"28\" font-size=\"11\" fill=\"#86909c\">'+chr(35843)+chr(29992)+'</text>')\n")
    f.write("A('                <line x1=\"410\" y1=\"70\" x2=\"480\" y2=\"70\" stroke=\"#86909c\" stroke-width=\"1.5\" marker-end=\"url(#ah3)\"/>')\n")
    f.write("A('                <text x=\"425\" y=\"64\" font-size=\"11\" fill=\"#86909c\">'+chr(21709)+chr(24212)+'</text>')\n")
    f.write("A('              </svg>')\n")
    f.write("A('            </div>')\n")
    f.write("A('          </div>')\n")
    # Swimlane 3: 消息服务
    f.write("A('          <div class=\"swimlane sl-orange\">')\n")
    f.write("A('            <div class=\"swimlane-label\">'+chr(28040)+chr(24687)+chr(26381)+chr(21153)+'</div>')\n")
    f.write("A('            <div class=\"swimlane-body\" style=\"height:120px\">')\n")
    f.write("A('              <div class=\"node\" style=\"left:480px;top:34px\" id=\"n6\" onclick=\"selectNode(this,'+chr(39)+'n6'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(28040)+chr(24687)+chr(26381)+chr(21153)+chr(39)+')\"><div class=\"node-name\">'+chr(21457)+chr(36865)+chr(27426)+chr(36814)+chr(37038)+chr(20214)+'</div><div class=\"node-svc\">'+chr(28040)+chr(24687)+chr(26381)+chr(21153)+'</div></div>')\n")
    f.write("A('              <svg class=\"arrows-svg\" style=\"width:700px;height:120px\">')\n")
    f.write("A('                <defs><marker id=\"ah4\" markerWidth=\"8\" markerHeight=\"8\" refX=\"6\" refY=\"3\" orient=\"auto\"><path d=\"M0,0 L0,6 L8,3 z\" fill=\"#ff7d00\"/></marker></defs>')\n")
    f.write("A('                <line x1=\"545\" y1=\"0\" x2=\"545\" y2=\"34\" stroke=\"#ff7d00\" stroke-width=\"1.5\" stroke-dasharray=\"4,3\" marker-end=\"url(#ah4)\"/>')\n")
    f.write("A('                <text x=\"550\" y=\"22\" font-size=\"11\" fill=\"#ff7d00\">'+chr(35302)+chr(21457)+'</text>')\n")
    f.write("A('              </svg>')\n")
    f.write("A('            </div>')\n")
    f.write("A('          </div>')\n")
    # END node row
    f.write("A('          <div style=\"position:relative;height:50px;margin-top:8px\">')\n")
    f.write("A('            <div class=\"node-end\" style=\"left:610px;top:7px\" title=\"END\"><svg width=\"12\" height=\"12\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"#fff\" stroke-width=\"2.5\"><rect x=\"3\" y=\"3\" width=\"18\" height=\"18\" rx=\"2\"/></svg></div>')\n")
    f.write("A('            <svg class=\"arrows-svg\" style=\"width:700px;height:50px\"><line x1=\"610\" y1=\"25\" x2=\"610\" y2=\"25\" stroke=\"#86909c\" stroke-width=\"1.5\"/></svg>')\n")
    f.write("A('          </div>')\n")
    f.write("A('        </div>')\n")  # end callView
print('swimlanes 2+3 written')

# TIMELINE VIEW (hidden by default)
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('        <div id=\"seqView\" class=\"timeline-view\" style=\"display:none\">')\n")
    f.write("A('          <div class=\"tl-header\">')\n")
    steps = [chr(27880)+chr(20876), chr(39564)+chr(35777), chr(21019)+chr(24314), chr(28608)+chr(27963), chr(21457)+chr(36865)]
    for s in steps:
        f.write("A('            <div class=\"tl-step\">" + s + "</div>')\n")
    f.write("A('          </div>')\n")
    # Row 1: 用户服务
    f.write("A('          <div class=\"tl-row\">')\n")
    f.write("A('            <div class=\"tl-svc\">'+chr(29992)+chr(25143)+chr(26381)+chr(21153)+'</div>')\n")
    f.write("A('            <div class=\"tl-cells\">')\n")
    f.write("A('              <div class=\"tl-cell\"><div class=\"tl-node\" onclick=\"selectNode(this,'+chr(39)+'n1'+chr(39)+','+chr(39)+chr(27880)+chr(20876)+chr(25509)+chr(21475)+chr(39)+','+chr(39)+chr(29992)+chr(25143)+chr(26381)+chr(21153)+chr(39)+')\">'+chr(27880)+chr(20876)+chr(25509)+chr(21475)+'</div><div class=\"tl-arrow\">\u2192</div></div>')\n")
    f.write("A('              <div class=\"tl-cell\"><div class=\"tl-node\" onclick=\"selectNode(this,'+chr(39)+'n2'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(29992)+chr(25143)+chr(26381)+chr(21153)+chr(39)+')\">'+chr(39564)+chr(35777)+chr(29992)+chr(25143)+'</div><div class=\"tl-arrow\">\u2192</div></div>')\n")
    f.write("A('              <div class=\"tl-cell\"><div class=\"tl-node\" onclick=\"selectNode(this,'+chr(39)+'n3'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(29992)+chr(25143)+chr(26381)+chr(21153)+chr(39)+')\">'+chr(21019)+chr(24314)+chr(36134)+chr(21495)+'</div></div>')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('            </div>')\n")
    f.write("A('          </div>')\n")
    # Row 2: 账号服务
    f.write("A('          <div class=\"tl-row\">')\n")
    f.write("A('            <div class=\"tl-svc\">'+chr(36134)+chr(21495)+chr(26381)+chr(21153)+'</div>')\n")
    f.write("A('            <div class=\"tl-cells\">')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('              <div class=\"tl-cell\"><div class=\"tl-node\" onclick=\"selectNode(this,'+chr(39)+'n4'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(36134)+chr(21495)+chr(26381)+chr(21153)+chr(39)+')\">'+chr(21457)+chr(36865)+chr(39564)+chr(35777)+chr(30721)+'</div><div class=\"tl-arrow\">\u2192</div></div>')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('              <div class=\"tl-cell\"><div class=\"tl-node\" onclick=\"selectNode(this,'+chr(39)+'n5'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(36134)+chr(21495)+chr(26381)+chr(21153)+chr(39)+')\">'+chr(28608)+chr(27963)+chr(36134)+chr(21495)+'</div></div>')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('            </div>')\n")
    f.write("A('          </div>')\n")
    # Row 3: 消息服务
    f.write("A('          <div class=\"tl-row\">')\n")
    f.write("A('            <div class=\"tl-svc\">'+chr(28040)+chr(24687)+chr(26381)+chr(21153)+'</div>')\n")
    f.write("A('            <div class=\"tl-cells\">')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('              <div class=\"tl-cell\"><div class=\"tl-node\" onclick=\"selectNode(this,'+chr(39)+'n6'+chr(39)+','+chr(39)+chr(39)+chr(39)+chr(39)+','+chr(39)+chr(28040)+chr(24687)+chr(26381)+chr(21153)+chr(39)+')\">'+chr(21457)+chr(36865)+chr(37038)+chr(20214)+'</div></div>')\n")
    f.write("A('              <div class=\"tl-cell\"></div>')\n")
    f.write("A('            </div>')\n")
    f.write("A('          </div>')\n")
    f.write("A('        </div>')\n")  # end seqView
    f.write("A('      </div>')\n")  # end canvas-content
    f.write("A('    </div>')\n")  # end canvas-bg
    f.write("A('  </div>')\n")  # end canvas-wrap
print('timeline view written')

# RIGHT PANEL
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('  <div class=\"right-panel\" id=\"rightPanel\">')\n")
    f.write("A('    <div class=\"panel-header\">')\n")
    f.write("A('      <span class=\"panel-title\">'+chr(25805)+chr(20316)+chr(23646)+chr(24615)+'</span>')\n")
    f.write("A('      <button class=\"close-btn\" onclick=\"closePanel()\"><svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><line x1=\"18\" y1=\"6\" x2=\"6\" y2=\"18\"/><line x1=\"6\" y1=\"6\" x2=\"18\" y2=\"18\"/></svg></button>')\n")
    f.write("A('    </div>')\n")
    f.write("A('    <div class=\"panel-body\">')\n")
    f.write("A('      <div class=\"form-row\">')\n")
    f.write("A('        <label class=\"form-label req\">'+chr(25805)+chr(20316)+chr(21517)+chr(31216)+'</label>')\n")
    f.write("A('        <input class=\"form-input\" id=\"propName\" type=\"text\">')\n")
    f.write("A('      </div>')\n")
    f.write("A('      <div class=\"form-row\">')\n")
    f.write("A('        <label class=\"form-label\">'+chr(25152)+chr(23646)+chr(26381)+chr(21153)+'</label>')\n")
    f.write("A('        <input class=\"form-input\" id=\"propSvc\" type=\"text\" readonly>')\n")
    f.write("A('      </div>')\n")
    f.write("A('      <div class=\"form-row\">')\n")
    f.write("A('        <label class=\"form-label\">'+chr(20107)+chr(20214)+chr(31867)+chr(22411)+'</label>')\n")
    f.write("A('        <select class=\"form-input\" id=\"propEvt\">')\n")
    f.write("A('          <option>'+chr(35831)+chr(27714)+'/'+chr(21709)+chr(24212)+'</option>')\n")
    f.write("A('          <option>'+chr(26080)+chr(24212)+chr(31572)+'</option>')\n")
    f.write("A('          <option>'+chr(21457)+chr(24067)+'/'+chr(35746)+chr(38405)+'</option>')\n")
    f.write("A('          <option>'+chr(20869)+chr(37096)+chr(25805)+chr(20316)+'</option>')\n")
    f.write("A('        </select>')\n")
    f.write("A('      </div>')\n")
    f.write("A('      <div class=\"form-row\">')\n")
    f.write("A('        <label class=\"form-label\">'+chr(35843)+chr(29992)+chr(26102)+chr(38388)+'</label>')\n")
    f.write("A('        <input class=\"form-input\" id=\"propTime\" type=\"text\" placeholder=\"e.g. 200ms\">')\n")
    f.write("A('      </div>')\n")
    f.write("A('      <div class=\"form-row\">')\n")
    f.write("A('        <label class=\"form-label\">'+chr(25551)+chr(36848)+'</label>')\n")
    f.write("A('        <textarea class=\"form-textarea\" id=\"propDesc\" rows=\"3\"></textarea>')\n")
    f.write("A('      </div>')\n")
    f.write("A('    </div>')\n")
    f.write("A('    <div class=\"panel-footer\">')\n")
    f.write("A('      <button class=\"btn btn-default\" onclick=\"closePanel()\">'+chr(21462)+chr(28040)+'</button>')\n")
    f.write("A('      <button class=\"btn btn-primary\" onclick=\"saveProps()\">'+chr(30830)+chr(35748)+'</button>')\n")
    f.write("A('    </div>')\n")
    f.write("A('  </div>')\n")  # end right-panel
    f.write("A('</div>')\n")  # end main
    f.write("A('</div>')\n")  # end body-layout
print('right panel written')

# MODAL
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('<div class=\"modal-overlay\" id=\"newChainModal\">')\n")
    f.write("A('  <div class=\"modal\">')\n")
    f.write("A('    <div class=\"modal-header\">')\n")
    f.write("A('      <span class=\"modal-title\">'+chr(26032)+chr(24314)+chr(19994)+chr(21153)+chr(38142)+'</span>')\n")
    f.write("A('      <button class=\"close-btn\" onclick=\"closeNewChainModal()\"><svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><line x1=\"18\" y1=\"6\" x2=\"6\" y2=\"18\"/><line x1=\"6\" y1=\"6\" x2=\"18\" y2=\"18\"/></svg></button>')\n")
    f.write("A('    </div>')\n")
    f.write("A('    <div class=\"modal-body\">')\n")
    f.write("A('      <div class=\"form-group\">')\n")
    f.write("A('        <label>'+chr(19994)+chr(21153)+chr(38142)+chr(21517)+chr(31216)+'<span class=\"req\">*</span></label>')\n")
    f.write("A('        <input class=\"form-input-lg\" id=\"newChainName\" type=\"text\" placeholder=\"'+chr(35831)+chr(36755)+chr(20837)+chr(19994)+chr(21153)+chr(38142)+chr(21517)+chr(31216)+'\">')\n")
    f.write("A('        <div class=\"error-msg\" id=\"nameErr\">'+chr(21517)+chr(31216)+chr(19981)+chr(33021)+chr(20026)+chr(31354)+'</div>')\n")
    f.write("A('      </div>')\n")
    f.write("A('      <div class=\"form-group\">')\n")
    f.write("A('        <label>'+chr(25551)+chr(36848)+'</label>')\n")
    f.write("A('        <textarea class=\"form-textarea-lg\" id=\"newChainDesc\" rows=\"3\" placeholder=\"'+chr(35831)+chr(36755)+chr(20837)+chr(19994)+chr(21153)+chr(38142)+chr(25551)+chr(36848)+'...\"></textarea>')\n")
    f.write("A('      </div>')\n")
    f.write("A('      <div class=\"form-group\">')\n")
    f.write("A('        <label>'+chr(20851)+chr(32852)+chr(21151)+chr(33021)+'</label>')\n")
    f.write("A('        <select class=\"form-select-lg\" id=\"newChainFunc\">')\n")
    f.write("A('          <option value=\"\">'+chr(35831)+chr(36873)+chr(25321)+chr(20851)+chr(32852)+chr(21151)+chr(33021)+'</option>')\n")
    f.write("A('          <option>'+chr(29992)+chr(25143)+chr(27880)+chr(20876)+'</option>')\n")
    f.write("A('          <option>'+chr(21830)+chr(21697)+chr(19979)+chr(21333)+'</option>')\n")
    f.write("A('          <option>'+chr(36864)+chr(27454)+chr(30003)+chr(35831)+'</option>')\n")
    f.write("A('          <option>'+chr(20248)+chr(24459)+chr(20238)+chr(31649)+chr(29702)+'</option>')\n")
    f.write("A('        </select>')\n")
    f.write("A('      </div>')\n")
    f.write("A('    </div>')\n")
    f.write("A('    <div class=\"modal-footer\">')\n")
    f.write("A('      <button class=\"btn btn-default\" onclick=\"closeNewChainModal()\">'+chr(21462)+chr(28040)+'</button>')\n")
    f.write("A('      <button class=\"btn btn-primary\" onclick=\"createChain()\">'+chr(30830)+chr(23450)+chr(21019)+chr(24314)+'</button>')\n")
    f.write("A('    </div>')\n")
    f.write("A('  </div>')\n")
    f.write("A('</div>')\n")
print('modal written')

# JAVASCRIPT part 1
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('<script>')\n")
    f.write("A('var zoomLevel = 100;')\n")
    f.write("A('var selectedNode = null;')\n")
    f.write("A('var currentView = '+chr(39)+'call'+chr(39)+';')\n")
    f.write("A('function zoom(dir) {')\n")
    f.write("A('  zoomLevel = Math.max(25, Math.min(200, zoomLevel + dir * 10));')\n")
    f.write("A('  document.getElementById('+chr(39)+'zoomVal'+chr(39)+').textContent = zoomLevel + '+chr(39)+'%'+chr(39)+';')\n")
    f.write("A('  document.getElementById('+chr(39)+'canvasContent'+chr(39)+').style.transform = '+chr(39)+'scale('+chr(39)+' + (zoomLevel/100) + '+chr(39)+')'+chr(39)+';')\n")
    f.write("A('}')\n")
    f.write("A('function fitView() {')\n")
    f.write("A('  zoomLevel = 100;')\n")
    f.write("A('  document.getElementById('+chr(39)+'zoomVal'+chr(39)+').textContent = '+chr(39)+'100%'+chr(39)+';')\n")
    f.write("A('  document.getElementById('+chr(39)+'canvasContent'+chr(39)+').style.transform = '+chr(39)+'scale(1)'+chr(39)+';')\n")
    f.write("A('  document.getElementById('+chr(39)+'canvasWrap'+chr(39)+').scrollTo(0,0);')\n")
    f.write("A('}')\n")
    f.write("A('function undo() { console.log('+chr(39)+'undo'+chr(39)+'); }')\n")
    f.write("A('function redo() { console.log('+chr(39)+'redo'+chr(39)+'); }')\n")
    f.write("A('function switchView(v) {')\n")
    f.write("A('  currentView = v;')\n")
    f.write("A('  document.getElementById('+chr(39)+'callView'+chr(39)+').style.display = v==='+chr(39)+'call'+chr(39)+' ? '+chr(39)+'flex'+chr(39)+' : '+chr(39)+'none'+chr(39)+';')\n")
    f.write("A('  document.getElementById('+chr(39)+'seqView'+chr(39)+').style.display = v==='+chr(39)+'seq'+chr(39)+' ? '+chr(39)+'block'+chr(39)+' : '+chr(39)+'none'+chr(39)+';')\n")
    f.write("A('  document.getElementById('+chr(39)+'btnCall'+chr(39)+').classList.toggle('+chr(39)+'active'+chr(39)+', v==='+chr(39)+'call'+chr(39)+');')\n")
    f.write("A('  document.getElementById('+chr(39)+'btnSeq'+chr(39)+').classList.toggle('+chr(39)+'active'+chr(39)+', v==='+chr(39)+'seq'+chr(39)+');')\n")
    f.write("A('}')\n")
print('JS part1 written')

# JAVASCRIPT part 2
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('function selectNode(el, id, name, svc) {')\n")
    f.write("A('  if (selectedNode) selectedNode.classList.remove('+chr(39)+'selected'+chr(39)+');')\n")
    f.write("A('  el.classList.add('+chr(39)+'selected'+chr(39)+');')\n")
    f.write("A('  selectedNode = el;')\n")
    f.write("A('  var nm = name || (el.querySelector('+chr(39)+'.node-name'+chr(39)+') ? el.querySelector('+chr(39)+'.node-name'+chr(39)+').textContent : el.textContent.trim());')\n")
    f.write("A('  document.getElementById('+chr(39)+'propName'+chr(39)+').value = nm;')\n")
    f.write("A('  document.getElementById('+chr(39)+'propSvc'+chr(39)+').value = svc || '+chr(39)+chr(39)+';')\n")
    f.write("A('  document.getElementById('+chr(39)+'rightPanel'+chr(39)+').classList.add('+chr(39)+'open'+chr(39)+');')\n")
    f.write("A('}')\n")
    f.write("A('function closePanel() {')\n")
    f.write("A('  document.getElementById('+chr(39)+'rightPanel'+chr(39)+').classList.remove('+chr(39)+'open'+chr(39)+');')\n")
    f.write("A('  if (selectedNode) { selectedNode.classList.remove('+chr(39)+'selected'+chr(39)+'); selectedNode = null; }')\n")
    f.write("A('}')\n")
    f.write("A('function saveProps() { closePanel(); }')\n")
    f.write("A('function selectChain(el) {')\n")
    f.write("A('  document.querySelectorAll('+chr(39)+'.chain-item'+chr(39)+').forEach(function(i){i.classList.remove('+chr(39)+'active'+chr(39)+');});')\n")
    f.write("A('  el.classList.add('+chr(39)+'active'+chr(39)+');')\n")
    f.write("A('}')\n")
print('JS part2 written')

# JAVASCRIPT part 3 - modal functions
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("A('function openNewChainModal() {')\n")
    f.write("A('  document.getElementById('+chr(39)+'newChainModal'+chr(39)+').classList.add('+chr(39)+'open'+chr(39)+');')\n")
    f.write("A('  document.getElementById('+chr(39)+'newChainName'+chr(39)+').value = '+chr(39)+chr(39)+';')\n")
    f.write("A('  document.getElementById('+chr(39)+'newChainDesc'+chr(39)+').value = '+chr(39)+chr(39)+';')\n")
    f.write("A('  document.getElementById('+chr(39)+'nameErr'+chr(39)+').classList.remove('+chr(39)+'show'+chr(39)+');')\n")
    f.write("A('}')\n")
    f.write("A('function closeNewChainModal() {')\n")
    f.write("A('  document.getElementById('+chr(39)+'newChainModal'+chr(39)+').classList.remove('+chr(39)+'open'+chr(39)+');')\n")
    f.write("A('}')\n")
    f.write("A('function createChain() {')\n")
    f.write("A('  var name = document.getElementById('+chr(39)+'newChainName'+chr(39)+').value.trim();')\n")
    f.write("A('  if (!name) { document.getElementById('+chr(39)+'nameErr'+chr(39)+').classList.add('+chr(39)+'show'+chr(39)+'); return; }')\n")
    f.write("A('  var list = document.getElementById('+chr(39)+'chainList'+chr(39)+');')\n")
    f.write("A('  var item = document.createElement('+chr(39)+'div'+chr(39)+');')\n")
    f.write("A('  item.className = '+chr(39)+'chain-item'+chr(39)+';')\n")
    f.write("A('  item.setAttribute('+chr(39)+'onclick'+chr(39)+','+chr(39)+'selectChain(this)'+chr(39)+');')\n")
    # innerHTML - build using chr() to avoid quote issues
    q = chr(34)
    svg_icon = ('<svg class=' + q + 'chain-icon' + q + ' viewBox=' + q + '0 0 24 24' + q +
                ' fill=' + q + 'none' + q + ' stroke=' + q + 'currentColor' + q +
                ' stroke-width=' + q + '1.5' + q + '><path d=' + q +
                'M13 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z' + q +
                '/><polyline points=' + q + '13 2 13 9 20 9' + q + '/></svg>')
    span_open = '<span class=' + q + 'chain-name' + q + '>'
    more_btn = ('<button class=' + q + 'more-btn' + q + '><svg width=' + q + '14' + q +
                ' height=' + q + '14' + q + ' viewBox=' + q + '0 0 24 24' + q +
                ' fill=' + q + 'none' + q + ' stroke=' + q + 'currentColor' + q +
                ' stroke-width=' + q + '2' + q + '><circle cx=' + q + '12' + q +
                ' cy=' + q + '5' + q + ' r=' + q + '1' + q + '/><circle cx=' + q +
                '12' + q + ' cy=' + q + '12' + q + ' r=' + q + '1' + q +
                '/><circle cx=' + q + '12' + q + ' cy=' + q + '19' + q +
                ' r=' + q + '1' + q + '/></svg></button>')
    inner = svg_icon + span_open + "'+chr(39)+' + name + '+chr(39)+'</span>" + more_btn
    f.write("A('  item.innerHTML = '+chr(39)+'" + inner + "'+chr(39)+';')\n")
    f.write("A('  list.appendChild(item);')\n")
    f.write("A('  closeNewChainModal();')\n")
    f.write("A('}')\n")
    f.write("A('document.getElementById('+chr(39)+'newChainModal'+chr(39)+').addEventListener('+chr(39)+'click'+chr(39)+', function(e) {')\n")
    f.write("A('  if (e.target === this) closeNewChainModal();')\n")
    f.write("A('});')\n")
    f.write("A('</script>')\n")
    f.write("A('</body>')\n")
    f.write("A('</html>')\n")
print('JS part3 written')

# Final write
with open('D:/vscode_project/_make_ywbp.py', 'a', encoding='utf-8') as f:
    f.write("\n")
    f.write("# Write output\n")
    f.write("with open(OUT, 'w', encoding='utf-8') as _f:\n")
    f.write("    _f.write(chr(10).join(L))\n")
    f.write("print('Written:', OUT)\n")
print('footer written')
