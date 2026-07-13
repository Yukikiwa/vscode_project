# Rebuild gen_all.py with major restructuring per user requirements
# 1. Project list: no snav, modal-like layout
# 2. Design space: unified tree (7 views), snav shows "电商平台" + "设计空间"
# 3. New trace view page
# 4. Warehouse pages: tree + canvas layout, snav has tabs
# 5. Left nav always visible, 公共仓库 links to data warehouse

import os

OUT = "D:/桌面/需求设计/原型输出"

COMMON_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:14px;color:#1d2129;background:#f0f1f3;display:flex;height:100vh;overflow:hidden}
a{text-decoration:none;color:inherit}
/* ── left sidebar (white icon+text) ── */
.lnav{width:180px;background:#fff;border-right:1px solid #e5e6eb;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto;z-index:20}
.lnav-logo{height:56px;display:flex;align-items:center;justify-content:center;border-bottom:1px solid #f0f0f0;flex-shrink:0}
.lnav-logo svg{width:28px;height:28px}
.lnav-section{padding:8px 0}
.lnav-item{display:flex;align-items:center;gap:10px;padding:0 16px;height:40px;font-size:14px;color:#4e5969;cursor:pointer;transition:all .15s;margin:0 12px;border-radius:6px}
.lnav-item:hover{background:#f5f5f5;color:#1d2129}
.lnav-item.active{background:#e6f4ff;color:#1677ff;font-weight:500}
.lnav-item svg{flex-shrink:0;opacity:.7}
.lnav-item.active svg{opacity:1}
.lnav-divider{height:1px;background:#f0f0f0;margin:8px 16px}
/* ── right content area ── */
.content-area{flex:1;display:flex;flex-direction:column;overflow:hidden;min-width:0}
/* ── top nav bar ── */
.snav{height:48px;background:#fff;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;padding:0 20px;gap:0;flex-shrink:0}
.snav-project{font-size:13px;font-weight:600;color:#1d2129;margin-right:24px;white-space:nowrap}
.snav-tab{padding:0 16px;height:48px;display:flex;align-items:center;font-size:13px;color:#4e5969;cursor:pointer;border-bottom:2px solid transparent;transition:all .15s;white-space:nowrap;gap:6px}
.snav-tab:hover{color:#1677ff}
.snav-tab.active{color:#1677ff;border-bottom-color:#1677ff;font-weight:500}
.snav-right{margin-left:auto;display:flex;align-items:center;gap:8px}
.snav-sep{color:#d9d9d9;margin:0 8px;font-size:13px}
/* ── main scroll area ── */
.main-scroll{flex:1;overflow-y:auto;padding:20px}
/* ── canvas ── */
.canvas-area{flex:1;overflow:hidden;position:relative;background:#f0f1f3}
/* ── toolbar ── */
.toolbar{display:flex;align-items:center;gap:8px;margin-bottom:16px;flex-wrap:wrap}
.search-wrap{position:relative}
.search-icon{position:absolute;left:8px;top:50%;transform:translateY(-50%);pointer-events:none}
.search-input{height:32px;border:1px solid #e5e6eb;border-radius:4px;padding:0 10px 0 28px;font-size:13px;outline:none;width:200px;background:#fff}
.search-input:focus{border-color:#1677ff}
.select{height:32px;border:1px solid #e5e6eb;border-radius:4px;padding:0 8px;font-size:13px;outline:none;background:#fff;cursor:pointer;color:#1d2129}
.btn{height:32px;padding:0 14px;border-radius:4px;font-size:13px;cursor:pointer;border:none;display:inline-flex;align-items:center;gap:6px;transition:all .15s;font-family:inherit}
.btn-primary{background:#1677ff;color:#fff}
.btn-primary:hover{background:#4096ff}
.btn-default{background:#fff;color:#4e5969;border:1px solid #e5e6eb}
.btn-default:hover{border-color:#1677ff;color:#1677ff}
.btn-sm{height:26px;padding:0 10px;font-size:12px}
.btn-link{background:none;border:none;color:#1677ff;cursor:pointer;font-size:13px;padding:0 4px;font-family:inherit}
.btn-link:hover{color:#4096ff}
.btn-icon{background:none;border:1px solid #e5e6eb;border-radius:4px;width:32px;height:32px;display:flex;align-items:center;justify-content:center;cursor:pointer;color:#4e5969}
.btn-icon:hover{border-color:#1677ff;color:#1677ff}
/* ── table ── */
.table-wrap{background:#fff;border-radius:6px;border:1px solid #f0f0f0;overflow:hidden}
.table{width:100%;border-collapse:collapse}
.table th{background:#fafafa;font-size:13px;font-weight:500;color:#4e5969;padding:0 16px;height:40px;text-align:left;border-bottom:1px solid #f0f0f0;white-space:nowrap}
.table td{padding:0 16px;height:46px;font-size:13px;color:#1d2129;border-bottom:1px solid #f0f0f0;vertical-align:middle}
.table tr:last-child td{border-bottom:none}
.table tbody tr:hover td{background:#fafafa}
.table tbody tr{cursor:pointer}
/* ── tags ── */
.tag{display:inline-flex;align-items:center;height:20px;padding:0 8px;border-radius:3px;font-size:11px;font-weight:500;white-space:nowrap}
.tag-blue{background:#e6f4ff;color:#1677ff}
.tag-green{background:#f6ffed;color:#52c41a}
.tag-orange{background:#fff7e6;color:#fa8c16}
.tag-red{background:#fff1f0;color:#ff4d4f}
.tag-purple{background:#f9f0ff;color:#722ed1}
.tag-gray{background:#f5f5f5;color:#8c8c8c}
.tag-cyan{background:#e6fffb;color:#13c2c2}
/* ── status dot ── */
.dot{width:6px;height:6px;border-radius:50%;display:inline-block;margin-right:5px}
.dot-green{background:#52c41a}.dot-blue{background:#1677ff}.dot-orange{background:#fa8c16}.dot-gray{background:#8c8c8c}
/* ── modal ── */
.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center;z-index:200}
.modal{background:#fff;border-radius:8px;box-shadow:0 8px 32px rgba(0,0,0,.15)}
.modal-header{padding:16px 24px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between}
.modal-title{font-size:16px;font-weight:600}
.modal-close{cursor:pointer;color:#8c8c8c;padding:4px;border-radius:4px;background:none;border:none;display:flex;align-items:center}
.modal-close:hover{background:#f5f5f5}
.modal-body{padding:24px}
.modal-footer{padding:12px 24px;border-top:1px solid #f0f0f0;display:flex;justify-content:flex-end;gap:8px}
/* ── form ── */
.form-row{display:flex;gap:16px;margin-bottom:16px}
.form-item{flex:1}
.form-label{font-size:13px;color:#4e5969;margin-bottom:6px}
.req{color:#ff4d4f;margin-left:2px}
.form-input{width:100%;height:32px;border:1px solid #e5e6eb;border-radius:4px;padding:0 10px;font-size:13px;outline:none;font-family:inherit}
.form-input:focus{border-color:#1677ff}
.form-textarea{width:100%;height:72px;border:1px solid #e5e6eb;border-radius:4px;padding:8px 10px;font-size:13px;outline:none;resize:none;font-family:inherit}
.form-textarea:focus{border-color:#1677ff}
.form-select{width:100%;height:32px;border:1px solid #e5e6eb;border-radius:4px;padding:0 8px;font-size:13px;outline:none;background:#fff;font-family:inherit}
/* ── right drawer ── */
.drawer{position:fixed;top:0;right:0;bottom:0;width:420px;background:#fff;box-shadow:-4px 0 20px rgba(0,0,0,.12);z-index:100;display:flex;flex-direction:column;transform:translateX(100%);transition:transform .25s ease}
.drawer.open{transform:translateX(0)}
.drawer-header{padding:16px 20px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between;flex-shrink:0}
.drawer-title{font-size:15px;font-weight:600}
.drawer-body{flex:1;overflow-y:auto}
.drawer-tabs{display:flex;border-bottom:1px solid #f0f0f0;padding:0 20px;flex-shrink:0}
.drawer-tab{padding:0 12px;height:40px;display:flex;align-items:center;font-size:13px;color:#4e5969;cursor:pointer;border-bottom:2px solid transparent;transition:all .15s;white-space:nowrap}
.drawer-tab:hover{color:#1677ff}
.drawer-tab.active{color:#1677ff;border-bottom-color:#1677ff;font-weight:500}
.drawer-section{padding:20px}
/* ── tree ── */
.tree-panel{width:240px;background:#fff;border-right:1px solid #f0f0f0;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto}
.tree-panel-header{padding:10px 12px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between}
.tree-panel-title{font-size:13px;font-weight:600}
.tree-node{display:flex;align-items:center;gap:6px;padding:0 12px;height:32px;font-size:13px;color:#4e5969;cursor:pointer;transition:all .15s;user-select:none}
.tree-node:hover{background:#f5f5f5}
.tree-node.active{background:#e6f4ff;color:#1677ff}
.tree-node.l1{padding-left:12px}
.tree-node.l2{padding-left:28px}
.tree-node.l3{padding-left:44px}
.tree-arrow{width:14px;height:14px;display:flex;align-items:center;justify-content:center;flex-shrink:0;transition:transform .15s}
.tree-arrow.open{transform:rotate(90deg)}
/* ── canvas nodes ── */
.cnode{position:absolute;background:#fff;border-radius:8px;display:flex;flex-direction:column;cursor:pointer;transition:all .15s;box-shadow:0 1px 4px rgba(0,0,0,.08);overflow:hidden}
.cnode:hover{box-shadow:0 4px 16px rgba(0,0,0,.12);transform:translateY(-1px)}
.cnode-title{font-size:12px;font-weight:600}
.cnode-sub{font-size:11px;color:#8c8c8c;margin-top:2px}
/* ── page header ── */
.page-header{display:flex;align-items:center;justify-content:space-between;margin-bottom:16px}
.page-title{font-size:16px;font-weight:600}
/* ── legend ── */
.legend{position:absolute;bottom:16px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:16px;background:#fff;padding:8px 16px;border-radius:20px;box-shadow:0 1px 6px rgba(0,0,0,.08);font-size:12px;color:#4e5969;z-index:10}
.legend-item{display:flex;align-items:center;gap:6px}
.legend-dot{width:8px;height:8px;border-radius:50%}
/* ── warehouse card grid ── */
.wh-grid{display:flex;flex-wrap:wrap;gap:16px;padding:24px;align-content:flex-start}
.wh-card{border-radius:8px;padding:14px;background:#fff;width:180px;cursor:pointer;transition:all .15s;box-shadow:0 1px 4px rgba(0,0,0,.08)}
.wh-card:hover{box-shadow:0 4px 16px rgba(0,0,0,.12);transform:translateY(-1px)}
.wh-card-title{font-size:13px;font-weight:600;margin-bottom:4px}
.wh-card-sub{font-size:11px;color:#8c8c8c}
/* ── misc ── */
.text-gray{color:#8c8c8c}
.text-blue{color:#1677ff}
.fw500{font-weight:500}
"""

ICONS = {
    'grid': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="1" width="5" height="5" rx="1"/><rect x="8" y="1" width="5" height="5" rx="1"/><rect x="1" y="8" width="5" height="5" rx="1"/><rect x="8" y="8" width="5" height="5" rx="1"/></svg>',
    'func': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="7" cy="5" r="3"/><path d="M2 13c0-2.8 2.2-5 5-5s5 2.2 5 5"/></svg>',
    'biz': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="4" width="3" height="7" rx="1"/><rect x="5.5" y="2" width="3" height="9" rx="1"/><rect x="10" y="5" width="3" height="6" rx="1"/></svg>',
    'svc': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="7" r="2"/><circle cx="10" cy="3.5" r="2"/><circle cx="10" cy="10.5" r="2"/><path d="M6 7h2M6 6l2-2M6 8l2 2"/></svg>',
    'data': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><ellipse cx="7" cy="4" rx="5" ry="2"/><path d="M2 4v6c0 1.1 2.2 2 5 2s5-.9 5-2V4"/><path d="M2 7c0 1.1 2.2 2 5 2s5-.9 5-2"/></svg>',
    'comp': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="1" width="5" height="5" rx="1"/><rect x="8" y="1" width="5" height="5" rx="1"/><rect x="1" y="8" width="5" height="5" rx="1"/><rect x="8" y="8" width="5" height="5" rx="1"/></svg>',
    'deploy': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 1l5 3v6l-5 3-5-3V4z"/><path d="M7 1v12M2 4l5 3 5-3"/></svg>',
    'repo_biz': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 12V5l5-4 5 4v7H9V8H5v4z"/></svg>',
    'repo_data': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><ellipse cx="7" cy="4" rx="5" ry="2"/><path d="M2 4v6c0 1.1 2.2 2 5 2s5-.9 5-2V4"/><path d="M2 7c0 1.1 2.2 2 5 2s5-.9 5-2"/></svg>',
    'repo_svc': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="7" r="2"/><circle cx="10" cy="3.5" r="2"/><circle cx="10" cy="10.5" r="2"/><path d="M6 7h2M6 6l2-2M6 8l2 2"/></svg>',
    'trace': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h2l2-3 3 6 2-3h2"/></svg>',
    'close': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg>',
    'plus': '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>',
    'search': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg>',
    'back': '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M8 2L4 6l4 4"/></svg>',
    'zoom_in': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/><path d="M4 6h4M6 4v4"/></svg>',
    'zoom_out': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/><path d="M4 6h4"/></svg>',
    'fit': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg>',
}

def lnav(active_section, active_item=None):
    active = active_item
    if active_section in ('proj', 'design'):
        active = 'proj'
    elif active_section == 'repo':
        active = 'repo'
    items = [
        ('项目设计', '0520-项目设计-项目列表.html', 'proj', 'grid'),
        ('公共仓库', '0520-公共仓库-数据仓库.html', 'repo', 'repo_data'),
    ]
    h = '<div class="lnav">'
    h += '<div class="lnav-logo"><svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="#1677ff" stroke-width="2.5"><path d="M6 4h12v12H6z"/><path d="M2 2h6v6H2z"/><path d="M20 20h6v6h-6z"/></svg></div>'
    for label, href, key, icon in items:
        cls = 'lnav-item active' if key == active else 'lnav-item'
        h += f'<a href="{href}" class="{cls}">{ICONS[icon]}{label}</a>'
    h += '</div>'
    return h

def page_wrap(title, lnav_html, snav_html, body_html, modal_html='', script_html=''):
    snav_section = f'<div class="content-area">{snav_html}{body_html}</div>' if snav_html else f'<div class="content-area">{body_html}</div>'
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Nexus</title>
<style>{COMMON_CSS}</style>
</head>
<body>
{lnav_html}
{snav_section}
{modal_html}
<script>{script_html}</script>
</body>
</html>"""

def drawer_js(tab_ids):
    tab_list = ','.join(f"'{t}'" for t in tab_ids)
    return f"""
function openDrawer(title){{
  var t=document.getElementById('drawerTitle'); if(t) t.textContent = title || '';
  var d=document.getElementById('drawer'); if(d) d.classList.add('open');
}}
function closeDrawer(){{
  var d=document.getElementById('drawer'); if(d) d.classList.remove('open');
}}
function switchDrawerTab(el, id){{
  el.closest('.drawer-tabs').querySelectorAll('.drawer-tab').forEach(t=>t.classList.remove('active'));
  el.classList.add('active');
  [{tab_list}].forEach(t=>{{
    var e=document.getElementById(t);
    if(e) e.style.display = t===id ? 'block' : 'none';
  }});
}}
"""

# ── Unified design space tree ───────────────────────────────────────────────

def design_space_tree(active_view):
    """Generate unified left tree for design space pages.
    active_view: 'trace','func','biz','svc','data','comp','deploy'"""

    def view_node(key, label, href, icon_key, is_active):
        arrow_cls = 'tree-arrow open' if is_active else 'tree-arrow'
        arrow_svg = '<svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg>'
        active_cls = ' tree-node active' if is_active else ''
        return f'<div class="tree-node l1{active_cls}" onclick="window.location=\'{href}\'"><span class="{arrow_cls}">{arrow_svg}</span>{ICONS[icon_key]}<a href="{href}" style="flex:1;color:inherit" onclick="event.stopPropagation()">{label}</a></div>'

    def child_node(level, text, onclick=None, active=False):
        ac = ' tree-node active' if active else ''
        oc = f' onclick="{onclick}"' if onclick else ''
        return f'<div class="tree-node l{level}{ac}"{oc}><span class="tree-arrow"></span><span>{text}</span></div>'

    def l3_node(text, onclick=None):
        oc = f' onclick="{onclick}"' if onclick else ''
        return f'<div class="tree-node l3"{oc}><span class="tree-arrow"></span><span>{text}</span></div>'

    tree = '<div class="tree-panel">'
    tree += '<div class="tree-panel-header"><span class="tree-panel-title">视图导航</span></div>'
    tree += '<div style="padding:4px 0;flex:1;overflow-y:auto">'

    # 1. 需求追溯
    is_act = active_view == 'trace'
    tree += view_node('trace', '需求追溯', '0520-设计空间-需求追溯.html', 'trace', is_act)
    if is_act:
        tree += child_node(2, 'REQ-001 用户注册需求', "openDrawer('REQ-001 用户注册需求')")
        tree += child_node(2, 'REQ-002 用户登录需求', "openDrawer('REQ-002 用户登录需求')")
        tree += child_node(2, 'REQ-003 下单需求', "openDrawer('REQ-003 下单需求')")
        tree += child_node(2, 'REQ-004 支付需求', "openDrawer('REQ-004 支付需求')")
        tree += child_node(2, 'REQ-005 消息通知需求', "openDrawer('REQ-005 消息通知需求')")

    # 2. 功能视图
    is_act = active_view == 'func'
    tree += view_node('func', '功能视图', '0520-设计空间-功能建模.html', 'func', is_act)
    if is_act:
        tree += child_node(2, 'F1 用户管理', "selectNode('F1','用户管理')", True)
        tree += l3_node('F1-1 用户注册', "selectNode('F1-1','用户注册')")
        tree += l3_node('F1-2 用户登录', "selectNode('F1-2','用户登录')")
        tree += l3_node('F1-3 权限管理', "selectNode('F1-3','权限管理')")
        tree += child_node(2, 'F2 订单管理', "selectNode('F2','订单管理')")
        tree += child_node(2, 'F3 支付管理', "selectNode('F3','支付管理')")
        tree += child_node(2, 'F4 商品管理', "selectNode('F4','商品管理')")

    # 3. 业务视图
    is_act = active_view == 'biz'
    tree += view_node('biz', '业务视图', '0520-设计空间-业务编排.html', 'biz', is_act)
    if is_act:
        tree += child_node(2, 'BC-001 用户注册流程', "selectNode('BC-001','用户注册流程')", True)
        tree += child_node(2, 'BC-002 用户登录流程', "selectNode('BC-002','用户登录流程')")
        tree += child_node(2, 'BC-003 下单流程', "selectNode('BC-003','下单流程')")
        tree += child_node(2, 'BC-004 支付流程', "selectNode('BC-004','支付流程')")

    # 4. 服务视图
    is_act = active_view == 'svc'
    tree += view_node('svc', '服务视图', '0520-设计空间-服务建模.html', 'svc', is_act)
    if is_act:
        tree += child_node(2, '用户服务', "selectNode('SVC-001','用户服务')", True)
        tree += l3_node('createUser')
        tree += l3_node('getUserById')
        tree += l3_node('updateUser')
        tree += child_node(2, '订单服务', "selectNode('SVC-002','订单服务')")
        tree += child_node(2, '支付服务', "selectNode('SVC-003','支付服务')")
        tree += child_node(2, '商品服务', "selectNode('SVC-004','商品服务')")
        tree += child_node(2, '消息服务', "selectNode('SVC-005','消息服务')")

    # 5. 数据视图
    is_act = active_view == 'data'
    tree += view_node('data', '数据视图', '0520-设计空间-数据建模.html', 'data', is_act)
    if is_act:
        tree += child_node(2, '用户域', "selectEntity('用户域')", True)
        tree += l3_node('User', "selectEntity('User')")
        tree += l3_node('UserProfile', "selectEntity('UserProfile')")
        tree += child_node(2, '订单域', "selectEntity('订单域')")
        tree += child_node(2, '支付域', "selectEntity('支付域')")

    # 6. 综合视图
    is_act = active_view == 'comp'
    tree += view_node('comp', '综合视图', '0520-设计空间-综合视图.html', 'comp', is_act)
    if is_act:
        tree += child_node(2, '用户域', "openDrawer('用户域')", True)
        tree += child_node(2, '订单域', "openDrawer('订单域')")
        tree += child_node(2, '支付域', "openDrawer('支付域')")
        tree += child_node(2, '商品域', "openDrawer('商品域')")
        tree += child_node(2, '消息域', "openDrawer('消息域')")

    # 7. 组件视图
    is_act = active_view == 'deploy'
    tree += view_node('deploy', '组件视图', '0520-设计空间-组件视图.html', 'deploy', is_act)
    if is_act:
        tree += child_node(2, 'Web前端', "openDrawer('Web前端')", True)
        tree += child_node(2, '移动端', "openDrawer('移动端')")
        tree += child_node(2, '管理后台', "openDrawer('管理后台')")
        tree += child_node(2, 'API网关', "openDrawer('API网关')")
        tree += child_node(2, '认证中心', "openDrawer('认证中心')")
        tree += child_node(2, '用户服务', "openDrawer('用户服务')")
        tree += child_node(2, '订单服务', "openDrawer('订单服务')")
        tree += child_node(2, '支付服务', "openDrawer('支付服务')")
        tree += child_node(2, '商品服务', "openDrawer('商品服务')")
        tree += child_node(2, '消息服务', "openDrawer('消息服务')")
        tree += child_node(2, 'MySQL主库', "openDrawer('MySQL主库')")
        tree += child_node(2, 'Redis缓存', "openDrawer('Redis缓存')")
        tree += child_node(2, 'ES搜索引擎', "openDrawer('ES搜索引擎')")

    tree += '</div></div>'
    return tree


def design_space_snav(project_name, right_buttons=''):
    """Snav for design space pages: project name + '设计空间' + actions."""
    return f'''<div class="snav">
  <span class="snav-project">{project_name}</span>
  <span style="font-size:13px;color:#4e5969">设计空间</span>
  <div class="snav-right">
    {right_buttons}
  </div>
</div>'''


def warehouse_snav(active_tab, right_buttons=''):
    """Snav for warehouse pages: '公共仓库' + three tabs."""
    tabs = ['数据仓库', '服务仓库', '业务仓库']
    hrefs = {
        '数据仓库': '0520-公共仓库-数据仓库.html',
        '服务仓库': '0520-公共仓库-服务仓库.html',
        '业务仓库': '0520-公共仓库-业务仓库.html',
    }
    tab_html = ''
    for t in tabs:
        cls = 'snav-tab active' if t == active_tab else 'snav-tab'
        tab_html += f'<a href="{hrefs[t]}" class="{cls}">{t}</a>'
    return f'''<div class="snav">
  <span class="snav-project">公共仓库</span>
  {tab_html}
  <div class="snav-right">
    {right_buttons}
  </div>
</div>'''


# ── Page 1: 项目列表 (modal-like, no snav) ───────────────────────────────────

def gen_proj_list():
    projects = [
        ('电商平台', '电商业务系统，包含用户、订单、支付、商品等核心域', '张三', '进行中', '2026-03-15', '#1677ff'),
        ('物流管理系统', '货物追踪、路线规划、仓储管理一体化平台', '李四', '进行中', '2026-02-20', '#722ed1'),
        ('金融风控平台', '实时风险评估与反欺诈系统', '王五', '已完成', '2026-01-10', '#52c41a'),
        ('智慧园区', '园区设备管理、能耗监控、访客系统', '赵六', '规划中', '2026-04-01', '#fa8c16'),
        ('HR管理系统', '员工信息、考勤、薪酬、绩效管理', '孙七', '进行中', '2026-03-28', '#13c2c2'),
        ('供应链协同', '供应商管理、采购、库存协同平台', '周八', '暂停', '2026-02-05', '#ff4d4f'),
        ('客服工单系统', '多渠道客服、工单流转、SLA管理', '吴九', '进行中', '2026-04-10', '#eb2f96'),
        ('数据中台', '数据采集、治理、服务化统一平台', '郑十', '规划中', '2026-05-01', '#1677ff'),
    ]
    status_map = {'进行中': 'tag-blue', '已完成': 'tag-green', '规划中': 'tag-orange', '暂停': 'tag-gray'}
    dot_map = {'进行中': 'dot-blue', '已完成': 'dot-green', '规划中': 'dot-orange', '暂停': 'dot-gray'}

    rows = ''
    for name, desc, owner, status, date, color in projects:
        rows += f'''<tr onclick="window.location='0520-设计空间-功能建模.html'">
<td><div style="display:flex;align-items:center;gap:10px">
  <div style="width:30px;height:30px;border-radius:6px;background:{color};display:flex;align-items:center;justify-content:center;flex-shrink:0">
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#fff" stroke-width="1.5"><rect x="1" y="1" width="5" height="5" rx="1"/><rect x="8" y="1" width="5" height="5" rx="1"/><rect x="1" y="8" width="5" height="5" rx="1"/><rect x="8" y="8" width="5" height="5" rx="1"/></svg>
  </div>
  <span style="font-weight:500">{name}</span>
</div></td>
<td style="color:#8c8c8c"><div style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:360px">{desc}</div></td>
<td>{owner}</td>
<td><span class="tag {status_map[status]}"><span class="dot {dot_map[status]}"></span>{status}</span></td>
<td class="text-gray">{date}</td>
<td><button class="btn btn-primary btn-sm" onclick="event.stopPropagation();window.location='0520-设计空间-功能建模.html'">进入</button>
<button class="btn btn-default btn-sm" onclick="event.stopPropagation()" style="margin-left:6px">编辑</button></td>
</tr>'''

    # No snav for project list page
    snav = ''

    body = f'''<div style="flex:1;display:flex;align-items:center;justify-content:center;background:#f0f1f3;padding:40px;overflow-y:auto">
<div style="background:#fff;border-radius:8px;box-shadow:0 4px 20px rgba(0,0,0,.08);width:1000px;max-width:95vw;max-height:85vh;display:flex;flex-direction:column">
  <div style="padding:20px 24px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:16px;font-weight:600">我的项目</span>
    <button class="btn btn-primary" onclick="document.getElementById('createModal').style.display='flex'">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新建项目
    </button>
  </div>
  <div style="padding:20px 24px;overflow-y:auto;flex:1">
    <div class="toolbar" style="margin-top:0">
      <div class="search-wrap">
        <svg class="search-icon" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg>
        <input class="search-input" placeholder="搜索项目名称">
      </div>
      <select class="select"><option>全部状态</option><option>进行中</option><option>已完成</option><option>规划中</option><option>暂停</option></select>
      <select class="select"><option>全部负责人</option><option>张三</option><option>李四</option><option>王五</option></select>
    </div>
    <div class="table-wrap">
      <table class="table">
        <thead><tr>
          <th style="width:200px">项目名称</th><th>描述</th><th style="width:90px">负责人</th>
          <th style="width:100px">状态</th><th style="width:110px">创建时间</th><th style="width:140px">操作</th>
        </tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <div style="display:flex;align-items:center;justify-content:flex-end;margin-top:16px;gap:8px;font-size:13px;color:#8c8c8c">
      共 {len(projects)} 条
      <button class="btn btn-default btn-sm">上一页</button>
      <button class="btn btn-primary btn-sm">1</button>
      <button class="btn btn-default btn-sm">下一页</button>
    </div>
  </div>
</div>
</div>'''

    modal = '''<div id="createModal" class="modal-overlay" style="display:none" onclick="if(event.target===this)this.style.display='none'">
<div class="modal" style="width:520px">
  <div class="modal-header"><span class="modal-title">新建项目</span>
    <button class="modal-close" onclick="document.getElementById('createModal').style.display='none'"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4l8 8M12 4l-8 8"/></svg></button>
  </div>
  <div class="modal-body">
    <div class="form-row"><div class="form-item"><div class="form-label">项目名称<span class="req">*</span></div><input class="form-input" placeholder="请输入项目名称"></div></div>
    <div class="form-row"><div class="form-item"><div class="form-label">项目描述</div><textarea class="form-textarea" placeholder="请输入项目描述"></textarea></div></div>
    <div class="form-row">
      <div class="form-item"><div class="form-label">负责人<span class="req">*</span></div><select class="form-select"><option>请选择</option><option>张三</option><option>李四</option><option>王五</option></select></div>
      <div class="form-item"><div class="form-label">状态</div><select class="form-select"><option>规划中</option><option>进行中</option><option>已完成</option><option>暂停</option></select></div>
    </div>
  </div>
  <div class="modal-footer">
    <button class="btn btn-default" onclick="document.getElementById('createModal').style.display='none'">取消</button>
    <button class="btn btn-primary" onclick="document.getElementById('createModal').style.display='none'">确定</button>
  </div>
</div>
</div>'''

    html = page_wrap('项目列表', lnav('proj', 'proj_list'), snav, body, modal)
    with open(f'{OUT}/0520-项目设计-项目列表.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-项目设计-项目列表.html')


# ── Page 2: 需求追溯 (NEW) ───────────────────────────────────────────────────

def gen_trace_view():
    snav = design_space_snav('电商平台', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新增需求
    </button>''')

    tree = design_space_tree('trace')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div style="position:absolute;bottom:20px;right:20px;display:flex;flex-direction:column;gap:4px;z-index:10">
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg></button>
  </div>
  <!-- Trace matrix -->
  <div style="padding:24px">
    <div style="background:#fff;border-radius:8px;padding:20px;box-shadow:0 1px 4px rgba(0,0,0,.08)">
      <div style="font-size:15px;font-weight:600;margin-bottom:16px">需求追溯矩阵</div>
      <table class="table">
        <thead><tr>
          <th>需求编号</th><th>需求名称</th><th>功能</th><th>业务链路</th><th>服务</th><th>数据实体</th><th style="width:80px">状态</th>
        </tr></thead>
        <tbody>
          <tr onclick="openDrawer('REQ-001 用户注册需求')">
            <td style="font-family:monospace;font-size:12px">REQ-001</td><td style="font-weight:500">用户注册需求</td>
            <td><span class="tag tag-blue">F1-1</span></td>
            <td><span class="tag tag-blue">BC-001</span></td>
            <td><span class="tag tag-blue">用户服务</span></td>
            <td><span class="tag tag-blue">User</span></td>
            <td><span class="tag tag-green">已覆盖</span></td>
          </tr>
          <tr onclick="openDrawer('REQ-002 用户登录需求')">
            <td style="font-family:monospace;font-size:12px">REQ-002</td><td style="font-weight:500">用户登录需求</td>
            <td><span class="tag tag-blue">F1-2</span></td>
            <td><span class="tag tag-blue">BC-002</span></td>
            <td><span class="tag tag-blue">用户服务</span></td>
            <td><span class="tag tag-blue">User</span></td>
            <td><span class="tag tag-green">已覆盖</span></td>
          </tr>
          <tr onclick="openDrawer('REQ-003 下单需求')">
            <td style="font-family:monospace;font-size:12px">REQ-003</td><td style="font-weight:500">下单需求</td>
            <td><span class="tag tag-purple">F2-1</span></td>
            <td><span class="tag tag-purple">BC-003</span></td>
            <td><span class="tag tag-purple">订单服务</span></td>
            <td><span class="tag tag-purple">Order</span></td>
            <td><span class="tag tag-green">已覆盖</span></td>
          </tr>
          <tr onclick="openDrawer('REQ-004 支付需求')">
            <td style="font-family:monospace;font-size:12px">REQ-004</td><td style="font-weight:500">支付需求</td>
            <td><span class="tag tag-green">F3-1</span></td>
            <td><span class="tag tag-green">BC-004</span></td>
            <td><span class="tag tag-green">支付服务</span></td>
            <td><span class="tag tag-green">Payment</span></td>
            <td><span class="tag tag-orange">部分覆盖</span></td>
          </tr>
          <tr onclick="openDrawer('REQ-005 消息通知需求')">
            <td style="font-family:monospace;font-size:12px">REQ-005</td><td style="font-weight:500">消息通知需求</td>
            <td>—</td>
            <td><span class="tag tag-cyan">BC-005</span></td>
            <td><span class="tag tag-cyan">消息服务</span></td>
            <td>—</td>
            <td><span class="tag tag-gray">未覆盖</span></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">REQ-001 用户注册需求</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-trace')">追溯关系</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">需求编号</div><div style="padding:6px 0;font-size:13px">REQ-001</div></div>
      <div style="margin-bottom:14px"><div class="form-label">需求名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">用户注册需求</div></div>
      <div style="margin-bottom:14px"><div class="form-label">优先级</div><span class="tag tag-red">P0</span></div>
      <div style="margin-bottom:14px"><div class="form-label">状态</div><span class="tag tag-green">已覆盖</span></div>
      <div style="margin-bottom:14px"><div class="form-label">需求描述</div><div style="padding:6px 0;font-size:13px;color:#8c8c8c;line-height:1.6">支持手机号、邮箱注册，需验证码校验，注册成功后自动登录。</div></div>
    </div>
    <div id="dt-trace" class="drawer-section" style="display:none">
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">追溯关系</div>
      <div style="display:flex;flex-direction:column;gap:8px">
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px">
          <div style="font-weight:500;margin-bottom:4px">功能</div><span class="tag tag-blue">F1-1 用户注册</span>
        </div>
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px">
          <div style="font-weight:500;margin-bottom:4px">业务链路</div><span class="tag tag-blue">BC-001 用户注册流程</span>
        </div>
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px">
          <div style="font-weight:500;margin-bottom:4px">服务</div><span class="tag tag-blue">用户服务</span>
        </div>
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px">
          <div style="font-weight:500;margin-bottom:4px">数据实体</div><span class="tag tag-blue">User</span>
        </div>
      </div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-trace'])
    html = page_wrap('需求追溯', lnav('design', 'trace'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-需求追溯.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-需求追溯.html')


# ── Page 3: 功能视图 ─────────────────────────────────────────────────────────

def gen_func_model():
    snav = design_space_snav('电商平台', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新增功能
    </button>''')

    tree = design_space_tree('func')

    canvas = '''<div class="canvas-area" style="position:relative">
  <div style="position:absolute;bottom:20px;right:20px;display:flex;flex-direction:column;gap:4px;z-index:10">
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg></button>
  </div>
  <svg style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none">
    <defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#1677ff" stroke-width="1.2"/></marker></defs>
    <line x1="200" y1="80" x2="360" y2="80" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="200" y1="180" x2="360" y2="180" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="200" y1="280" x2="360" y2="280" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="540" y1="80" x2="680" y2="80" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="540" y1="180" x2="680" y2="180" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
  </svg>
  <!-- F1 group -->
  <div style="position:absolute;left:30px;top:30px;border:1.5px dashed #d9d9d9;border-radius:8px;padding:16px;background:rgba(230,244,255,.3)">
    <div style="font-size:11px;font-weight:600;color:#1677ff;margin-bottom:12px">F1 用户管理</div>
    <div style="display:flex;gap:12px">
      <div class="cnode" style="border:1.5px solid #1677ff;width:120px;height:60px" onclick="openDrawer('F1-1 用户注册')">
        <div class="cnode-title" style="color:#1677ff">F1-1</div>
        <div class="cnode-sub">用户注册</div>
        <div style="margin-top:4px"><span class="tag tag-red" style="height:16px;font-size:10px">P0</span></div>
      </div>
      <div class="cnode" style="border:1.5px solid #1677ff;width:120px;height:60px" onclick="openDrawer('F1-2 用户登录')">
        <div class="cnode-title" style="color:#1677ff">F1-2</div>
        <div class="cnode-sub">用户登录</div>
        <div style="margin-top:4px"><span class="tag tag-red" style="height:16px;font-size:10px">P0</span></div>
      </div>
      <div class="cnode" style="border:1.5px solid #1677ff;width:120px;height:60px" onclick="openDrawer('F1-3 权限管理')">
        <div class="cnode-title" style="color:#1677ff">F1-3</div>
        <div class="cnode-sub">权限管理</div>
        <div style="margin-top:4px"><span class="tag tag-orange" style="height:16px;font-size:10px">P1</span></div>
      </div>
    </div>
  </div>
  <!-- F2 group -->
  <div style="position:absolute;left:30px;top:160px;border:1.5px dashed #d9d9d9;border-radius:8px;padding:16px;background:rgba(249,240,255,.3)">
    <div style="font-size:11px;font-weight:600;color:#722ed1;margin-bottom:12px">F2 订单管理</div>
    <div style="display:flex;gap:12px">
      <div class="cnode" style="border:1.5px solid #722ed1;width:120px;height:60px" onclick="openDrawer('F2-1 创建订单')">
        <div class="cnode-title" style="color:#722ed1">F2-1</div>
        <div class="cnode-sub">创建订单</div>
        <div style="margin-top:4px"><span class="tag tag-red" style="height:16px;font-size:10px">P0</span></div>
      </div>
      <div class="cnode" style="border:1.5px solid #722ed1;width:120px;height:60px" onclick="openDrawer('F2-2 订单查询')">
        <div class="cnode-title" style="color:#722ed1">F2-2</div>
        <div class="cnode-sub">订单查询</div>
        <div style="margin-top:4px"><span class="tag tag-orange" style="height:16px;font-size:10px">P1</span></div>
      </div>
    </div>
  </div>
  <!-- F3 group -->
  <div style="position:absolute;left:30px;top:290px;border:1.5px dashed #d9d9d9;border-radius:8px;padding:16px;background:rgba(246,255,237,.3)">
    <div style="font-size:11px;font-weight:600;color:#52c41a;margin-bottom:12px">F3 支付管理</div>
    <div style="display:flex;gap:12px">
      <div class="cnode" style="border:1.5px solid #52c41a;width:120px;height:60px" onclick="openDrawer('F3-1 发起支付')">
        <div class="cnode-title" style="color:#52c41a">F3-1</div>
        <div class="cnode-sub">发起支付</div>
        <div style="margin-top:4px"><span class="tag tag-red" style="height:16px;font-size:10px">P0</span></div>
      </div>
      <div class="cnode" style="border:1.5px solid #52c41a;width:120px;height:60px" onclick="openDrawer('F3-2 支付回调')">
        <div class="cnode-title" style="color:#52c41a">F3-2</div>
        <div class="cnode-sub">支付回调</div>
        <div style="margin-top:4px"><span class="tag tag-red" style="height:16px;font-size:10px">P0</span></div>
      </div>
    </div>
  </div>
  <div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#8c8c8c"></div>未开始</div>
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>进行中</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>已完成</div>
    <div class="legend-item"><div class="legend-dot" style="background:#ff4d4f"></div>已停用</div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">F1-1 用户注册</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-chain')">业务链路</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-svc')">关联服务</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">功能编号</div><div style="padding:6px 0;font-size:13px">F1-1</div></div>
      <div style="margin-bottom:14px"><div class="form-label">功能名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">用户注册</div></div>
      <div style="margin-bottom:14px"><div class="form-label">优先级</div><span class="tag tag-red">P0</span></div>
      <div style="margin-bottom:14px"><div class="form-label">状态</div><span class="tag tag-green">已完成</span></div>
      <div style="margin-bottom:14px"><div class="form-label">功能描述</div><div style="padding:6px 0;font-size:13px;color:#8c8c8c;line-height:1.6">支持手机号、邮箱注册，需验证码校验，注册成功后自动登录。</div></div>
      <div style="margin-bottom:14px"><div class="form-label">完成进度</div>
        <div style="margin-top:6px"><div style="height:6px;background:#f0f0f0;border-radius:3px"><div style="width:100%;height:100%;background:#52c41a;border-radius:3px"></div></div>
        <div style="font-size:12px;color:#8c8c8c;margin-top:4px">100%</div></div>
      </div>
    </div>
    <div id="dt-chain" class="drawer-section" style="display:none">
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">关联业务链路</div>
      <div style="background:#f5f5f5;border-radius:4px;padding:12px;font-size:13px">
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px"><span class="tag tag-blue">BC-001</span><span>用户注册流程</span></div>
      </div>
    </div>
    <div id="dt-svc" class="drawer-section" style="display:none">
      <div class="table-wrap"><table class="table"><thead><tr><th>服务</th><th>操作</th><th>类型</th></tr></thead>
      <tbody>
        <tr><td>用户服务</td><td>createUser</td><td><span class="tag tag-blue">写</span></td></tr>
        <tr><td>消息服务</td><td>sendSms</td><td><span class="tag tag-blue">写</span></td></tr>
      </tbody></table></div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic','dt-chain','dt-svc']) + "\nfunction selectNode(id,name){openDrawer(id+' '+name);}"
    html = page_wrap('功能视图', lnav('design','func'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-功能建模.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-功能建模.html')


# ── Page 4: 业务视图 ─────────────────────────────────────────────────────────

def gen_biz_orch():
    snav = design_space_snav('电商平台', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增链路</button>''')

    tree = design_space_tree('biz')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div style="position:absolute;bottom:20px;right:20px;display:flex;flex-direction:column;gap:4px;z-index:10">
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg></button>
  </div>
  <svg style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none">
    <defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#1677ff" stroke-width="1.2"/></marker></defs>
    <line x1="130" y1="60" x2="230" y2="60" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)"/>
    <line x1="330" y1="60" x2="430" y2="60" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)"/>
    <line x1="530" y1="60" x2="630" y2="60" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)"/>
    <line x1="730" y1="60" x2="830" y2="60" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)"/>
  </svg>
  <div style="position:absolute;left:0;top:0;right:0;height:120px;border-bottom:1px dashed #e5e6eb">
    <div style="position:absolute;left:10px;top:50%;transform:translateY(-50%);font-size:11px;color:#8c8c8c;writing-mode:vertical-rl">用户</div>
  </div>
  <div style="position:absolute;left:0;top:120px;right:0;height:120px;border-bottom:1px dashed #e5e6eb">
    <div style="position:absolute;left:10px;top:50%;transform:translateY(-50%);font-size:11px;color:#8c8c8c;writing-mode:vertical-rl">系统</div>
  </div>
  <div class="cnode" style="left:40px;top:30px;width:80px;height:50px;border:1.5px solid #1677ff" onclick="openDrawer('开始')">
    <div class="cnode-title" style="color:#1677ff;font-size:11px">开始</div>
  </div>
  <div class="cnode" style="left:240px;top:30px;width:80px;height:50px;border:1.5px solid #1677ff" onclick="openDrawer('填写信息')">
    <div class="cnode-title" style="color:#1677ff;font-size:11px">填写信息</div>
  </div>
  <div class="cnode" style="left:440px;top:30px;width:80px;height:50px;border:1.5px solid #1677ff" onclick="openDrawer('提交注册')">
    <div class="cnode-title" style="color:#1677ff;font-size:11px">提交注册</div>
  </div>
  <div class="cnode" style="left:640px;top:30px;width:80px;height:50px;border:1.5px solid #1677ff" onclick="openDrawer('注册成功')">
    <div class="cnode-title" style="color:#1677ff;font-size:11px">注册成功</div>
  </div>
  <div class="cnode" style="left:840px;top:30px;width:80px;height:50px;border:1.5px solid #52c41a" onclick="openDrawer('结束')">
    <div class="cnode-title" style="color:#52c41a;font-size:11px">结束</div>
  </div>
  <div class="cnode" style="left:440px;top:150px;width:80px;height:50px;border:1.5px solid #722ed1" onclick="openDrawer('验证码校验')">
    <div class="cnode-title" style="color:#722ed1;font-size:11px">验证码校验</div>
  </div>
  <div class="cnode" style="left:640px;top:150px;width:80px;height:50px;border:1.5px solid #722ed1" onclick="openDrawer('创建用户')">
    <div class="cnode-title" style="color:#722ed1;font-size:11px">创建用户</div>
  </div>
  <div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>用户操作</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>系统操作</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>完成节点</div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">BC-001 用户注册流程</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-steps')">步骤详情</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-func')">关联功能</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">链路编号</div><div style="padding:6px 0;font-size:13px">BC-001</div></div>
      <div style="margin-bottom:14px"><div class="form-label">链路名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">用户注册流程</div></div>
      <div style="margin-bottom:14px"><div class="form-label">所属域</div><span class="tag tag-purple">用户域</span></div>
      <div style="margin-bottom:14px"><div class="form-label">状态</div><span class="tag tag-green">已发布</span></div>
      <div style="margin-bottom:14px"><div class="form-label">描述</div><div style="padding:6px 0;font-size:13px;color:#8c8c8c;line-height:1.6">用户通过手机号或邮箱完成注册，包含验证码校验和账号创建。</div></div>
    </div>
    <div id="dt-steps" class="drawer-section" style="display:none">
      <div style="display:flex;flex-direction:column;gap:8px">
        <div style="display:flex;align-items:center;gap:10px;padding:10px;background:#f5f5f5;border-radius:4px">
          <div style="width:20px;height:20px;border-radius:50%;background:#1677ff;color:#fff;font-size:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0">1</div>
          <span style="font-size:13px">用户填写注册信息</span>
        </div>
        <div style="display:flex;align-items:center;gap:10px;padding:10px;background:#f5f5f5;border-radius:4px">
          <div style="width:20px;height:20px;border-radius:50%;background:#1677ff;color:#fff;font-size:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0">2</div>
          <span style="font-size:13px">系统发送验证码</span>
        </div>
        <div style="display:flex;align-items:center;gap:10px;padding:10px;background:#f5f5f5;border-radius:4px">
          <div style="width:20px;height:20px;border-radius:50%;background:#1677ff;color:#fff;font-size:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0">3</div>
          <span style="font-size:13px">用户提交注册</span>
        </div>
        <div style="display:flex;align-items:center;gap:10px;padding:10px;background:#f5f5f5;border-radius:4px">
          <div style="width:20px;height:20px;border-radius:50%;background:#52c41a;color:#fff;font-size:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0">4</div>
          <span style="font-size:13px">系统创建账号，注册成功</span>
        </div>
      </div>
    </div>
    <div id="dt-func" class="drawer-section" style="display:none">
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">关联功能</div>
      <div style="background:#f5f5f5;border-radius:4px;padding:12px;font-size:13px">
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px"><span class="tag tag-blue">F1-1</span><span>用户注册</span></div>
        <div style="display:flex;align-items:center;gap:8px"><span class="tag tag-blue">F1-3</span><span>权限管理</span></div>
      </div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-steps', 'dt-func']) + "\nfunction selectNode(id,name){openDrawer(id+' '+name);}"
    html = page_wrap('业务视图', lnav('design', 'biz'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-业务编排.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-业务编排.html')


# ── Page 5: 服务视图 ─────────────────────────────────────────────────────────

def gen_svc_model():
    snav = design_space_snav('电商平台', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增服务</button>''')

    tree = design_space_tree('svc')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div style="position:absolute;bottom:20px;right:20px;display:flex;flex-direction:column;gap:4px;z-index:10">
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg></button>
  </div>
  <svg style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none">
    <defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#1677ff" stroke-width="1.2"/></marker></defs>
    <line x1="170" y1="80" x2="280" y2="80" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="170" y1="200" x2="280" y2="200" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="170" y1="320" x2="280" y2="320" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="170" y1="440" x2="280" y2="440" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="450" y1="80" x2="560" y2="80" stroke="#722ed1" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
  </svg>
  <!-- SVC-001 用户服务 -->
  <div style="position:absolute;left:30px;top:50px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('SVC-001 用户服务')">
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">用户服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">UserService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#e6f4ff;color:#1677ff;padding:2px 6px;border-radius:3px">createUser</div>
      <div style="font-size:11px;background:#e6f4ff;color:#1677ff;padding:2px 6px;border-radius:3px">getUserById</div>
      <div style="font-size:11px;background:#e6f4ff;color:#1677ff;padding:2px 6px;border-radius:3px">updateUser</div>
    </div>
  </div>
  <!-- SVC-002 订单服务 -->
  <div style="position:absolute;left:30px;top:170px;border:1.5px solid #722ed1;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('SVC-002 订单服务')">
    <div style="font-size:12px;font-weight:600;color:#722ed1;margin-bottom:8px">订单服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">OrderService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#f9f0ff;color:#722ed1;padding:2px 6px;border-radius:3px">createOrder</div>
      <div style="font-size:11px;background:#f9f0ff;color:#722ed1;padding:2px 6px;border-radius:3px">queryOrder</div>
      <div style="font-size:11px;background:#f9f0ff;color:#722ed1;padding:2px 6px;border-radius:3px">cancelOrder</div>
    </div>
  </div>
  <!-- SVC-003 支付服务 -->
  <div style="position:absolute;left:30px;top:290px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('SVC-003 支付服务')">
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">支付服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">PaymentService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#f6ffed;color:#52c41a;padding:2px 6px;border-radius:3px">initPay</div>
      <div style="font-size:11px;background:#f6ffed;color:#52c41a;padding:2px 6px;border-radius:3px">callback</div>
    </div>
  </div>
  <!-- SVC-004 商品服务 -->
  <div style="position:absolute;left:30px;top:410px;border:1.5px solid #fa8c16;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('SVC-004 商品服务')">
    <div style="font-size:12px;font-weight:600;color:#fa8c16;margin-bottom:8px">商品服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">ProductService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#fff7e6;color:#fa8c16;padding:2px 6px;border-radius:3px">getProduct</div>
      <div style="font-size:11px;background:#fff7e6;color:#fa8c16;padding:2px 6px;border-radius:3px">listProducts</div>
    </div>
  </div>
  <!-- 消息服务 -->
  <div style="position:absolute;left:290px;top:50px;border:1.5px solid #13c2c2;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('SVC-005 消息服务')">
    <div style="font-size:12px;font-weight:600;color:#13c2c2;margin-bottom:8px">消息服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">MessageService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#e6fffb;color:#13c2c2;padding:2px 6px;border-radius:3px">sendSms</div>
      <div style="font-size:11px;background:#e6fffb;color:#13c2c2;padding:2px 6px;border-radius:3px">sendEmail</div>
    </div>
  </div>
  <div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>用户域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>订单域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>支付域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#fa8c16"></div>商品域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#13c2c2"></div>消息域</div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">SVC-001 用户服务</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-ops')">操作列表</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-dep')">依赖关系</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">服务编号</div><div style="padding:6px 0;font-size:13px">SVC-001</div></div>
      <div style="margin-bottom:14px"><div class="form-label">服务名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">用户服务</div></div>
      <div style="margin-bottom:14px"><div class="form-label">服务标识</div><div style="padding:6px 0;font-size:13px;font-family:monospace;color:#8c8c8c">UserService</div></div>
      <div style="margin-bottom:14px"><div class="form-label">所属域</div><span class="tag tag-purple">用户域</span></div>
      <div style="margin-bottom:14px"><div class="form-label">状态</div><span class="tag tag-green">已发布</span></div>
    </div>
    <div id="dt-ops" class="drawer-section" style="display:none">
      <div class="table-wrap"><table class="table"><thead><tr><th>操作名</th><th>类型</th><th>描述</th></tr></thead>
      <tbody>
        <tr><td style="font-family:monospace;font-size:12px">createUser</td><td><span class="tag tag-blue">写</span></td><td style="color:#8c8c8c">创建用户</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">getUserById</td><td><span class="tag tag-green">读</span></td><td style="color:#8c8c8c">按ID查询用户</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">updateUser</td><td><span class="tag tag-blue">写</span></td><td style="color:#8c8c8c">更新用户信息</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">deleteUser</td><td><span class="tag tag-red">删</span></td><td style="color:#8c8c8c">删除用户</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">listUsers</td><td><span class="tag tag-green">读</span></td><td style="color:#8c8c8c">查询用户列表</td></tr>
      </tbody></table></div>
    </div>
    <div id="dt-dep" class="drawer-section" style="display:none">
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">依赖服务</div>
      <div style="background:#f5f5f5;border-radius:4px;padding:12px;font-size:13px">
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px"><span class="tag tag-cyan">SVC-005</span><span>消息服务</span></div>
      </div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-ops', 'dt-dep']) + "\nfunction selectNode(id,name){openDrawer(id+' '+name);}"
    html = page_wrap('服务视图', lnav('design', 'svc'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-服务建模.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-服务建模.html')


# ── Page 6: 数据视图 ─────────────────────────────────────────────────────────

def gen_data_model():
    snav = design_space_snav('电商平台', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增实体</button>''')

    tree = design_space_tree('data')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div style="position:absolute;bottom:20px;right:20px;display:flex;flex-direction:column;gap:4px;z-index:10">
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg></button>
  </div>
  <!-- Entity relation diagram -->
  <svg style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none">
    <defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#8c8c8c" stroke-width="1.2"/></marker></defs>
    <line x1="200" y1="80" x2="320" y2="80" stroke="#8c8c8c" stroke-width="1" marker-end="url(#ah)" stroke-dasharray="4,3"/>
    <line x1="200" y1="220" x2="320" y2="220" stroke="#8c8c8c" stroke-width="1" marker-end="url(#ah)" stroke-dasharray="4,3"/>
    <line x1="200" y1="360" x2="320" y2="360" stroke="#8c8c8c" stroke-width="1" marker-end="url(#ah)" stroke-dasharray="4,3"/>
  </svg>
  <!-- User域 -->
  <div style="position:absolute;left:20px;top:20px;border:1.5px solid #1677ff;border-radius:10px;padding:16px;background:rgba(230,244,255,.15);width:170px" onclick="openDrawer('用户域')">
    <div style="font-size:11px;font-weight:600;color:#1677ff;margin-bottom:10px">用户域</div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#e6f4ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#1677ff;font-family:monospace">User</div>
      <div style="background:#e6f4ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#1677ff;font-family:monospace">UserProfile</div>
    </div>
  </div>
  <!-- Order域 -->
  <div style="position:absolute;left:20px;top:160px;border:1.5px solid #722ed1;border-radius:10px;padding:16px;background:rgba(249,240,255,.15);width:170px" onclick="openDrawer('订单域')">
    <div style="font-size:11px;font-weight:600;color:#722ed1;margin-bottom:10px">订单域</div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#f9f0ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#722ed1;font-family:monospace">Order</div>
      <div style="background:#f9f0ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#722ed1;font-family:monospace">OrderItem</div>
    </div>
  </div>
  <!-- Payment域 -->
  <div style="position:absolute;left:20px;top:300px;border:1.5px solid #52c41a;border-radius:10px;padding:16px;background:rgba(246,255,237,.15);width:170px" onclick="openDrawer('支付域')">
    <div style="font-size:11px;font-weight:600;color:#52c41a;margin-bottom:10px">支付域</div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#f6ffed;border-radius:4px;padding:6px 8px;font-size:11px;color:#52c41a;font-family:monospace">Payment</div>
    </div>
  </div>
  <!-- Detail panel for User -->
  <div style="position:absolute;left:330px;top:20px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:200px" onclick="openDrawer('User 实体详情')">
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">User</div>
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:6px">用户基础信息表</div>
    <div style="display:flex;flex-direction:column;gap:3px">
      <div style="font-size:11px;color:#4e5969"><span style="font-family:monospace;color:#8c8c8c">id</span> BIGINT PK</div>
      <div style="font-size:11px;color:#4e5969"><span style="font-family:monospace;color:#8c8c8c">username</span> VARCHAR</div>
      <div style="font-size:11px;color:#4e5969"><span style="font-family:monospace;color:#8c8c8c">email</span> VARCHAR</div>
      <div style="font-size:11px;color:#4e5969"><span style="font-family:monospace;color:#8c8c8c">phone</span> VARCHAR</div>
    </div>
  </div>
  <div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>用户域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>订单域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>支付域</div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">User 实体详情</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">实体信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-fields')">字段列表</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">实体名</div><div style="padding:6px 0;font-size:13px;font-family:monospace">User</div></div>
      <div style="margin-bottom:14px"><div class="form-label">所属域</div><span class="tag tag-blue">用户域</span></div>
      <div style="margin-bottom:14px"><div class="form-label">字段数</div><div style="padding:6px 0;font-size:13px">8</div></div>
      <div style="margin-bottom:14px"><div class="form-label">描述</div><div style="padding:6px 0;font-size:13px;color:#8c8c8c">用户基础信息表，存储账号、状态等核心字段。</div></div>
    </div>
    <div id="dt-fields" class="drawer-section" style="display:none">
      <div class="table-wrap"><table class="table"><thead><tr><th>字段名</th><th>类型</th><th>必填</th><th>主键</th></tr></thead>
      <tbody>
        <tr><td style="font-family:monospace;font-size:12px">id</td><td><span class="tag tag-purple">BIGINT</span></td><td><span style="color:#52c41a">✓</span></td><td><span style="color:#1677ff">PK</span></td></tr>
        <tr><td style="font-family:monospace;font-size:12px">username</td><td><span class="tag tag-blue">VARCHAR(64)</span></td><td><span style="color:#52c41a">✓</span></td><td>—</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">email</td><td><span class="tag tag-blue">VARCHAR(128)</span></td><td>—</td><td>—</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">phone</td><td><span class="tag tag-blue">VARCHAR(20)</span></td><td>—</td><td>—</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">status</td><td><span class="tag tag-orange">TINYINT</span></td><td><span style="color:#52c41a">✓</span></td><td>—</td></tr>
      </tbody></table></div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-fields']) + "\nfunction selectEntity(name){openDrawer(name+' 实体详情');}"
    html = page_wrap('数据视图', lnav('design', 'data'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-数据建模.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-数据建模.html')


# ── Page 7: 综合视图 ─────────────────────────────────────────────────────────

def gen_comp_view():
    snav = design_space_snav('电商平台', '''<button class="btn btn-default btn-sm">导出</button>''')

    tree = design_space_tree('comp')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div style="position:absolute;bottom:20px;right:20px;display:flex;flex-direction:column;gap:4px;z-index:10">
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg></button>
  </div>
  <svg style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none">
    <defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#8c8c8c" stroke-width="1.2"/></marker></defs>
    <line x1="220" y1="120" x2="340" y2="120" stroke="#8c8c8c" stroke-width="1" marker-end="url(#ah)" stroke-dasharray="4,3"/>
    <line x1="220" y1="280" x2="340" y2="280" stroke="#8c8c8c" stroke-width="1" marker-end="url(#ah)" stroke-dasharray="4,3"/>
    <line x1="220" y1="440" x2="340" y2="440" stroke="#8c8c8c" stroke-width="1" marker-end="url(#ah)" stroke-dasharray="4,3"/>
    <line x1="560" y1="120" x2="680" y2="120" stroke="#8c8c8c" stroke-width="1" marker-end="url(#ah)" stroke-dasharray="4,3"/>
    <line x1="560" y1="280" x2="680" y2="280" stroke="#8c8c8c" stroke-width="1" marker-end="url(#ah)" stroke-dasharray="4,3"/>
  </svg>
  <!-- 用户域 -->
  <div style="position:absolute;left:20px;top:20px;border:1.5px solid #1677ff;border-radius:10px;padding:16px;background:rgba(230,244,255,.15);width:190px" onclick="openDrawer('用户域')">
    <div style="font-size:11px;font-weight:600;color:#1677ff;margin-bottom:10px;display:flex;align-items:center;gap:6px">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#1677ff" stroke-width="1.5"><circle cx="6" cy="4" r="2.5"/><path d="M1 11c0-2.8 2.2-5 5-5s5 2.2 5 5"/></svg>用户域
    </div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#e6f4ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#1677ff">F1 用户管理</div>
      <div style="background:#e6f4ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#1677ff">BC-001 注册流程</div>
      <div style="background:#e6f4ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#1677ff">SVC-001 用户服务</div>
    </div>
  </div>
  <!-- 订单域 -->
  <div style="position:absolute;left:20px;top:180px;border:1.5px solid #722ed1;border-radius:10px;padding:16px;background:rgba(249,240,255,.15);width:190px" onclick="openDrawer('订单域')">
    <div style="font-size:11px;font-weight:600;color:#722ed1;margin-bottom:10px;display:flex;align-items:center;gap:6px">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#722ed1" stroke-width="1.5"><rect x="1" y="2" width="10" height="8" rx="1"/><path d="M4 2V1M8 2V1"/></svg>订单域
    </div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#f9f0ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#722ed1">F2 订单管理</div>
      <div style="background:#f9f0ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#722ed1">BC-003 下单流程</div>
      <div style="background:#f9f0ff;border-radius:4px;padding:6px 8px;font-size:11px;color:#722ed1">SVC-002 订单服务</div>
    </div>
  </div>
  <!-- 支付域 -->
  <div style="position:absolute;left:20px;top:340px;border:1.5px solid #52c41a;border-radius:10px;padding:16px;background:rgba(246,255,237,.15);width:190px" onclick="openDrawer('支付域')">
    <div style="font-size:11px;font-weight:600;color:#52c41a;margin-bottom:10px;display:flex;align-items:center;gap:6px">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#52c41a" stroke-width="1.5"><rect x="1" y="3" width="10" height="7" rx="1"/><path d="M1 6h10"/></svg>支付域
    </div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#f6ffed;border-radius:4px;padding:6px 8px;font-size:11px;color:#52c41a">F3 支付管理</div>
      <div style="background:#f6ffed;border-radius:4px;padding:6px 8px;font-size:11px;color:#52c41a">BC-004 支付流程</div>
      <div style="background:#f6ffed;border-radius:4px;padding:6px 8px;font-size:11px;color:#52c41a">SVC-003 支付服务</div>
    </div>
  </div>
  <!-- 商品域 -->
  <div style="position:absolute;left:350px;top:20px;border:1.5px solid #fa8c16;border-radius:10px;padding:16px;background:rgba(255,247,230,.15);width:190px" onclick="openDrawer('商品域')">
    <div style="font-size:11px;font-weight:600;color:#fa8c16;margin-bottom:10px;display:flex;align-items:center;gap:6px">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fa8c16" stroke-width="1.5"><path d="M2 2h8l-1 7H3L2 2z"/><path d="M4 2V1M8 2V1"/></svg>商品域
    </div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#fff7e6;border-radius:4px;padding:6px 8px;font-size:11px;color:#fa8c16">F4 商品管理</div>
      <div style="background:#fff7e6;border-radius:4px;padding:6px 8px;font-size:11px;color:#fa8c16">SVC-004 商品服务</div>
    </div>
  </div>
  <!-- 消息域 -->
  <div style="position:absolute;left:350px;top:180px;border:1.5px solid #13c2c2;border-radius:10px;padding:16px;background:rgba(230,255,251,.15);width:190px" onclick="openDrawer('消息域')">
    <div style="font-size:11px;font-weight:600;color:#13c2c2;margin-bottom:10px;display:flex;align-items:center;gap:6px">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#13c2c2" stroke-width="1.5"><path d="M1 2h10v7H1z"/><path d="M1 2l5 4 5-4"/></svg>消息域
    </div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#e6fffb;border-radius:4px;padding:6px 8px;font-size:11px;color:#13c2c2">SVC-005 消息服务</div>
    </div>
  </div>
  <div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>用户域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>订单域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>支付域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#fa8c16"></div>商品域</div>
    <div class="legend-item"><div class="legend-dot" style="background:#13c2c2"></div>消息域</div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">用户域</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">域信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-items')">包含内容</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">域名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">用户域</div></div>
      <div style="margin-bottom:14px"><div class="form-label">负责人</div><div style="padding:6px 0;font-size:13px">张三</div></div>
      <div style="margin-bottom:14px"><div class="form-label">状态</div><span class="tag tag-green">已发布</span></div>
      <div style="margin-bottom:14px"><div class="form-label">描述</div><div style="padding:6px 0;font-size:13px;color:#8c8c8c;line-height:1.6">负责用户注册、登录、权限管理等核心用户相关功能。</div></div>
    </div>
    <div id="dt-items" class="drawer-section" style="display:none">
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">包含内容</div>
      <div style="display:flex;flex-direction:column;gap:8px">
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px">
          <div style="font-weight:500;margin-bottom:6px">功能</div>
          <div style="display:flex;gap:6px;flex-wrap:wrap"><span class="tag tag-blue">F1 用户管理</span></div>
        </div>
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px">
          <div style="font-weight:500;margin-bottom:6px">业务链路</div>
          <div style="display:flex;gap:6px;flex-wrap:wrap"><span class="tag tag-blue">BC-001</span><span class="tag tag-blue">BC-002</span></div>
        </div>
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px">
          <div style="font-weight:500;margin-bottom:6px">服务</div>
          <div style="display:flex;gap:6px;flex-wrap:wrap"><span class="tag tag-blue">SVC-001</span></div>
        </div>
      </div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-items'])
    html = page_wrap('综合视图', lnav('design', 'comp'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-综合视图.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-综合视图.html')


# ── Page 8: 组件视图 ─────────────────────────────────────────────────────────

def gen_deploy_view():
    snav = design_space_snav('电商平台', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增组件</button>''')

    tree = design_space_tree('deploy')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div style="position:absolute;bottom:20px;right:20px;display:flex;flex-direction:column;gap:4px;z-index:10">
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg></button>
  </div>
  <svg style="position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none">
    <defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6" fill="none" stroke="#1677ff" stroke-width="1.2"/></marker></defs>
    <line x1="160" y1="80" x2="260" y2="80" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="160" y1="200" x2="260" y2="200" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="160" y1="320" x2="260" y2="320" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="420" y1="80" x2="520" y2="80" stroke="#722ed1" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="420" y1="200" x2="520" y2="200" stroke="#722ed1" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
  </svg>
  <!-- 前端层 -->
  <div style="position:absolute;left:20px;top:20px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('Web前端')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">前端</div>
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">Web前端</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">React 18</div>
    <div style="margin-top:6px"><span class="tag tag-blue" style="font-size:10px">SPA</span></div>
  </div>
  <div style="position:absolute;left:20px;top:160px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('移动端')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">前端</div>
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">移动端</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">React Native</div>
    <div style="margin-top:6px"><span class="tag tag-blue" style="font-size:10px">App</span></div>
  </div>
  <div style="position:absolute;left:20px;top:300px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('管理后台')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">前端</div>
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">管理后台</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Vue 3</div>
    <div style="margin-top:6px"><span class="tag tag-blue" style="font-size:10px">SPA</span></div>
  </div>
  <!-- 网关层 -->
  <div style="position:absolute;left:270px;top:20px;border:1.5px solid #722ed1;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('API网关')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">网关</div>
    <div style="font-size:12px;font-weight:600;color:#722ed1;margin-bottom:8px">API网关</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Nginx</div>
    <div style="margin-top:6px"><span class="tag tag-purple" style="font-size:10px">Gateway</span></div>
  </div>
  <div style="position:absolute;left:270px;top:160px;border:1.5px solid #722ed1;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('认证中心')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">网关</div>
    <div style="font-size:12px;font-weight:600;color:#722ed1;margin-bottom:8px">认证中心</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">OAuth2</div>
    <div style="margin-top:6px"><span class="tag tag-purple" style="font-size:10px">Auth</span></div>
  </div>
  <!-- 服务层 -->
  <div style="position:absolute;left:530px;top:20px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('用户服务')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">用户服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Java</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">SpringBoot</span></div>
  </div>
  <div style="position:absolute;left:530px;top:120px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('订单服务')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">订单服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Java</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">SpringBoot</span></div>
  </div>
  <div style="position:absolute;left:530px;top:220px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('支付服务')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">支付服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Java</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">SpringBoot</span></div>
  </div>
  <div style="position:absolute;left:530px;top:320px;border:1.5px solid #fa8c16;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('商品服务')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#fa8c16;margin-bottom:8px">商品服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Go</div>
    <div style="margin-top:6px"><span class="tag tag-orange" style="font-size:10px">Gin</span></div>
  </div>
  <div style="position:absolute;left:530px;top:420px;border:1.5px solid #13c2c2;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('消息服务')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#13c2c2;margin-bottom:8px">消息服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Python</div>
    <div style="margin-top:6px"><span class="tag tag-cyan" style="font-size:10px">FastAPI</span></div>
  </div>
  <!-- 数据层 -->
  <div style="position:absolute;left:790px;top:20px;border:1.5px solid #eb2f96;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('MySQL主库')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">数据库</div>
    <div style="font-size:12px;font-weight:600;color:#eb2f96;margin-bottom:8px">MySQL主库</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">8.0</div>
    <div style="margin-top:6px"><span class="tag tag-red" style="font-size:10px">Primary</span></div>
  </div>
  <div style="position:absolute;left:790px;top:120px;border:1.5px solid #eb2f96;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('Redis缓存')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">缓存</div>
    <div style="font-size:12px;font-weight:600;color:#eb2f96;margin-bottom:8px">Redis缓存</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">7.0</div>
    <div style="margin-top:6px"><span class="tag tag-red" style="font-size:10px">Cluster</span></div>
  </div>
  <div style="position:absolute;left:790px;top:220px;border:1.5px solid #eb2f96;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('ES搜索引擎')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">搜索</div>
    <div style="font-size:12px;font-weight:600;color:#eb2f96;margin-bottom:8px">ES搜索引擎</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">8.x</div>
    <div style="margin-top:6px"><span class="tag tag-red" style="font-size:10px">Cluster</span></div>
  </div>
  <div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>前端</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>网关</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>服务</div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">Web前端</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-dep')">依赖</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">组件名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">Web前端</div></div>
      <div style="margin-bottom:14px"><div class="form-label">类型</div><span class="tag tag-blue">前端</span></div>
      <div style="margin-bottom:14px"><div class="form-label">技术栈</div><div style="padding:6px 0;font-size:13px">React 18 + TypeScript</div></div>
      <div style="margin-bottom:14px"><div class="form-label">部署方式</div><span class="tag tag-blue">SPA</span></div>
    </div>
    <div id="dt-dep" class="drawer-section" style="display:none">
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">下游依赖</div>
      <div style="display:flex;flex-direction:column;gap:8px">
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px"><span class="tag tag-purple">API网关</span></div>
        <div style="background:#f5f5f5;border-radius:4px;padding:10px;font-size:13px"><span class="tag tag-purple">认证中心</span></div>
      </div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-dep'])
    html = page_wrap('组件视图', lnav('design', 'deploy'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-组件视图.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-组件视图.html')


# ── Warehouse helpers ─────────────────────────────────────────────────────────

def warehouse_tree(active_repo, active_item=None):
    """Left tree for warehouse pages."""
    repos = {
        'data': [
            ('用户域', ['User', 'UserProfile']),
            ('订单域', ['Order', 'OrderItem']),
            ('支付域', ['Payment']),
            ('商品域', ['Product', 'Category']),
            ('消息域', ['MessageLog']),
        ],
        'svc': [
            ('用户域', ['用户服务']),
            ('订单域', ['订单服务']),
            ('支付域', ['支付服务']),
            ('商品域', ['商品服务']),
            ('消息域', ['消息服务']),
        ],
        'biz': [
            ('用户域', ['BC-001 用户注册流程', 'BC-002 用户登录流程']),
            ('订单域', ['BC-003 下单流程']),
            ('支付域', ['BC-004 支付流程']),
        ],
    }
    tree = '<div class="tree-panel">'
    tree += '<div class="tree-panel-header"><span class="tree-panel-title">目录</span></div>'
    tree += '<div style="padding:4px 0;flex:1;overflow-y:auto">'
    for domain, items in repos.get(active_repo, []):
        tree += f'''<div class="tree-node l1">
          <span class="tree-arrow open"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
          <span>{domain}</span>
        </div>'''
        for item in items:
            tree += f'<div class="tree-node l2" onclick="openDrawer(\'{item}\')"><span class="tree-arrow"></span><span>{item}</span></div>'
    tree += '</div></div>'
    return tree


# ── Page 9: 数据仓库 ─────────────────────────────────────────────────────────

def gen_data_repo():
    snav = warehouse_snav('数据仓库', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>''')

    tree = warehouse_tree('data')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div class="wh-grid">
    <div class="wh-card" style="border:1.5px solid #1677ff" onclick="openDrawer('User')">
      <div class="wh-card-title" style="color:#1677ff">User</div>
      <div class="wh-card-sub">用户基础信息表 · 8字段</div>
      <div style="margin-top:8px"><span class="tag tag-blue">用户域</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #1677ff" onclick="openDrawer('UserProfile')">
      <div class="wh-card-title" style="color:#1677ff">UserProfile</div>
      <div class="wh-card-sub">用户扩展信息表 · 12字段</div>
      <div style="margin-top:8px"><span class="tag tag-blue">用户域</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #722ed1" onclick="openDrawer('Order')">
      <div class="wh-card-title" style="color:#722ed1">Order</div>
      <div class="wh-card-sub">订单主表 · 15字段</div>
      <div style="margin-top:8px"><span class="tag tag-purple">订单域</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #722ed1" onclick="openDrawer('OrderItem')">
      <div class="wh-card-title" style="color:#722ed1">OrderItem</div>
      <div class="wh-card-sub">订单明细表 · 10字段</div>
      <div style="margin-top:8px"><span class="tag tag-purple">订单域</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #52c41a" onclick="openDrawer('Payment')">
      <div class="wh-card-title" style="color:#52c41a">Payment</div>
      <div class="wh-card-sub">支付记录表 · 11字段</div>
      <div style="margin-top:8px"><span class="tag tag-green">支付域</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #fa8c16" onclick="openDrawer('Product')">
      <div class="wh-card-title" style="color:#fa8c16">Product</div>
      <div class="wh-card-sub">商品信息表 · 14字段</div>
      <div style="margin-top:8px"><span class="tag tag-orange">商品域</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #fa8c16" onclick="openDrawer('Category')">
      <div class="wh-card-title" style="color:#fa8c16">Category</div>
      <div class="wh-card-sub">商品分类表 · 6字段</div>
      <div style="margin-top:8px"><span class="tag tag-orange">商品域</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #13c2c2" onclick="openDrawer('MessageLog')">
      <div class="wh-card-title" style="color:#13c2c2">MessageLog</div>
      <div class="wh-card-sub">消息发送日志表 · 9字段</div>
      <div style="margin-top:8px"><span class="tag tag-cyan">消息域</span></div>
    </div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">User 实体</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">实体信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-fields')">字段列表</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">实体名</div><div style="padding:6px 0;font-size:13px;font-family:monospace">User</div></div>
      <div style="margin-bottom:14px"><div class="form-label">所属域</div><span class="tag tag-blue">用户域</span></div>
      <div style="margin-bottom:14px"><div class="form-label">字段数</div><div style="padding:6px 0;font-size:13px">8</div></div>
      <div style="margin-bottom:14px"><div class="form-label">描述</div><div style="padding:6px 0;font-size:13px;color:#8c8c8c">用户基础信息表，存储账号、状态等核心字段。</div></div>
    </div>
    <div id="dt-fields" class="drawer-section" style="display:none">
      <div class="table-wrap"><table class="table"><thead><tr><th>字段名</th><th>类型</th><th>必填</th><th>主键</th></tr></thead>
      <tbody>
        <tr><td style="font-family:monospace;font-size:12px">id</td><td><span class="tag tag-purple">BIGINT</span></td><td><span style="color:#52c41a">✓</span></td><td><span style="color:#1677ff">PK</span></td></tr>
        <tr><td style="font-family:monospace;font-size:12px">username</td><td><span class="tag tag-blue">VARCHAR(64)</span></td><td><span style="color:#52c41a">✓</span></td><td>—</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">email</td><td><span class="tag tag-blue">VARCHAR(128)</span></td><td>—</td><td>—</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">phone</td><td><span class="tag tag-blue">VARCHAR(20)</span></td><td>—</td><td>—</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">status</td><td><span class="tag tag-orange">TINYINT</span></td><td><span style="color:#52c41a">✓</span></td><td>—</td></tr>
      </tbody></table></div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-fields'])
    html = page_wrap('数据仓库', lnav('repo', 'data_repo'), snav, body, drawer, script)
    with open(f'{OUT}/0520-公共仓库-数据仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-公共仓库-数据仓库.html')


# ── Page 10: 服务仓库 ────────────────────────────────────────────────────────

def gen_svc_repo():
    snav = warehouse_snav('服务仓库', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>''')

    tree = warehouse_tree('svc')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div class="wh-grid">
    <div class="wh-card" style="border:1.5px solid #1677ff" onclick="openDrawer('SVC-001 用户服务')">
      <div class="wh-card-title" style="color:#1677ff">用户服务</div>
      <div class="wh-card-sub" style="font-family:monospace">UserService · 5操作</div>
      <div style="margin-top:8px"><span class="tag tag-blue">用户域</span><span class="tag tag-green" style="margin-left:6px">已发布</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #722ed1" onclick="openDrawer('SVC-002 订单服务')">
      <div class="wh-card-title" style="color:#722ed1">订单服务</div>
      <div class="wh-card-sub" style="font-family:monospace">OrderService · 4操作</div>
      <div style="margin-top:8px"><span class="tag tag-purple">订单域</span><span class="tag tag-green" style="margin-left:6px">已发布</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #52c41a" onclick="openDrawer('SVC-003 支付服务')">
      <div class="wh-card-title" style="color:#52c41a">支付服务</div>
      <div class="wh-card-sub" style="font-family:monospace">PaymentService · 3操作</div>
      <div style="margin-top:8px"><span class="tag tag-green">支付域</span><span class="tag tag-blue" style="margin-left:6px">开发中</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #fa8c16" onclick="openDrawer('SVC-004 商品服务')">
      <div class="wh-card-title" style="color:#fa8c16">商品服务</div>
      <div class="wh-card-sub" style="font-family:monospace">ProductService · 4操作</div>
      <div style="margin-top:8px"><span class="tag tag-orange">商品域</span><span class="tag tag-green" style="margin-left:6px">已发布</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #13c2c2" onclick="openDrawer('SVC-005 消息服务')">
      <div class="wh-card-title" style="color:#13c2c2">消息服务</div>
      <div class="wh-card-sub" style="font-family:monospace">MessageService · 2操作</div>
      <div style="margin-top:8px"><span class="tag tag-cyan">消息域</span><span class="tag tag-green" style="margin-left:6px">已发布</span></div>
    </div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">SVC-001 用户服务</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">服务信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-ops')">操作列表</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">编号</div><div style="padding:6px 0;font-size:13px">SVC-001</div></div>
      <div style="margin-bottom:14px"><div class="form-label">服务名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">用户服务</div></div>
      <div style="margin-bottom:14px"><div class="form-label">标识</div><div style="padding:6px 0;font-size:13px;font-family:monospace;color:#8c8c8c">UserService</div></div>
      <div style="margin-bottom:14px"><div class="form-label">所属域</div><span class="tag tag-blue">用户域</span></div>
      <div style="margin-bottom:14px"><div class="form-label">状态</div><span class="tag tag-green">已发布</span></div>
    </div>
    <div id="dt-ops" class="drawer-section" style="display:none">
      <div class="table-wrap"><table class="table"><thead><tr><th>操作名</th><th>类型</th><th>描述</th></tr></thead>
      <tbody>
        <tr><td style="font-family:monospace;font-size:12px">createUser</td><td><span class="tag tag-blue">写</span></td><td style="color:#8c8c8c">创建用户</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">getUserById</td><td><span class="tag tag-green">读</span></td><td style="color:#8c8c8c">按ID查询</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">updateUser</td><td><span class="tag tag-blue">写</span></td><td style="color:#8c8c8c">更新用户</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">deleteUser</td><td><span class="tag tag-red">删</span></td><td style="color:#8c8c8c">删除用户</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">listUsers</td><td><span class="tag tag-green">读</span></td><td style="color:#8c8c8c">查询列表</td></tr>
      </tbody></table></div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-ops'])
    html = page_wrap('服务仓库', lnav('repo', 'svc_repo'), snav, body, drawer, script)
    with open(f'{OUT}/0520-公共仓库-服务仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-公共仓库-服务仓库.html')


# ── Page 11: 业务仓库 ────────────────────────────────────────────────────────

def gen_biz_repo():
    snav = warehouse_snav('业务仓库', '''<button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>''')

    tree = warehouse_tree('biz')

    canvas = '''<div class="canvas-area" style="position:relative;overflow:auto">
  <div class="wh-grid">
    <div class="wh-card" style="border:1.5px solid #1677ff" onclick="openDrawer('BC-001 用户注册流程')">
      <div class="wh-card-title" style="color:#1677ff">BC-001</div>
      <div class="wh-card-sub">用户注册流程</div>
      <div style="margin-top:8px"><span class="tag tag-blue">用户域</span><span class="tag tag-green" style="margin-left:6px">已发布</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #1677ff" onclick="openDrawer('BC-002 用户登录流程')">
      <div class="wh-card-title" style="color:#1677ff">BC-002</div>
      <div class="wh-card-sub">用户登录流程</div>
      <div style="margin-top:8px"><span class="tag tag-blue">用户域</span><span class="tag tag-green" style="margin-left:6px">已发布</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #722ed1" onclick="openDrawer('BC-003 下单流程')">
      <div class="wh-card-title" style="color:#722ed1">BC-003</div>
      <div class="wh-card-sub">下单流程</div>
      <div style="margin-top:8px"><span class="tag tag-purple">订单域</span><span class="tag tag-green" style="margin-left:6px">已发布</span></div>
    </div>
    <div class="wh-card" style="border:1.5px solid #52c41a" onclick="openDrawer('BC-004 支付流程')">
      <div class="wh-card-title" style="color:#52c41a">BC-004</div>
      <div class="wh-card-sub">支付流程</div>
      <div style="margin-top:8px"><span class="tag tag-green">支付域</span><span class="tag tag-blue" style="margin-left:6px">草稿</span></div>
    </div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">BC-001 用户注册流程</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-steps')">步骤</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">编号</div><div style="padding:6px 0;font-size:13px">BC-001</div></div>
      <div style="margin-bottom:14px"><div class="form-label">名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">用户注册流程</div></div>
      <div style="margin-bottom:14px"><div class="form-label">所属域</div><span class="tag tag-blue">用户域</span></div>
      <div style="margin-bottom:14px"><div class="form-label">状态</div><span class="tag tag-green">已发布</span></div>
    </div>
    <div id="dt-steps" class="drawer-section" style="display:none">
      <div style="display:flex;flex-direction:column;gap:8px">
        <div style="display:flex;align-items:center;gap:10px;padding:10px;background:#f5f5f5;border-radius:4px">
          <div style="width:20px;height:20px;border-radius:50%;background:#1677ff;color:#fff;font-size:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0">1</div>
          <span style="font-size:13px">填写注册信息</span>
        </div>
        <div style="display:flex;align-items:center;gap:10px;padding:10px;background:#f5f5f5;border-radius:4px">
          <div style="width:20px;height:20px;border-radius:50%;background:#1677ff;color:#fff;font-size:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0">2</div>
          <span style="font-size:13px">验证码校验</span>
        </div>
        <div style="display:flex;align-items:center;gap:10px;padding:10px;background:#f5f5f5;border-radius:4px">
          <div style="width:20px;height:20px;border-radius:50%;background:#52c41a;color:#fff;font-size:11px;display:flex;align-items:center;justify-content:center;flex-shrink:0">3</div>
          <span style="font-size:13px">创建账号，注册成功</span>
        </div>
      </div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-steps'])
    html = page_wrap('业务仓库', lnav('repo', 'biz_repo'), snav, body, drawer, script)
    with open(f'{OUT}/0520-公共仓库-业务仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-公共仓库-业务仓库.html')


# ── Main ─────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    gen_proj_list()
    gen_trace_view()
    gen_func_model()
    gen_biz_orch()
    gen_svc_model()
    gen_data_model()
    gen_comp_view()
    gen_deploy_view()
    gen_data_repo()
    gen_svc_repo()
    gen_biz_repo()
    print('\nAll done!')




