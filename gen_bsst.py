# gen_bsst.py — NR-7-DEPLOY 部署视图 HTML prototype generator
OUT = r"D:\桌面\需求设计\原型输出\0520-设计空间-部署视图.html"

import os
os.makedirs(os.path.dirname(OUT), exist_ok=True)

L = []
a = L.append

a('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">')
a('<meta name="viewport" content="width=device-width,initial-scale=1">')
a('<title>部署视图 - Nexus Workbench</title>')
a('<style>')
a('*{box-sizing:border-box;margin:0;padding:0}')
a('body{font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;font-size:14px;color:#1d2129;background:#f2f4f7;display:flex;flex-direction:column;height:100vh;overflow:hidden}')
a('.topbar{height:48px;background:#fff;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;padding:0 16px;gap:12px;flex-shrink:0;z-index:10}')
a('.logo{font-size:15px;font-weight:700;color:#1a6fe8;white-space:nowrap}')
a('.breadcrumb{display:flex;align-items:center;gap:6px;color:#86909c;font-size:13px;flex:1}')
a('.breadcrumb .sep{color:#c9cdd4}.breadcrumb .cur{color:#1d2129;font-weight:500}')
a('.avatar{width:28px;height:28px;border-radius:50%;background:#1a6fe8;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:600;cursor:pointer}')
a('.layout{display:flex;flex:1;overflow:hidden}')
a('.sidebar{width:220px;background:#fff;border-right:1px solid #e5e6eb;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto}')
a('.sb-hd{padding:10px 12px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #e5e6eb}')
a('.sb-title{font-size:13px;font-weight:600;color:#1d2129}')
a('.sb-add{background:none;border:none;cursor:pointer;color:#4e5969;width:22px;height:22px;display:flex;align-items:center;justify-content:center;border-radius:4px}')
a('.sb-add:hover{background:#f2f4f7;color:#1a6fe8}')
a('.sb-list{padding:6px 0}')
a('.sb-item{padding:7px 12px 7px 16px;cursor:pointer;display:flex;align-items:center;gap:7px;color:#4e5969;font-size:13px;margin:1px 6px;border-radius:4px}')
a('.sb-item:hover{background:#f2f4f7}.sb-item.active{background:#e6f4ff;color:#1a6fe8;font-weight:500}')
a('.sb-dot{width:6px;height:6px;border-radius:50%;background:currentColor;flex-shrink:0}')
a('.sb-sep{height:1px;background:#e5e6eb;margin:6px 0}')
a('.sb-sec{padding:4px 16px;font-size:12px;color:#86909c;font-weight:500}')
a('.sb-new{margin:8px;padding:7px;border:1px dashed #c9cdd4;background:none;border-radius:6px;cursor:pointer;color:#86909c;font-size:13px;display:flex;align-items:center;justify-content:center;gap:5px;width:calc(100% - 16px)}')
a('.sb-new:hover{border-color:#1a6fe8;color:#1a6fe8;background:#e6f4ff}')
a('.main{flex:1;display:flex;flex-direction:column;overflow:hidden}')
a('.main-hd{padding:10px 20px;background:#fff;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;gap:10px;flex-shrink:0}')
a('.main-title{font-size:16px;font-weight:600;color:#1d2129}')
a('.badge{display:inline-flex;align-items:center;padding:2px 8px;border-radius:4px;font-size:12px;font-weight:500}')
a('.bg{background:#f2f3f5;color:#86909c}.bb{background:#e8f3ff;color:#1a6fe8}.bo{background:#fff7e8;color:#ff7d00}')
a('.spacer{flex:1}')
a('.btn{padding:6px 14px;border-radius:6px;font-size:13px;cursor:pointer;border:1px solid #e5e6eb;background:#fff;color:#1d2129;display:inline-flex;align-items:center;gap:5px;font-family:inherit;white-space:nowrap}')
a('.btn:hover{background:#f2f4f7}.btn-p{background:#1a6fe8;color:#fff;border-color:#1a6fe8}.btn-p:hover{background:#1562d0}')
a('.btn-s{background:#00b42a;color:#fff;border-color:#00b42a}.btn-s:hover{background:#009a24}')
a('.tabs{padding:0 20px;background:#fff;border-bottom:1px solid #e5e6eb;display:flex;flex-shrink:0}')
a('.tab{padding:11px 16px;cursor:pointer;font-size:14px;color:#4e5969;border-bottom:2px solid transparent;margin-bottom:-1px}')
a('.tab:hover{color:#1a6fe8}.tab.active{color:#1a6fe8;border-bottom-color:#1a6fe8;font-weight:500}')
a('.tc{flex:1;overflow-y:auto;padding:20px}.tp{display:none}.tp.active{display:block}')
a('.desc{color:#86909c;font-size:13px;margin-bottom:16px}')
a('.flow{display:flex;align-items:flex-start;gap:0;overflow-x:auto;padding-bottom:8px}')
a('.fs{flex-shrink:0;width:162px}')
a('.fa{flex-shrink:0;display:flex;align-items:center;padding:0 4px;margin-top:38px}')
a('.sc{background:#fff;border:1px solid #e5e6eb;border-radius:8px;padding:12px}')
a('.sh{display:flex;align-items:center;gap:6px;margin-bottom:8px}')
a('.sn{width:20px;height:20px;border-radius:50%;background:#1a6fe8;color:#fff;font-size:11px;font-weight:600;display:flex;align-items:center;justify-content:center;flex-shrink:0}')
a('.sa{display:flex;flex-direction:column;gap:4px}')
a('.ai{background:#f2f4f7;border-radius:4px;padding:4px 8px;font-size:12px;color:#1d2129;display:flex;align-items:center;gap:4px}')
a('.ai .dh{color:#c9cdd4;cursor:grab}.ai .db{margin-left:auto;color:#c9cdd4;cursor:pointer;background:none;border:none;padding:0;font-size:14px;line-height:1}')
a('.ai .db:hover{color:#f53f3f}')
a('.sf{margin-top:8px;font-size:11px;color:#86909c;border-top:1px solid #f2f4f7;padding-top:6px}')
a('.asb{flex-shrink:0;display:flex;align-items:center;justify-content:center;margin-top:18px;padding:0 6px}')
a('.asb button{width:32px;height:32px;border:1px dashed #c9cdd4;background:#fff;border-radius:6px;cursor:pointer;color:#86909c;font-size:18px;display:flex;align-items:center;justify-content:center}')
a('.asb button:hover{border-color:#1a6fe8;color:#1a6fe8;background:#e6f4ff}')
a('table{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;border:1px solid #e5e6eb}')
a('th{padding:10px 14px;text-align:left;font-size:13px;font-weight:500;color:#86909c;background:#f7f8fa;border-bottom:1px solid #e5e6eb}')
a('td{padding:10px 14px;font-size:13px;color:#1d2129;border-bottom:1px solid #f2f4f7}')
a('tr:last-child td{border-bottom:none}tr:hover td{background:#f7f8fa}')
a('.nt{display:inline-flex;align-items:center;padding:2px 6px;background:#f2f3f5;border-radius:4px;font-size:12px;color:#4e5969;margin:1px}')
a('.ns{margin-top:20px}.ns-t{font-size:14px;font-weight:600;color:#1d2129;margin-bottom:12px}')
a('.nl{display:flex;gap:12px;flex-wrap:wrap}')
a('.nc{background:#fff;border:1px solid #e5e6eb;border-radius:8px;padding:12px 16px;display:flex;align-items:center;gap:10px;min-width:200px}')
a('.nd{width:8px;height:8px;border-radius:50%;flex-shrink:0}.nd.on{background:#00b42a}.nd.off{background:#f53f3f}')
a('.ni{flex:1}.nn{font-size:13px;font-weight:500;color:#1d2129}.nip{font-size:12px;color:#86909c}')
a('.nst{font-size:12px}.nst.on{color:#00b42a}.nst.off{color:#f53f3f}')
a('.mo{position:fixed;inset:0;background:rgba(0,0,0,.45);z-index:1000;display:none;align-items:center;justify-content:center}')
a('.mo.show{display:flex}')
a('.md{background:#fff;border-radius:10px;width:480px;max-width:90vw;box-shadow:0 8px 32px rgba(0,0,0,.18);overflow:hidden}')
a('.mh{padding:16px 20px;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;justify-content:space-between}')
a('.mt{font-size:16px;font-weight:600;color:#1d2129}')
a('.mc{background:none;border:none;cursor:pointer;color:#86909c;font-size:20px;line-height:1}')
a('.mc:hover{color:#1d2129}.mb{padding:20px}.mf{padding:12px 20px;border-top:1px solid #e5e6eb;display:flex;justify-content:flex-end;gap:8px}')
a('.di{background:#f7f8fa;border-radius:6px;padding:12px;font-size:13px;color:#4e5969;margin-bottom:12px;line-height:1.7}')
a('.pw{margin:12px 0}.pl{display:flex;justify-content:space-between;font-size:12px;color:#86909c;margin-bottom:6px}')
a('.pb{height:8px;background:#f2f4f7;border-radius:4px;overflow:hidden}.pf{height:100%;background:#1a6fe8;border-radius:4px}')
a('.dl{background:#1d2129;border-radius:6px;padding:12px;font-size:12px;font-family:monospace;color:#c9cdd4;max-height:160px;overflow-y:auto;margin-top:12px}')
a('.ll{padding:2px 0;display:flex;align-items:flex-start;gap:8px}.lok{color:#00b42a}.lrun{color:#1a6fe8}.lwait{color:#86909c}')
a('.fi{margin-bottom:14px}.fl{font-size:13px;color:#1d2129;margin-bottom:5px;display:block}.fl .req{color:#f53f3f;margin-left:2px}')
a('.inp,.sel,.ta{width:100%;padding:7px 10px;border:1px solid #e5e6eb;border-radius:6px;font-size:13px;font-family:inherit;color:#1d2129;outline:none}')
a('.inp:focus,.sel:focus,.ta:focus{border-color:#1a6fe8;box-shadow:0 0 0 2px rgba(26,111,232,.1)}.ta{resize:vertical;min-height:72px}')
a('</style></head><body>')

# TOPBAR
a('<div class="topbar">')
a('<div class="logo">Nexus Workbench</div>')
a('<div class="breadcrumb">')
a('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 9l9-7 9 7v11a2 2 0 01-2 2H5a2 2 0 01-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>')
a('<span>项目设计</span><span class="sep">/</span><span>电商平台重构项目</span><span class="sep">/</span><span class="cur">部署视图</span>')
a('</div>')
a('<div class="avatar">张</div>')
a('</div>')

# LAYOUT
a('<div class="layout">')

# SIDEBAR
a('<div class="sidebar">')
a('<div class="sb-hd"><span class="sb-title">部署设计</span>')
a('<button class="sb-add" onclick="openNewModal()" title="新建">')
a('<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>')
a('</button></div>')
a('<div class="sb-list">')
a('<div class="sb-item active" onclick="selItem(this)"><span class="sb-dot"></span>v1.0-生产部署</div>')
a('<div class="sb-item" onclick="selItem(this)"><span class="sb-dot"></span>v0.9-测试部署</div>')
a('<div class="sb-item" onclick="selItem(this)"><span class="sb-dot"></span>v0.8-开发部署</div>')
a('<div class="sb-sep"></div>')
a('<div class="sb-sec">配置管理</div>')
a('<div class="sb-item" onclick="selItem(this)"><span class="sb-dot"></span>生产环境配置 v2</div>')
a('<div class="sb-item" onclick="selItem(this)"><span class="sb-dot"></span>测试环境配置 v1</div>')
a('</div>')
a('<button class="sb-new" onclick="openNewModal()">')
a('<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>')
a('新建部署设计</button>')
a('</div>')

# MAIN
a('<div class="main">')
a('<div class="main-hd">')
a('<span class="main-title">v1.0-生产部署</span>')
a('<span class="badge bg">草稿</span>')
a('<div class="spacer"></div>')
a('<button class="btn btn-p">')
a('<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M22 2L11 13"/><path d="M22 2L15 22 11 13 2 9l20-7z"/></svg>')
a('发布部署设计</button>')
a('<button class="btn btn-s" onclick="openDeployModal()">')
a('<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><polygon points="5 3 19 12 5 21 5 3"/></svg>')
a('开始部署</button>')
a('<button class="btn">')
a('<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>')
a('部署记录</button>')
a('</div>')

# TABS
a('<div class="tabs">')
a('<div class="tab active" onclick="switchTab(\'order\',this)">部署顺序设计</div>')
a('<div class="tab" onclick="switchTab(\'node\',this)">部署节点设计</div>')
a('</div>')

# TAB CONTENT
a('<div class="tc">')

# TAB 1 - 部署顺序设计
a('<div class="tp active" id="tab-order">')
a('<p class="desc">配置应用的部署顺序，支持串行和并行部署策略</p>')
a('<div class="flow">')

# Step 1
a('<div class="fs"><div class="sc">')
a('<div class="sh"><div class="sn">1</div><span class="badge bb">串行</span></div>')
a('<div class="sa"><div class="ai"><span class="dh">⠿</span>用户服务<button class="db" title="移除">×</button></div></div>')
a('<div class="sf">失败策略: 停止</div>')
a('</div></div>')

a('<div class="fa"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#c9cdd4" stroke-width="1.5"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>')

# Step 2
a('<div class="fs"><div class="sc">')
a('<div class="sh"><div class="sn">2</div><span class="badge bo">并行</span></div>')
a('<div class="sa">')
a('<div class="ai"><span class="dh">⠿</span>订单服务<button class="db" title="移除">×</button></div>')
a('<div class="ai"><span class="dh">⠿</span>商品服务<button class="db" title="移除">×</button></div>')
a('</div>')
a('<div class="sf">失败策略: 停止</div>')
a('</div></div>')

a('<div class="fa"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#c9cdd4" stroke-width="1.5"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>')

# Step 3
a('<div class="fs"><div class="sc">')
a('<div class="sh"><div class="sn">3</div><span class="badge bb">串行</span></div>')
a('<div class="sa"><div class="ai"><span class="dh">⠿</span>支付服务<button class="db" title="移除">×</button></div></div>')
a('<div class="sf">失败策略: 停止</div>')
a('</div></div>')

a('<div class="fa"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#c9cdd4" stroke-width="1.5"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg></div>')

# Step 4
a('<div class="fs"><div class="sc">')
a('<div class="sh"><div class="sn">4</div><span class="badge bb">串行</span></div>')
a('<div class="sa"><div class="ai"><span class="dh">⠿</span>网关服务<button class="db" title="移除">×</button></div></div>')
a('<div class="sf">失败策略: 停止</div>')
a('</div></div>')

a('<div class="asb"><button title="添加步骤">+</button></div>')
a('</div>')  # /flow
a('</div>')  # /tab-order

# TAB 2 - 部署节点设计
a('<div class="tp" id="tab-node">')
a('<p class="desc">配置各应用的部署节点、副本数和资源配额</p>')
a('<table><thead><tr>')
a('<th>应用名称</th><th>部署节点</th><th>副本数</th><th>CPU限制</th><th>内存限制</th><th>操作</th>')
a('</tr></thead><tbody>')
rows = [
    ('用户服务',  ['节点1','节点2'], '2', '500m',  '512Mi'),
    ('订单服务',  ['节点1','节点3'], '3', '1000m', '1Gi'),
    ('商品服务',  ['节点2','节点3'], '2', '500m',  '512Mi'),
    ('支付服务',  ['节点1'],         '1', '2000m', '2Gi'),
    ('网关服务',  ['节点1','节点2','节点3'], '3', '500m', '256Mi'),
]
for name, nodes, rep, cpu, mem in rows:
    tags = ''.join(f'<span class="nt">{n}</span>' for n in nodes)
    a(f'<tr><td>{name}</td><td>{tags}</td><td>{rep}</td><td>{cpu}</td><td>{mem}</td>')
    a('<td><button class="btn" style="padding:3px 10px;font-size:12px">编辑</button></td></tr>')
a('</tbody></table>')

# Node status
a('<div class="ns"><div class="ns-t">节点管理</div><div class="nl">')
nodes_info = [('节点1','192.168.1.10','on','在线'),('节点2','192.168.1.11','on','在线'),('节点3','192.168.1.12','off','离线')]
for nn, ip, cls, label in nodes_info:
    a(f'<div class="nc"><div class="nd {cls}"></div><div class="ni"><div class="nn">{nn}</div><div class="nip">{ip}</div></div><span class="nst {cls}">{label}</span></div>')
a('</div></div>')
a('</div>')  # /tab-node

a('</div>')  # /tc
a('</div>')  # /main
a('</div>')  # /layout

# DEPLOY MODAL
a('<div class="mo" id="deployModal">')
a('<div class="md">')
a('<div class="mh"><span class="mt">确认部署</span><button class="mc" onclick="closeDeployModal()">&#x2715;</button></div>')
a('<div class="mb">')
a('<div id="dConfirm"><div class="di">即将部署 <strong>v1.0-生产部署</strong>，共 <strong>5</strong> 个应用。确认？</div></div>')
a('<div id="dProgress" style="display:none">')
a('<div class="pw"><div class="pl"><span>部署进度</span><span>60%</span></div><div class="pb"><div class="pf" style="width:60%"></div></div></div>')
a('<div class="dl">')
a('<div class="ll"><span class="lok">&#x2713;</span><span>[10:32:01] 用户服务 部署成功</span></div>')
a('<div class="ll"><span class="lok">&#x2713;</span><span>[10:32:18] 订单服务 部署成功</span></div>')
a('<div class="ll"><span class="lok">&#x2713;</span><span>[10:32:18] 商品服务 部署成功</span></div>')
a('<div class="ll"><span class="lrun">&#x25B6;</span><span>[10:32:35] 支付服务 部署中...</span></div>')
a('<div class="ll"><span class="lwait">&#x25CB;</span><span>[--:--:--] 网关服务 等待中</span></div>')
a('</div></div>')
a('</div>')
a('<div class="mf" id="dFooter">')
a('<button class="btn" onclick="closeDeployModal()">取消</button>')
a('<button class="btn btn-s" onclick="confirmDeploy()">确认部署</button>')
a('</div></div></div>')

# NEW DESIGN MODAL
a('<div class="mo" id="newModal">')
a('<div class="md">')
a('<div class="mh"><span class="mt">新建部署设计</span><button class="mc" onclick="closeNewModal()">&#x2715;</button></div>')
a('<div class="mb">')
a('<div class="fi"><label class="fl">设计名称<span class="req">*</span></label>')
a('<input class="inp" id="newName" type="text" placeholder="如 v1.1-灰度部署"></div>')
a('<div class="fi"><label class="fl">目标环境</label>')
a('<select class="sel"><option value="">请选择目标环境</option><option>生产环境</option><option>测试环境</option><option>开发环境</option><option>预发布环境</option></select></div>')
a('<div class="fi"><label class="fl">描述</label>')
a('<textarea class="ta" placeholder="请输入描述信息（选填）"></textarea></div>')
a('</div>')
a('<div class="mf"><button class="btn" onclick="closeNewModal()">取消</button>')
a('<button class="btn btn-p" onclick="submitNew()">确认创建</button>')
a('</div></div></div>')

# JS
a('<script>')
a('function switchTab(n,el){document.querySelectorAll(".tab").forEach(function(t){t.classList.remove("active")});document.querySelectorAll(".tp").forEach(function(p){p.classList.remove("active")});el.classList.add("active");document.getElementById("tab-"+n).classList.add("active")}')
a('function selItem(el){document.querySelectorAll(".sb-item").forEach(function(i){i.classList.remove("active")});el.classList.add("active")}')
a('function openDeployModal(){document.getElementById("dConfirm").style.display="";document.getElementById("dProgress").style.display="none";document.getElementById("dFooter").innerHTML=\'<button class="btn" onclick="closeDeployModal()">取消</button><button class="btn btn-s" onclick="confirmDeploy()">确认部署</button>\';document.getElementById("deployModal").classList.add("show")}')
a('function closeDeployModal(){document.getElementById("deployModal").classList.remove("show")}')
a('function confirmDeploy(){document.getElementById("dConfirm").style.display="none";document.getElementById("dProgress").style.display="";document.getElementById("dFooter").innerHTML=\'<button class="btn" onclick="closeDeployModal()">关闭</button>\'}')
a('function openNewModal(){document.getElementById("newModal").classList.add("show")}')
a('function closeNewModal(){document.getElementById("newModal").classList.remove("show")}')
a('function submitNew(){var el=document.getElementById("newName");var v=el.value.trim();if(!v){el.focus();el.style.borderColor="#f53f3f";return}el.style.borderColor="";var list=document.querySelector(".sb-list");var item=document.createElement("div");item.className="sb-item";item.innerHTML=\'<span class="sb-dot"></span>\'+v;item.onclick=function(){selItem(this)};list.insertBefore(item,list.children[0]);closeNewModal();el.value=""}')
a('document.querySelectorAll(".mo").forEach(function(o){o.addEventListener("click",function(e){if(e.target===o)o.classList.remove("show")})})')
a('</script>')
a('</body></html>')

html = '\n'.join(L)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(html)
print('Written:', OUT)
