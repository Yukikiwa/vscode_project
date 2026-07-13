# gen_sjmx.py - 数据建模 (Data Modeling, NR-5) HTML prototype generator
import os

OUT = r"D:\桌面\需求设计\原型输出\0520-设计空间-数据建模.html"
os.makedirs(os.path.dirname(OUT), exist_ok=True)

L = []
A = L.append

# ── HEAD + CSS ────────────────────────────────────────────────────────────────
A('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">')
A('<meta name="viewport" content="width=device-width,initial-scale=1.0">')
A('<title>数据建模 - Nexus Workbench</title><style>')
A("*{box-sizing:border-box;margin:0;padding:0}")
A("body{font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:14px;color:#1d2129;background:#f2f4f7;height:100vh;display:flex;flex-direction:column;overflow:hidden}")
A(".topbar{height:48px;background:#fff;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;padding:0 16px;gap:10px;flex-shrink:0;z-index:100}")
A(".logo{font-size:15px;font-weight:600;color:#1a6fe8;white-space:nowrap}")
A(".sep{width:1px;height:20px;background:#e5e6eb}")
A(".bc{display:flex;align-items:center;gap:5px;font-size:13px;color:#86909c;flex:1}")
A(".bc span{color:#4e5969}.bc .cur{color:#1d2129;font-weight:500}.bc i{color:#c9cdd4}")
A(".tr-right{margin-left:auto;display:flex;align-items:center;gap:10px}")
A(".ib{width:30px;height:30px;border-radius:5px;border:none;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#4e5969}")
A(".ib:hover{background:#f2f4f7}")
A(".av{width:28px;height:28px;border-radius:50%;background:#1a6fe8;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:600;cursor:pointer}")
A(".body{display:flex;flex:1;overflow:hidden}")
# Sidebar
A(".sb{width:220px;background:#fff;border-right:1px solid #e5e6eb;display:flex;flex-direction:column;flex-shrink:0;overflow:hidden}")
A(".sb-hd{padding:10px 14px 8px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #f2f4f7;flex-shrink:0}")
A(".sb-hd-t{font-size:13px;font-weight:600;color:#1d2129}")
A(".sb-add{width:22px;height:22px;border-radius:4px;border:none;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#86909c}")
A(".sb-add:hover{background:#f2f4f7;color:#1a6fe8}")
A(".sb-tree{flex:1;overflow-y:auto;padding:4px 0}")
A(".tr{display:flex;align-items:center;gap:5px;padding:6px 10px;cursor:pointer;color:#4e5969;font-size:13px;user-select:none;border-radius:4px;margin:1px 6px;transition:background .12s}")
A(".tr:hover{background:#f2f4f7}.tr.act{background:#e6f4ff;color:#1a6fe8;font-weight:500}")
A(".arr{width:13px;height:13px;flex-shrink:0;transition:transform .2s;color:#c9cdd4}.arr.op{transform:rotate(90deg)}.arr.hid{visibility:hidden}")
A(".ni{width:14px;height:14px;flex-shrink:0}")
A(".ch{padding-left:14px;display:none}.ch.op{display:block}")
A(".sb-ft{padding:10px 12px;border-top:1px solid #e5e6eb;flex-shrink:0}")
A(".btn-nt{width:100%;padding:6px;border:1px dashed #c9cdd4;border-radius:4px;background:none;color:#4e5969;font-size:13px;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:4px;transition:all .15s}")
A(".btn-nt:hover{border-color:#1a6fe8;color:#1a6fe8;background:#e6f4ff}")
# Main
A(".main{flex:1;display:flex;flex-direction:column;overflow:hidden;min-width:0}")
A(".toolbar{padding:10px 16px;background:#fff;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;gap:8px;flex-shrink:0}")
A(".si{display:flex;align-items:center;gap:6px;border:1px solid #e5e6eb;border-radius:5px;padding:0 8px;height:30px;background:#f7f8fa;width:190px;transition:all .15s}")
A(".si:focus-within{border-color:#1a6fe8;background:#fff;box-shadow:0 0 0 2px rgba(26,111,232,.1)}")
A(".si input{border:none;outline:none;font-size:13px;color:#1d2129;width:100%;background:transparent}")
A(".si input::placeholder{color:#c9cdd4}")
A(".fg{display:flex;border:1px solid #e5e6eb;border-radius:5px;overflow:hidden}")
A(".fb{padding:4px 11px;font-size:12px;color:#4e5969;background:#fff;border:none;cursor:pointer;white-space:nowrap;transition:all .12s}")
A(".fb:hover{background:#f7f8fa}.fb.act{background:#e6f4ff;color:#1a6fe8;font-weight:500}")
A(".ml{margin-left:auto;display:flex;gap:8px}")
A(".btn{height:30px;padding:0 12px;border-radius:5px;font-size:13px;cursor:pointer;display:inline-flex;align-items:center;gap:5px;border:none;white-space:nowrap;transition:all .15s}")
A(".bp{background:#1a6fe8;color:#fff}.bp:hover{background:#1562d0}")
A(".bd{background:#fff;color:#4e5969;border:1px solid #e5e6eb}.bd:hover{border-color:#1a6fe8;color:#1a6fe8}")
A(".stats{padding:7px 16px;font-size:12px;color:#86909c;background:#fff;border-bottom:1px solid #f2f4f7;flex-shrink:0}")
A(".ca{flex:1;overflow:auto;padding:14px;display:flex;gap:14px;align-items:flex-start}")
A(".tw{flex:1;background:#fff;border-radius:6px;border:1px solid #e5e6eb;overflow:hidden;min-width:0}")
A("table{width:100%;border-collapse:collapse}")
A("thead th{padding:9px 12px;text-align:left;font-size:13px;color:#86909c;font-weight:500;background:#f7f8fa;border-bottom:1px solid #e5e6eb;white-space:nowrap}")
A("tbody tr.dr{border-bottom:1px solid #f2f4f7;cursor:pointer;transition:background .12s}")
A("tbody tr.dr:hover{background:#f7f9ff}tbody tr.dr.sel{background:#e6f4ff}")
A("tbody tr.er{border-bottom:1px solid #e5e6eb;background:#fafbfc}")
A("td{padding:9px 12px;font-size:13px;color:#1d2129;vertical-align:middle}")
A(".tag{display:inline-flex;align-items:center;padding:2px 7px;border-radius:3px;font-size:12px;font-weight:500;white-space:nowrap}")
A(".t-blue{background:#e8f3ff;color:#1a6fe8}.t-green{background:#e8ffea;color:#00b42a}")
A(".t-gray{background:#f2f3f5;color:#86909c}.t-orange{background:#fff7e8;color:#ff7d00}")
A(".al{color:#1a6fe8;cursor:pointer;font-size:12px;background:none;border:none;padding:0;margin-right:6px}.al:hover{text-decoration:underline}")
A(".dl{color:#f53f3f;cursor:pointer;font-size:12px;background:none;border:none;padding:0}.dl:hover{text-decoration:underline}")
A(".obj-name{color:#1a6fe8;font-weight:500}")
# Expand row
A(".exp-inner{padding:12px 16px 14px 44px;background:#fafbfc}")
A(".exp-title{font-size:12px;font-weight:600;color:#4e5969;margin-bottom:8px}")
A(".ft{width:100%;border-collapse:collapse;font-size:12px;background:#fff;border-radius:5px;overflow:hidden;border:1px solid #e5e6eb}")
A(".ft th{padding:6px 10px;background:#f2f4f7;color:#86909c;font-weight:500;border-bottom:1px solid #e5e6eb;text-align:left}")
A(".ft td{padding:6px 10px;border-bottom:1px solid #f2f4f7;color:#1d2129}")
A(".ft tr:last-child td{border-bottom:none}")
A(".exp-footer{margin-top:10px;display:flex;gap:8px}")
# Detail panel
A(".pn{width:360px;background:#fff;border-left:1px solid #e5e6eb;display:flex;flex-direction:column;flex-shrink:0;transform:translateX(100%);transition:transform .25s ease}")
A(".pn.open{transform:translateX(0)}")
A(".ph{padding:12px 14px;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;justify-content:space-between;flex-shrink:0}")
A(".pt{font-size:15px;font-weight:600;color:#1d2129}")
A(".xb{width:24px;height:24px;border:none;background:none;cursor:pointer;color:#86909c;display:flex;align-items:center;justify-content:center;border-radius:4px}")
A(".xb:hover{background:#f2f4f7;color:#1d2129}")
A(".tabs{display:flex;border-bottom:1px solid #e5e6eb;flex-shrink:0;padding:0 14px}")
A(".tab{padding:9px 12px;font-size:13px;color:#86909c;cursor:pointer;border-bottom:2px solid transparent;margin-bottom:-1px;white-space:nowrap;transition:all .15s}")
A(".tab:hover{color:#1d2129}.tab.act{color:#1a6fe8;border-bottom-color:#1a6fe8;font-weight:500}")
A(".pb{flex:1;overflow-y:auto;padding:14px}")
A(".tp{display:none}.tp.act{display:block}")
A(".fr{margin-bottom:12px}")
A(".fl{font-size:12px;color:#86909c;margin-bottom:4px;display:block}")
A(".fv{font-size:13px;color:#1d2129;padding:6px 8px;background:#f7f8fa;border-radius:4px;border:1px solid #e5e6eb;display:block;width:100%;min-height:32px}")
A(".fv.ta{min-height:60px;resize:vertical;font-family:inherit}")
A(".fsel{width:100%;height:32px;border:1px solid #e5e6eb;border-radius:4px;padding:0 8px;font-size:13px;outline:none;color:#1d2129;background:#fff}")
A(".fsel:focus{border-color:#1a6fe8}")
A(".pft{width:100%;border-collapse:collapse;font-size:12px}")
A(".pft th{padding:6px 8px;background:#f7f8fa;color:#86909c;font-weight:500;border:1px solid #e5e6eb;text-align:left}")
A(".pft td{padding:6px 8px;border:1px solid #e5e6eb;color:#1d2129;vertical-align:top}")
A(".sec-t{font-size:13px;font-weight:600;color:#1d2129;margin-bottom:8px;padding-bottom:6px;border-bottom:1px solid #f2f4f7}")
A(".op-item{padding:8px 10px;border:1px solid #e5e6eb;border-radius:5px;margin-bottom:8px;cursor:pointer;transition:background .12s}")
A(".op-item:hover{background:#e6f4ff;border-color:#1a6fe8}")
A(".op-item-name{color:#1a6fe8;font-weight:500;font-size:13px}")
# Modal
A(".ov{position:fixed;inset:0;background:rgba(0,0,0,.42);z-index:200;display:none;align-items:center;justify-content:center}")
A(".ov.op{display:flex}")
A(".md{background:#fff;border-radius:8px;width:480px;max-width:95vw;box-shadow:0 8px 32px rgba(0,0,0,.16);display:flex;flex-direction:column;max-height:90vh}")
A(".mh{padding:14px 18px;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;justify-content:space-between;flex-shrink:0}")
A(".mt{font-size:15px;font-weight:600;color:#1d2129}")
A(".mb{padding:18px;overflow-y:auto;flex:1}")
A(".mf{padding:12px 18px;border-top:1px solid #e5e6eb;display:flex;justify-content:flex-end;gap:8px;flex-shrink:0}")
A(".fg2{margin-bottom:14px}")
A(".fg2 label{display:block;font-size:13px;color:#4e5969;margin-bottom:5px;font-weight:500}")
A(".fi{width:100%;height:32px;border:1px solid #e5e6eb;border-radius:4px;padding:0 8px;font-size:13px;outline:none;color:#1d2129;transition:border-color .15s}")
A(".fi:focus{border-color:#1a6fe8;box-shadow:0 0 0 2px rgba(26,111,232,.1)}.fi.err{border-color:#f53f3f}")
A(".fs{width:100%;height:32px;border:1px solid #e5e6eb;border-radius:4px;padding:0 8px;font-size:13px;outline:none;color:#1d2129;background:#fff;transition:border-color .15s}")
A(".fs:focus{border-color:#1a6fe8}.fs.err{border-color:#f53f3f}")
A(".fta{width:100%;height:64px;border:1px solid #e5e6eb;border-radius:4px;padding:6px 8px;font-size:13px;outline:none;color:#1d2129;resize:none;font-family:inherit;transition:border-color .15s}")
A(".fta:focus{border-color:#1a6fe8}")
A(".em{font-size:12px;color:#f53f3f;margin-top:3px;display:none}.em.show{display:block}")
A("::-webkit-scrollbar{width:4px;height:4px}::-webkit-scrollbar-thumb{background:#d4d7de;border-radius:2px}")
A("</style></head><body>")

# ── TOPBAR ────────────────────────────────────────────────────────────────────
A('<div class="topbar">')
A('<span class="logo"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#1a6fe8" stroke-width="1.5" style="vertical-align:-2px;margin-right:4px"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>Nexus Workbench</span>')
A('<div class="sep"></div>')
A('<nav class="bc"><span>\u9879\u76ee\u8bbe\u8ba1</span><i>\u203a</i><span>\u7535\u5546\u5e73\u53f0\u91cd\u6784\u9879\u76ee</span><i>\u203a</i><span class="cur">\u6570\u636e\u5efa\u6a21</span></nav>')
A('<div class="tr-right">')
A('<button class="ib"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg></button>')
A('<div class="av">\u5f20</div>')
A('</div></div>')

# ── BODY ──────────────────────────────────────────────────────────────────────
A('<div class="body">')

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
A('<aside class="sb">')
A('<div class="sb-hd"><span class="sb-hd-t">\u6570\u636e\u5bf9\u8c61</span>')
A('<button class="sb-add" onclick="openModal()" title="\u65b0\u5efa"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg></button>')
A('</div>')
A('<div class="sb-tree">')

# SVG icon paths
SYS   = 'M2 3h20v14H2z M8 21h8 M12 17v4'
DEV   = 'M5 2h14a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2z M12 18h.01'
TOPIC = 'M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z'
SIG   = 'M22 12h-4l-3 9L9 3l-3 9H2'
FOLD  = 'M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z'

def icon(d, w=14):
    parts = d.split(' M')
    paths = ''.join(f'<path d="M{p}"/>' if i > 0 else f'<path d="{p}"/>' for i, p in enumerate(parts))
    return f'<svg class="ni" width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">{paths}</svg>'

def tree_row(label, ico, cid=None, expanded=False, active=False, indent=0):
    ac = ' act' if active else ''
    op = ' op' if expanded else ''
    pad = f'padding-left:{10+indent*14}px' if indent else ''
    style = f' style="{pad}"' if pad else ''
    if cid:
        arr_cls = f'arr{op}'
        A(f'<div class="tr{ac}"{style} onclick="tog(\'{cid}\',this)">')
        A(f'<svg class="{arr_cls}" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18l6-6-6-6"/></svg>')
        A(f'{icon(ico)}{label}</div>')
        A(f'<div class="ch{op}" id="{cid}">')
    else:
        A(f'<div class="tr{ac}"{style}>')
        A(f'<svg class="arr hid" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18l6-6-6-6"/></svg>')
        A(f'{icon(ico)}{label}</div>')

# 系统 (expanded)
tree_row('\u7cfb\u7edf', SYS, 'g-sys', True)
# 电商平台系统 (active, expanded)
tree_row('\u7535\u5546\u5e73\u53f0\u7cfb\u7edf', SYS, 'g-ecom', True, True, 0)
# 设备 (collapsed)
tree_row('\u8bbe\u5907', DEV, 'g-dev', False, False, 0)
tree_row('\u7528\u6237\u7ec8\u7aef', DEV, indent=1)
tree_row('\u670d\u52a1\u5668\u96c6\u7fa4', DEV, indent=1)
A('</div>')  # close g-dev
# 主题 (expanded)
tree_row('\u4e3b\u9898', TOPIC, 'g-topic', True, False, 0)
tree_row('\u7528\u6237\u4e3b\u9898', TOPIC, active=True, indent=1)
tree_row('\u8ba2\u5355\u4e3b\u9898', TOPIC, indent=1)
tree_row('\u5546\u54c1\u4e3b\u9898', TOPIC, indent=1)
tree_row('\u652f\u4ed8\u4e3b\u9898', TOPIC, indent=1)
A('</div>')  # close g-topic
A('</div>')  # close g-ecom
A('</div>')  # close g-sys

# 数据域 (collapsed)
tree_row('\u6570\u636e\u57df', FOLD, 'g-domain', False)
tree_row('\u7528\u6237\u57df', FOLD, indent=0)
tree_row('\u4ea4\u6613\u57df', FOLD, indent=0)
A('</div>')  # close g-domain

A('</div>')  # sb-tree
A('<div class="sb-ft"><button class="btn-nt" onclick="openModal()"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>\u65b0\u5efa</button></div>')
A('</aside>')

# ── MAIN ──────────────────────────────────────────────────────────────────────
A('<div class="main">')
A('<div class="toolbar">')
A('<div class="si"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#86909c" stroke-width="1.5"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>')
A('<input id="si" placeholder="\u641c\u7d22\u6570\u636e\u5bf9\u8c61..." oninput="filt()"></div>')
A('<div class="fg">')
A('<button class="fb act" onclick="setF(\'\',this)">\u5168\u90e8</button>')
A('<button class="fb" onclick="setF(\'\u7cfb\u7edf\',this)">\u7cfb\u7edf</button>')
A('<button class="fb" onclick="setF(\'\u8bbe\u5907\',this)">\u8bbe\u5907</button>')
A('<button class="fb" onclick="setF(\'\u4e3b\u9898\',this)">\u4e3b\u9898</button>')
A('<button class="fb" onclick="setF(\'\u4fe1\u53f7\',this)">\u4fe1\u53f7</button>')
A('</div>')
A('<div class="ml">')
A('<button class="btn bp" onclick="openModal()"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>\u65b0\u5efa\u6570\u636e\u5bf9\u8c61</button>')
A('<button class="btn bd"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>\u5bfc\u5165XML</button>')
A('<button class="btn bd"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>\u5bfc\u51faXML</button>')
A('</div></div>')
A('<div class="stats">\u5171 24 \u4e2a\u6570\u636e\u5bf9\u8c61 &middot; 8 \u4e2a\u4e3b\u9898 &middot; 16 \u4e2a\u4fe1\u53f7</div>')
A('<div class="ca"><div class="tw">')
A('<table><thead><tr>')
A('<th style="width:170px">\u6570\u636e\u5bf9\u8c61\u540d\u79f0</th>')
A('<th style="width:70px">\u7c7b\u578b</th>')
A('<th style="width:80px">\u6570\u636e\u7c7b\u578b</th>')
A('<th style="width:60px">\u5b57\u6bb5\u6570</th>')
A('<th>\u5173\u8054\u64cd\u4f5c</th>')
A('<th style="width:95px">\u66f4\u65b0\u65f6\u95f4</th>')
A('<th style="width:110px">\u64cd\u4f5c</th>')
A('</tr></thead><tbody id="tb"></tbody></table>')
A('</div>')

# ── RIGHT DETAIL PANEL ────────────────────────────────────────────────────────
A('<div class="pn" id="pn">')
A('<div class="ph"><span class="pt" id="pn-title"></span>')
A('<button class="xb" onclick="closePanel()"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg></button>')
A('</div>')
A('<div class="tabs">')
A('<div class="tab act" onclick="switchTab(0,this)">\u57fa\u672c\u4fe1\u606f</div>')
A('<div class="tab" onclick="switchTab(1,this)">\u5b57\u6bb5\u5b9a\u4e49</div>')
A('<div class="tab" onclick="switchTab(2,this)">\u5173\u8054\u64cd\u4f5c</div>')
A('</div>')
A('<div class="pb">')
# Tab 0: 基本信息
A('<div class="tp act" id="tp0">')
A('<div class="fr"><span class="fl">\u5bf9\u8c61\u540d\u79f0</span><span class="fv" id="d-name"></span></div>')
A('<div class="fr"><span class="fl">\u82f1\u6587\u540d</span><span class="fv" id="d-en"></span></div>')
A('<div class="fr"><span class="fl">\u7c7b\u578b</span><span id="d-type-tag"></span></div>')
A('<div class="fr"><span class="fl">\u6240\u5c5e\u4e3b\u9898/\u7cfb\u7edf</span><span class="fv" id="d-parent"></span></div>')
A('<div class="fr"><span class="fl">\u63cf\u8ff0</span><span class="fv ta" id="d-desc"></span></div>')
A('</div>')
# Tab 1: 字段定义
A('<div class="tp" id="tp1">')
A('<div class="sec-t">\u5b57\u6bb5\u5217\u8868</div>')
A('<table class="pft"><thead><tr><th>\u5b57\u6bb5\u540d</th><th>\u82f1\u6587\u540d</th><th>\u6570\u636e\u7c7b\u578b</th><th>\u957f\u5ea6</th><th>\u5fc5\u586b</th><th>\u9ed8\u8ba4\u503c</th><th>\u63cf\u8ff0</th></tr></thead>')
A('<tbody id="d-fields"></tbody></table>')
A('<div style="margin-top:10px"><button class="btn bd" style="height:28px;font-size:12px"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>\u6dfb\u52a0\u5b57\u6bb5</button></div>')
A('</div>')
# Tab 2: 关联操作
A('<div class="tp" id="tp2">')
A('<div class="sec-t">\u5173\u8054\u64cd\u4f5c\u5217\u8868</div>')
A('<div id="d-ops"></div>')
A('</div>')
A('</div></div>')  # pb, pn

A('</div></div>')  # ca, main
A('</div>')  # body

# ── MODAL: 新建数据对象 ────────────────────────────────────────────────────────
A('<div class="ov" id="ov" onclick="bgClose(event)">')
A('<div class="md">')
A('<div class="mh"><span class="mt">\u65b0\u5efa\u6570\u636e\u5bf9\u8c61</span>')
A('<button class="xb" onclick="closeModal()"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg></button>')
A('</div>')
A('<div class="mb">')
A('<div class="fg2"><label>\u5bf9\u8c61\u540d\u79f0 <span style="color:#f53f3f">*</span></label>')
A('<input class="fi" id="m-name" placeholder="\u8bf7\u8f93\u5165\u5bf9\u8c61\u540d\u79f0\uff0c\u5982 UserInfo">')
A('<div class="em" id="m-name-err">\u5bf9\u8c61\u540d\u79f0\u4e0d\u80fd\u4e3a\u7a7a</div></div>')
A('<div class="fg2"><label>\u82f1\u6587\u540d</label>')
A('<input class="fi" id="m-en" placeholder="\u8bf7\u8f93\u5165\u82f1\u6587\u540d\u79f0\uff0c\u5982 UserInfo"></div>')
A('<div class="fg2"><label>\u7c7b\u578b <span style="color:#f53f3f">*</span></label>')
A('<select class="fs" id="m-type">')
A('<option value="\u4e3b\u9898">\u4e3b\u9898</option>')
A('<option value="\u4fe1\u53f7">\u4fe1\u53f7</option>')
A('<option value="\u8bbe\u5907">\u8bbe\u5907</option>')
A('<option value="\u7cfb\u7edf">\u7cfb\u7edf</option>')
A('</select></div>')
A('<div class="fg2"><label>\u6240\u5c5e</label>')
A('<select class="fs" id="m-parent">')
A('<option value="">\u8bf7\u9009\u62e9\u6240\u5c5e\u4e3b\u9898/\u7cfb\u7edf</option>')
A('<option>\u7528\u6237\u4e3b\u9898</option>')
A('<option>\u8ba2\u5355\u4e3b\u9898</option>')
A('<option>\u5546\u54c1\u4e3b\u9898</option>')
A('<option>\u652f\u4ed8\u4e3b\u9898</option>')
A('<option>\u7535\u5546\u5e73\u53f0\u7cfb\u7edf</option>')
A('</select></div>')
A('<div class="fg2"><label>\u63cf\u8ff0</label>')
A('<textarea class="fta" id="m-desc" placeholder="\u8bf7\u8f93\u5165\u63cf\u8ff0\uff08\u9009\u586b\uff09"></textarea></div>')
A('</div>')
A('<div class="mf">')
A('<button class="btn bd" onclick="closeModal()">\u53d6\u6d88</button>')
A('<button class="btn bp" onclick="saveModal()">\u786e\u5b9a</button>')
A('</div></div></div>')

# ── JAVASCRIPT ────────────────────────────────────────────────────────────────
A('<script>')
A(r"""
const DATA = [
  {id:1, name:'UserInfo', en:'UserInfo', cat:'\u4e3b\u9898', dtype:'\u590d\u5408\u7c7b\u578b', fields:8,
   ops:['getUserInfo','updateUserProfile'], time:'2026-05-18', parent:'\u7528\u6237\u4e3b\u9898',
   desc:'\u7528\u6237\u57fa\u672c\u4fe1\u606f\u5bf9\u8c61\uff0c\u5305\u542b\u7528\u6237ID\u3001\u59d3\u540d\u3001\u8054\u7cfb\u65b9\u5f0f\u7b49\u57fa\u7840\u5c5e\u6027\u3002',
   fieldList:[
     {n:'userId',en:'userId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u7528\u6237\u552f\u4e00\u6807\u8bc6'},
     {n:'userName',en:'userName',t:'String',len:'64',r:'\u662f',def:'-',d:'\u7528\u6237\u540d\u79f0'},
     {n:'email',en:'email',t:'String',len:'128',r:'\u5426',def:'-',d:'\u90ae\u7b71\u5730\u5740'},
     {n:'phone',en:'phone',t:'String',len:'20',r:'\u5426',def:'-',d:'\u624b\u673a\u53f7\u7801'},
     {n:'avatar',en:'avatar',t:'String',len:'256',r:'\u5426',def:'-',d:'\u5934\u50cf\u56fe\u7247URL'},
     {n:'status',en:'status',t:'Integer',len:'4',r:'\u662f',def:'1',d:'\u72b6\u6001: 1\u6b63\u5e38 0\u7981\u7528'},
     {n:'createTime',en:'createTime',t:'DateTime',len:'-',r:'\u662f',def:'-',d:'\u521b\u5efa\u65f6\u95f4'},
     {n:'updateTime',en:'updateTime',t:'DateTime',len:'-',r:'\u5426',def:'-',d:'\u6700\u540e\u66f4\u65b0\u65f6\u95f4'}
   ]},
  {id:2, name:'LoginReq', en:'LoginReq', cat:'\u4e3b\u9898', dtype:'\u590d\u5408\u7c7b\u578b', fields:3,
   ops:['loginUser'], time:'2026-05-18', parent:'\u7528\u6237\u4e3b\u9898',
   desc:'\u7528\u6237\u767b\u5f55\u8bf7\u6c42\u5bf9\u8c61\uff0c\u5305\u542b\u767b\u5f55\u6240\u9700\u7684\u51ed\u8bc1\u4fe1\u606f\u3002',
   fieldList:[
     {n:'username',en:'username',t:'String',len:'64',r:'\u662f',def:'-',d:'\u7528\u6237\u540d\u6216\u624b\u673a\u53f7'},
     {n:'password',en:'password',t:'String',len:'128',r:'\u662f',def:'-',d:'\u52a0\u5bc6\u5bc6\u7801'},
     {n:'captcha',en:'captcha',t:'String',len:'8',r:'\u5426',def:'-',d:'\u56fe\u5f62\u9a8c\u8bc1\u7801'}
   ]},
  {id:3, name:'LoginResp', en:'LoginResp', cat:'\u4e3b\u9898', dtype:'\u590d\u5408\u7c7b\u578b', fields:5,
   ops:['loginUser'], time:'2026-05-17', parent:'\u7528\u6237\u4e3b\u9898',
   desc:'\u7528\u6237\u767b\u5f55\u54cd\u5e94\u5bf9\u8c61\uff0c\u5305\u542b\u4ee4\u724c\u3001\u7528\u6237\u4fe1\u606f\u7b49\u3002',
   fieldList:[
     {n:'token',en:'token',t:'String',len:'256',r:'\u662f',def:'-',d:'JWT\u8bbf\u95ee\u4ee4\u724c'},
     {n:'userId',en:'userId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u7528\u6237ID'},
     {n:'userName',en:'userName',t:'String',len:'64',r:'\u662f',def:'-',d:'\u7528\u6237\u540d\u79f0'},
     {n:'expireAt',en:'expireAt',t:'Long',len:'-',r:'\u662f',def:'-',d:'\u4ee4\u724c\u8fc7\u671f\u65f6\u95f4\u6233'},
     {n:'refreshToken',en:'refreshToken',t:'String',len:'256',r:'\u5426',def:'-',d:'\u5237\u65b0\u4ee4\u724c'}
   ]},
  {id:4, name:'OrderDetail', en:'OrderDetail', cat:'\u4e3b\u9898', dtype:'\u590d\u5408\u7c7b\u578b', fields:12,
   ops:['getOrderDetail'], time:'2026-05-17', parent:'\u8ba2\u5355\u4e3b\u9898',
   desc:'\u8ba2\u5355\u8be6\u60c5\u5bf9\u8c61\uff0c\u5305\u542b\u8ba2\u5355\u5168\u91cf\u4fe1\u606f\u3002',
   fieldList:[
     {n:'orderId',en:'orderId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u8ba2\u5355\u552f\u4e00\u6807\u8bc6'},
     {n:'userId',en:'userId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u4e0b\u5355\u7528\u6237ID'},
     {n:'totalAmount',en:'totalAmount',t:'Decimal',len:'12,2',r:'\u662f',def:'-',d:'\u8ba2\u5355\u603b\u91d1\u989d'},
     {n:'status',en:'status',t:'Integer',len:'4',r:'\u662f',def:'-',d:'\u8ba2\u5355\u72b6\u6001'},
     {n:'items',en:'items',t:'List',len:'-',r:'\u662f',def:'-',d:'\u5546\u54c1\u5217\u8868'}
   ]},
  {id:5, name:'CreateOrderReq', en:'CreateOrderReq', cat:'\u4e3b\u9898', dtype:'\u590d\u5408\u7c7b\u578b', fields:6,
   ops:['createOrder'], time:'2026-05-16', parent:'\u8ba2\u5355\u4e3b\u9898',
   desc:'\u521b\u5efa\u8ba2\u5355\u8bf7\u6c42\u5bf9\u8c61\u3002',
   fieldList:[
     {n:'userId',en:'userId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u7528\u6237ID'},
     {n:'items',en:'items',t:'List',len:'-',r:'\u662f',def:'-',d:'\u5546\u54c1\u5217\u8868'},
     {n:'addressId',en:'addressId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u6536\u8d27\u5730\u5740ID'},
     {n:'couponId',en:'couponId',t:'String',len:'32',r:'\u5426',def:'-',d:'\u4f18\u60e0\u5238ID'},
     {n:'remark',en:'remark',t:'String',len:'256',r:'\u5426',def:'-',d:'\u5907\u6ce8'},
     {n:'payType',en:'payType',t:'Integer',len:'4',r:'\u662f',def:'-',d:'\u652f\u4ed8\u65b9\u5f0f'}
   ]},
  {id:6, name:'userId', en:'userId', cat:'\u4fe1\u53f7', dtype:'\u5b57\u7b26\u578b', fields:null,
   ops:['getUserInfo'], time:'2026-05-15', parent:'\u7528\u6237\u4e3b\u9898',
   desc:'\u7528\u6237\u552f\u4e00\u6807\u8bc6\u7b26\uff0c\u5168\u5c40\u552f\u4e00\u3002',
   fieldList:[]},
  {id:7, name:'PaymentReq', en:'PaymentReq', cat:'\u4e3b\u9898', dtype:'\u590d\u5408\u7c7b\u578b', fields:7,
   ops:['processPayment'], time:'2026-05-14', parent:'\u652f\u4ed8\u4e3b\u9898',
   desc:'\u652f\u4ed8\u8bf7\u6c42\u5bf9\u8c61\uff0c\u5305\u542b\u652f\u4ed8\u6240\u9700\u7684\u5168\u90e8\u4fe1\u606f\u3002',
   fieldList:[
     {n:'orderId',en:'orderId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u8ba2\u5355ID'},
     {n:'amount',en:'amount',t:'Decimal',len:'12,2',r:'\u662f',def:'-',d:'\u652f\u4ed8\u91d1\u989d'},
     {n:'payType',en:'payType',t:'Integer',len:'4',r:'\u662f',def:'-',d:'\u652f\u4ed8\u65b9\u5f0f'},
     {n:'userId',en:'userId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u7528\u6237ID'},
     {n:'callbackUrl',en:'callbackUrl',t:'String',len:'256',r:'\u5426',def:'-',d:'\u56de\u8c03\u5730\u5740'},
     {n:'extra',en:'extra',t:'String',len:'512',r:'\u5426',def:'-',d:'\u9644\u52a0\u4fe1\u606f'},
     {n:'timestamp',en:'timestamp',t:'Long',len:'-',r:'\u662f',def:'-',d:'\u8bf7\u6c42\u65f6\u95f4\u6233'}
   ]},
  {id:8, name:'OrderEvent', en:'OrderEvent', cat:'\u4e3b\u9898', dtype:'\u590d\u5408\u7c7b\u578b', fields:4,
   ops:['publishOrderEvent'], time:'2026-05-13', parent:'\u8ba2\u5355\u4e3b\u9898',
   desc:'\u8ba2\u5355\u4e8b\u4ef6\u5bf9\u8c61\uff0c\u7528\u4e8e\u4e8b\u4ef6\u9a71\u52a8\u67b6\u6784\u4e2d\u7684\u8ba2\u5355\u72b6\u6001\u53d8\u66f4\u901a\u77e5\u3002',
   fieldList:[
     {n:'eventType',en:'eventType',t:'String',len:'32',r:'\u662f',def:'-',d:'\u4e8b\u4ef6\u7c7b\u578b'},
     {n:'orderId',en:'orderId',t:'String',len:'32',r:'\u662f',def:'-',d:'\u8ba2\u5355ID'},
     {n:'payload',en:'payload',t:'Object',len:'-',r:'\u662f',def:'-',d:'\u4e8b\u4ef6\u8f7d\u8377'},
     {n:'timestamp',en:'timestamp',t:'Long',len:'-',r:'\u662f',def:'-',d:'\u4e8b\u4ef6\u65f6\u95f4\u6233'}
   ]}
];

let curFilter = '', curSel = null, expandedId = null;

function catTag(c) {
  const m = {'\u4e3b\u9898':'t-blue','\u4fe1\u53f7':'t-orange','\u8bbe\u5907':'t-green','\u7cfb\u7edf':'t-gray'};
  return `<span class="tag ${m[c]||'t-gray'}">${c}</span>`;
}
function dtTag(d) {
  return `<span class="tag t-gray">${d}</span>`;
}

function buildExpandRow(d) {
  const fStr = d.fieldList.length
    ? d.fieldList.map(f=>`<tr><td>${f.n}</td><td>${f.t}</td><td>${f.len}</td><td>${f.r}</td><td>${f.d}</td></tr>`).join('')
    : `<tr><td colspan="5" style="text-align:center;color:#86909c;padding:12px">\u6682\u65e0\u5b57\u6bb5</td></tr>`;
  return `<tr class="er" id="exp-${d.id}"><td colspan="7"><div class="exp-inner">
    <div class="exp-title">\u5b57\u6bb5\u5217\u8868</div>
    <table class="ft"><thead><tr><th>\u5b57\u6bb5\u540d</th><th>\u6570\u636e\u7c7b\u578b</th><th>\u957f\u5ea6</th><th>\u5fc5\u586b</th><th>\u63cf\u8ff0</th></tr></thead>
    <tbody>${fStr}</tbody></table>
    <div class="exp-footer">
      <button class="btn bd" style="height:26px;font-size:12px" onclick="event.stopPropagation()"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>\u6dfb\u52a0\u5b57\u6bb5</button>
    </div>
  </div></td></tr>`;
}

function render(list) {
  const tb = document.getElementById('tb');
  tb.innerHTML = '';
  list.forEach(d => {
    const fStr = d.fields != null ? d.fields + '\u5b57\u6bb5' : '-';
    const opsHtml = d.ops.map(o=>`<span style="font-size:11px;color:#4e5969;background:#f2f4f7;border-radius:3px;padding:2px 6px;margin-right:4px">${o}</span>`).join('');
    const isSel = curSel && curSel.id === d.id;
    const isExp = expandedId === d.id;
    const tr = document.createElement('tr');
    tr.className = 'dr' + (isSel ? ' sel' : '');
    tr.id = 'row-' + d.id;
    tr.innerHTML = `<td><span class="obj-name">${d.name}</span></td><td>${catTag(d.cat)}</td><td>${dtTag(d.dtype)}</td><td style="color:#86909c">${fStr}</td><td>${opsHtml}</td><td style="color:#86909c;font-size:12px">${d.time}</td><td><button class="al" onclick="event.stopPropagation();viewDetail(${d.id})">\u67e5\u770b</button><button class="al" onclick="event.stopPropagation();alert('\u7f16\u8f91: '+DATA.find(x=>x.id===${d.id}).name)">\u7f16\u8f91</button><button class="dl" onclick="event.stopPropagation();delRow(${d.id})">\u5220\u9664</button></td>`;
    tr.onclick = () => toggleExpand(d);
    tb.appendChild(tr);
    if (isExp) {
      tb.insertAdjacentHTML('beforeend', buildExpandRow(d));
    }
  });
}

function filt() {
  const q = document.getElementById('si').value.toLowerCase();
  const list = DATA.filter(d => {
    const mq = !q || d.name.toLowerCase().includes(q) || d.en.toLowerCase().includes(q);
    const mf = !curFilter || d.cat === curFilter;
    return mq && mf;
  });
  render(list);
}

function setF(f, btn) {
  curFilter = f;
  document.querySelectorAll('.fb').forEach(b => b.classList.remove('act'));
  btn.classList.add('act');
  filt();
}

function toggleExpand(d) {
  if (expandedId === d.id) {
    expandedId = null;
  } else {
    expandedId = d.id;
    viewDetail(d.id);
  }
  filt();
}

function viewDetail(id) {
  const d = DATA.find(x => x.id === id);
  if (!d) return;
  curSel = d;
  document.getElementById('pn').classList.add('open');
  document.getElementById('pn-title').textContent = d.name;
  document.getElementById('d-name').textContent = d.name;
  document.getElementById('d-en').textContent = d.en;
  document.getElementById('d-type-tag').innerHTML = catTag(d.cat);
  document.getElementById('d-parent').textContent = d.parent || '-';
  document.getElementById('d-desc').textContent = d.desc;
  // fields tab
  const fb = document.getElementById('d-fields');
  fb.innerHTML = d.fieldList.length
    ? d.fieldList.map(f=>`<tr><td>${f.n}</td><td>${f.en}</td><td>${f.t}</td><td>${f.len}</td><td>${f.r}</td><td>${f.def}</td><td>${f.d}</td></tr>`).join('')
    : `<tr><td colspan="7" style="text-align:center;color:#86909c;padding:14px">\u6682\u65e0\u5b57\u6bb5</td></tr>`;
  // ops tab
  const ops = document.getElementById('d-ops');
  ops.innerHTML = d.ops.length
    ? d.ops.map(o=>`<div class="op-item"><div class="op-item-name">${o}</div><div class="op-item-desc">\u5173\u8054\u64cd\u4f5c</div></div>`).join('')
    : '<div style="color:#86909c;font-size:13px;padding:12px 0">\u6682\u65e0\u5173\u8054\u64cd\u4f5c</div>';
  switchTab(0, document.querySelector('.tab'));
  filt();
}

function closePanel() {
  curSel = null;
  document.getElementById('pn').classList.remove('open');
  filt();
}

function switchTab(i, el) {
  document.querySelectorAll('.tab').forEach((t,j) => t.classList.toggle('act', j===i));
  document.querySelectorAll('.tp').forEach((t,j) => t.classList.toggle('act', j===i));
}

function tog(id, el) {
  const ch = document.getElementById(id);
  if (!ch) return;
  ch.classList.toggle('op');
  el.querySelector('.arr').classList.toggle('op');
}

function openModal() {
  ['m-name','m-en','m-desc'].forEach(id => document.getElementById(id).value = '');
  document.getElementById('m-type').value = '\u4e3b\u9898';
  document.getElementById('m-parent').value = '';
  document.getElementById('m-name').classList.remove('err');
  document.getElementById('m-name-err').classList.remove('show');
  document.getElementById('ov').classList.add('op');
  setTimeout(() => document.getElementById('m-name').focus(), 80);
}

function closeModal() {
  document.getElementById('ov').classList.remove('op');
}

function bgClose(e) {
  if (e.target === document.getElementById('ov')) closeModal();
}

function saveModal() {
  const n = document.getElementById('m-name').value.trim();
  if (!n) {
    document.getElementById('m-name').classList.add('err');
    document.getElementById('m-name-err').classList.add('show');
    return;
  }
  document.getElementById('m-name').classList.remove('err');
  document.getElementById('m-name-err').classList.remove('show');
  const en = document.getElementById('m-en').value.trim() || n;
  const t = document.getElementById('m-type').value;
  const parent = document.getElementById('m-parent').value;
  const desc = document.getElementById('m-desc').value.trim();
  DATA.push({
    id: Date.now(), name: n, en: en, cat: t,
    dtype: t==='\u4fe1\u53f7' ? '\u5b57\u7b26\u578b' : '\u590d\u5408\u7c7b\u578b',
    fields: t==='\u4fe1\u53f7' ? null : 0,
    ops: [], time: new Date().toISOString().slice(0,10),
    parent: parent || '-', desc: desc || '-', fieldList: []
  });
  closeModal();
  filt();
}

function delRow(id) {
  const d = DATA.find(x => x.id === id);
  if (!d) return;
  if (confirm('\u786e\u8ba4\u5220\u9664\u5bf9\u8c61 "' + d.name + '"\uff1f\u6b64\u64cd\u4f5c\u4e0d\u53ef\u64a4\u9500\u3002')) {
    DATA.splice(DATA.indexOf(d), 1);
    if (curSel && curSel.id === id) closePanel();
    if (expandedId === id) expandedId = null;
    filt();
  }
}

document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    if (document.getElementById('ov').classList.contains('op')) closeModal();
    else closePanel();
  }
});

filt();
""")
A('</script>')
A('</body></html>')

# ── WRITE FILE ────────────────────────────────────────────────────────────────
html = '\n'.join(L)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(html)
print('Written:', OUT)
