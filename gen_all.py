"""
gen_all.py - Generate all 10 HTML prototype files.
Layout (Nexus V2.1 design):
  - Left sidebar (56px): dark narrow icon-only nav
  - Top nav bar: project name + module tabs + actions
  - Main area: canvas (design space) or table (repo/list)
  - Right drawer: slides in from right on node/row click
"""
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
/* ── misc ── */
.text-gray{color:#8c8c8c}
.text-blue{color:#1677ff}
.fw500{font-weight:500}
"""

# ── shared SVG icons ────────────────────────────────────────────────────────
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
    'close': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg>',
    'plus': '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>',
    'search': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg>',
    'back': '<svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M8 2L4 6l4 4"/></svg>',
    'zoom_in': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/><path d="M4 6h4M6 4v4"/></svg>',
    'zoom_out': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/><path d="M4 6h4"/></svg>',
    'fit': '<svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg>',
}

# ── page fragments ──────────────────────────────────────────────────────────

def lnav(active_section, active_item=None):
    """Left navigation sidebar (white with icon+label)."""
    # Map all project-related pages to 'proj', all repo pages to 'repo'
    active = active_item
    if active_section in ('proj', 'design'):
        active = 'proj'
    elif active_section == 'repo':
        active = 'repo'

    items = [
        ('项目设计', '0520-项目设计-项目列表.html', 'proj', 'grid'),
        ('公共仓库', '0520-公共仓库-业务仓库.html', 'repo', 'repo_biz'),
    ]

    h = '<div class="lnav">'
    h += '<div class="lnav-logo"><svg width="28" height="28" viewBox="0 0 28 28" fill="none" stroke="#1677ff" stroke-width="2.5"><path d="M6 4h12v12H6z"/><path d="M2 2h6v6H2z"/><path d="M20 20h6v6h-6z"/></svg></div>'

    for label, href, key, icon in items:
        cls = 'lnav-item active' if key == active else 'lnav-item'
        h += f'<a href="{href}" class="{cls}">{ICONS[icon]}{label}</a>'

    h += '</div>'
    return h


def page_wrap(title, lnav_html, snav_html, body_html, modal_html='', script_html=''):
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
<div class="content-area">
{snav_html}
{body_html}
</div>
{modal_html}
<script>{script_html}</script>
</body>
</html>"""


def drawer_js(tab_ids):
    """Generate JS for drawer open/close and tab switching."""
    tab_list = ','.join(f"'{t}'" for t in tab_ids)
    return f"""
function openDrawer(title){{
  document.getElementById('drawerTitle').textContent = title || '';
  document.getElementById('drawer').classList.add('open');
}}
function closeDrawer(){{
  document.getElementById('drawer').classList.remove('open');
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


# ── Page 1: 项目列表 ─────────────────────────────────────────────────────────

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

    snav = '''<div class="snav">
  <span class="snav-project">我的项目</span>
  <div class="snav-tab active">项目列表</div>
  <div class="snav-tab">设计空间</div>
  <div class="snav-tab">应用列表</div>
  <div class="snav-right">
    <button class="btn btn-primary" onclick="document.getElementById('createModal').style.display='flex'">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新建项目
    </button>
  </div>
</div>'''

    body = f'''<div class="main-scroll">
<div class="toolbar">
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

def gen_func_model():
    snav = '''<div class="snav">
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
</div>'''

    # Tree nodes for left panel inside canvas
    tree = '''<div class="tree-panel">
  <div style="padding:10px 12px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:13px;font-weight:600">功能树</span>
    <button class="btn-link" style="font-size:12px">+ 新增</button>
  </div>
  <div style="padding:4px 0;flex:1;overflow-y:auto">
    <div class="tree-node l1 active" onclick="selectNode('F1','用户管理')">
      <span class="tree-arrow open"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>F1 用户管理</span>
    </div>
    <div class="tree-node l2" onclick="selectNode('F1-1','用户注册')">
      <span class="tree-arrow"></span>
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6" cy="4" r="2.5"/><path d="M1 11c0-2.8 2.2-5 5-5s5 2.2 5 5"/></svg>
      <span>F1-1 用户注册</span>
    </div>
    <div class="tree-node l2" onclick="selectNode('F1-2','用户登录')">
      <span class="tree-arrow"></span>
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="3" width="10" height="7" rx="1"/><path d="M4 3V2M8 3V2"/></svg>
      <span>F1-2 用户登录</span>
    </div>
    <div class="tree-node l2" onclick="selectNode('F1-3','权限管理')">
      <span class="tree-arrow"></span>
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 1l4 2.5v3.5c0 2.5-2 4.5-4 5-2-0.5-4-2.5-4-5V3.5z"/></svg>
      <span>F1-3 权限管理</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('F2','订单管理')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>F2 订单管理</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('F3','支付管理')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>F3 支付管理</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('F4','商品管理')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>F4 商品管理</span>
    </div>
  </div>
</div>'''

    # Canvas with function nodes
    canvas = '''<div class="canvas-area" style="position:relative">
  <!-- zoom controls -->
  <div style="position:absolute;bottom:20px;right:20px;display:flex;flex-direction:column;gap:4px;z-index:10">
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 7h10"/></svg></button>
    <button class="btn-icon"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M1 5V1h4M9 1h4v4M13 9v4H9M5 13H1V9"/></svg></button>
  </div>
  <!-- SVG arrows -->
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


# ── Page 3: 业务视图 ─────────────────────────────────────────────────────────

def gen_biz_orch():
    snav = '''<div class="snav">
  <span class="snav-project">电商平台</span>
  <div class="snav-tab">功能视图</div>
  <div class="snav-tab"><div class="snav-tab active">业务视图</div></div>
  <div class="snav-tab">服务视图</div>
  <div class="snav-tab">数据视图</div>
  <div class="snav-tab">综合视图</div>
  <div class="snav-tab">组件视图</div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增链路</button>
  </div>
</div>'''

    tree = '''<div class="tree-panel">
  <div style="padding:10px 12px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:13px;font-weight:600">链路树</span>
    <button class="btn-link" style="font-size:12px">+ 新增</button>
  </div>
  <div style="padding:4px 0">
    <div class="tree-node l1 active" onclick="selectNode('BC-001','用户注册流程')">
      <span class="tree-arrow"></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 6h9M2 3h9M2 9h6"/></svg>
      <span>BC-001 用户注册流程</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('BC-002','用户登录流程')">
      <span class="tree-arrow"></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 6h9M2 3h9M2 9h6"/></svg>
      <span>BC-002 用户登录流程</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('BC-003','下单流程')">
      <span class="tree-arrow"></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 6h9M2 3h9M2 9h6"/></svg>
      <span>BC-003 下单流程</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('BC-004','支付流程')">
      <span class="tree-arrow"></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 6h9M2 3h9M2 9h6"/></svg>
      <span>BC-004 支付流程</span>
    </div>
  </div>
</div>'''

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
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">流程步骤</div>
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


# ── Page 4: 服务视图 ─────────────────────────────────────────────────────────

def gen_svc_model():
    snav = '''<div class="snav">
  <span class="snav-project">电商平台</span>
  <div class="snav-tab">功能视图</div>
  <div class="snav-tab">业务视图</div>
  <div class="snav-tab"><div class="snav-tab active">服务视图</div></div>
  <div class="snav-tab">数据视图</div>
  <div class="snav-tab">综合视图</div>
  <div class="snav-tab">组件视图</div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增服务</button>
  </div>
</div>'''

    tree = '''<div class="tree-panel">
  <div style="padding:10px 12px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:13px;font-weight:600">服务树</span>
    <button class="btn-link" style="font-size:12px">+ 新增</button>
  </div>
  <div style="padding:4px 0">
    <div class="tree-node l1 active" onclick="selectNode('SVC-001','用户服务')">
      <span class="tree-arrow open"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="6.5" r="2"/><circle cx="9" cy="3" r="2"/><circle cx="9" cy="10" r="2"/><path d="M6 6.5h1M6 5.5l1-2M6 7.5l1 2"/></svg>
      <span>用户服务</span>
    </div>
    <div class="tree-node l2" onclick="selectNode('op-1','createUser')">
      <span class="tree-arrow"></span>
      <svg width="11" height="11" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 5.5h7M5.5 2v7"/></svg>
      <span>createUser</span>
    </div>
    <div class="tree-node l2" onclick="selectNode('op-2','getUserById')">
      <span class="tree-arrow"></span>
      <svg width="11" height="11" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="5.5" cy="5.5" r="3"/></svg>
      <span>getUserById</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('SVC-002','订单服务')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="6.5" r="2"/><circle cx="9" cy="3" r="2"/><circle cx="9" cy="10" r="2"/><path d="M6 6.5h1M6 5.5l1-2M6 7.5l1 2"/></svg>
      <span>订单服务</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('SVC-003','支付服务')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="6.5" r="2"/><circle cx="9" cy="3" r="2"/><circle cx="9" cy="10" r="2"/><path d="M6 6.5h1M6 5.5l1-2M6 7.5l1 2"/></svg>
      <span>支付服务</span>
    </div>
    <div class="tree-node l1" onclick="selectNode('SVC-004','商品服务')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="6.5" r="2"/><circle cx="9" cy="3" r="2"/><circle cx="9" cy="10" r="2"/><path d="M6 6.5h1M6 5.5l1-2M6 7.5l1 2"/></svg>
      <span>商品服务</span>
    </div>
  </div>
</div>'''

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


# ── Page 5: 数据视图 (TABLE layout) ──────────────────────────────────────────

def gen_data_model():
    snav = '''<div class="snav">
  <span class="snav-project">电商平台</span>
  <div class="snav-tab">功能视图</div>
  <div class="snav-tab">业务视图</div>
  <div class="snav-tab">服务视图</div>
  <div class="snav-tab"><div class="snav-tab active">数据视图</div></div>
  <div class="snav-tab">综合视图</div>
  <div class="snav-tab">组件视图</div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增实体</button>
  </div>
</div>'''

    tree = '''<div class="tree-panel">
  <div style="padding:10px 12px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:13px;font-weight:600">实体树</span>
    <button class="btn-link" style="font-size:12px">+ 新增</button>
  </div>
  <div style="padding:4px 0">
    <div class="tree-node l1 active" onclick="selectEntity('用户域')">
      <span class="tree-arrow open"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>用户域</span>
    </div>
    <div class="tree-node l2 active" onclick="selectEntity('User')">
      <span class="tree-arrow"></span>
      <svg width="11" height="11" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="1" width="9" height="9" rx="1"/><path d="M1 4h9"/></svg>
      <span>User</span>
    </div>
    <div class="tree-node l2" onclick="selectEntity('UserProfile')">
      <span class="tree-arrow"></span>
      <svg width="11" height="11" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="1" width="9" height="9" rx="1"/><path d="M1 4h9"/></svg>
      <span>UserProfile</span>
    </div>
    <div class="tree-node l1" onclick="selectEntity('订单域')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>订单域</span>
    </div>
    <div class="tree-node l1" onclick="selectEntity('支付域')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>支付域</span>
    </div>
  </div>
</div>'''

    table_area = '''<div style="flex:1;display:flex;flex-direction:column;overflow:hidden">
  <div style="padding:12px 16px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;gap:12px">
    <span style="font-size:13px;font-weight:600">User</span>
    <span class="tag tag-blue">用户域</span>
    <span style="font-size:12px;color:#8c8c8c;margin-left:auto">共 8 个字段</span>
  </div>
  <div class="main-scroll" style="flex:1">
    <div class="table-wrap">
      <table class="table">
        <thead><tr>
          <th style="width:160px">字段名</th>
          <th style="width:120px">类型</th>
          <th style="width:80px">必填</th>
          <th style="width:80px">主键</th>
          <th>描述</th>
          <th style="width:100px">操作</th>
        </tr></thead>
        <tbody>
          <tr onclick="openDrawer('id 字段详情')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">id</td>
            <td><span class="tag tag-purple">BIGINT</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td><span style="color:#1677ff">PK</span></td>
            <td style="color:#8c8c8c">用户唯一标识</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer('username 字段详情')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">username</td>
            <td><span class="tag tag-blue">VARCHAR(64)</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">用户名，唯一</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer('email 字段详情')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">email</td>
            <td><span class="tag tag-blue">VARCHAR(128)</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">邮箱地址</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer('phone 字段详情')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">phone</td>
            <td><span class="tag tag-blue">VARCHAR(20)</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">手机号</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer('status 字段详情')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">status</td>
            <td><span class="tag tag-orange">TINYINT</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">状态：0禁用 1启用</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer('created_at 字段详情')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">created_at</td>
            <td><span class="tag tag-cyan">DATETIME</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">创建时间</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer('updated_at 字段详情')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">updated_at</td>
            <td><span class="tag tag-cyan">DATETIME</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">更新时间</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer('deleted_at 字段详情')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">deleted_at</td>
            <td><span class="tag tag-cyan">DATETIME</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">软删除时间</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{tree}{table_area}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">id 字段详情</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">字段信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-rel')">关联关系</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">字段名</div><div style="padding:6px 0;font-size:13px;font-family:monospace">id</div></div>
      <div style="margin-bottom:14px"><div class="form-label">数据类型</div><span class="tag tag-purple">BIGINT</span></div>
      <div style="margin-bottom:14px"><div class="form-label">是否主键</div><span class="tag tag-blue">是</span></div>
      <div style="margin-bottom:14px"><div class="form-label">是否必填</div><span class="tag tag-green">是</span></div>
      <div style="margin-bottom:14px"><div class="form-label">描述</div><div style="padding:6px 0;font-size:13px;color:#8c8c8c">用户唯一标识，自增主键</div></div>
    </div>
    <div id="dt-rel" class="drawer-section" style="display:none">
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">关联关系</div>
      <div style="background:#f5f5f5;border-radius:4px;padding:12px;font-size:13px">
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px">
          <span class="tag tag-purple">1:N</span><span>UserProfile.user_id</span>
        </div>
      </div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-rel']) + "\nfunction selectEntity(name){document.querySelector('.drawer-title') && openDrawer(name);}"
    html = page_wrap('数据视图', lnav('design', 'data'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-数据建模.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-数据建模.html')


# ── Page 6: 综合视图 ─────────────────────────────────────────────────────────

def gen_comp_view():
    snav = '''<div class="snav">
  <span class="snav-project">电商平台</span>
  <div class="snav-tab">功能视图</div>
  <div class="snav-tab">业务视图</div>
  <div class="snav-tab">服务视图</div>
  <div class="snav-tab">数据视图</div>
  <div class="snav-tab"><div class="snav-tab active">综合视图</div></div>
  <div class="snav-tab">组件视图</div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
  </div>
</div>'''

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

    body = f'<div style="flex:1;display:flex;overflow:hidden">{canvas}</div>'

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


# ── Page 7: 组件视图 ─────────────────────────────────────────────────────────

def gen_deploy_view():
    snav = '''<div class="snav">
  <span class="snav-project">电商平台</span>
  <div class="snav-tab">功能视图</div>
  <div class="snav-tab">业务视图</div>
  <div class="snav-tab">服务视图</div>
  <div class="snav-tab">数据视图</div>
  <div class="snav-tab">综合视图</div>
  <div class="snav-tab"><div class="snav-tab active">组件视图</div></div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增组件</button>
  </div>
</div>'''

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
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Spring Boot</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">Microservice</span></div>
  </div>
  <div style="position:absolute;left:530px;top:160px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('订单服务')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">订单服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Spring Boot</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">Microservice</span></div>
  </div>
  <div style="position:absolute;left:530px;top:300px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer('支付服务')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">支付服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Spring Boot</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">Microservice</span></div>
  </div>
  <div class="legend">
    <div class="legend-item"><div class="legend-dot" style="background:#1677ff"></div>前端</div>
    <div class="legend-item"><div class="legend-dot" style="background:#722ed1"></div>网关</div>
    <div class="legend-item"><div class="legend-dot" style="background:#52c41a"></div>服务</div>
  </div>
</div>'''

    body = f'<div style="flex:1;display:flex;overflow:hidden">{canvas}</div>'

    drawer = '''<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">Web前端</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,'dt-basic')">组件信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,'dt-dep')">依赖关系</div>
  </div>
  <div class="drawer-body">
    <div id="dt-basic" class="drawer-section">
      <div style="margin-bottom:14px"><div class="form-label">组件名称</div><div style="padding:6px 0;font-size:13px;font-weight:500">Web前端</div></div>
      <div style="margin-bottom:14px"><div class="form-label">技术栈</div><div style="padding:6px 0;font-size:13px;font-family:monospace;color:#8c8c8c">React 18 + TypeScript</div></div>
      <div style="margin-bottom:14px"><div class="form-label">类型</div><span class="tag tag-blue">前端</span></div>
      <div style="margin-bottom:14px"><div class="form-label">状态</div><span class="tag tag-green">已发布</span></div>
    </div>
    <div id="dt-dep" class="drawer-section" style="display:none">
      <div style="font-size:13px;color:#8c8c8c;margin-bottom:10px">依赖组件</div>
      <div style="background:#f5f5f5;border-radius:4px;padding:12px;font-size:13px">
        <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px"><span class="tag tag-purple">网关</span><span>API网关</span></div>
        <div style="display:flex;align-items:center;gap:8px"><span class="tag tag-purple">网关</span><span>认证中心</span></div>
      </div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-dep'])
    html = page_wrap('组件视图', lnav('design', 'deploy'), snav, body, drawer, script)
    with open(f'{OUT}/0520-设计空间-组件视图.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-设计空间-组件视图.html')


# ── Page 8: 业务仓库 ─────────────────────────────────────────────────────────

def gen_biz_repo():
    snav = '''<div class="snav">
  <span class="snav-project">公共仓库</span>
  <div class="snav-tab active">业务仓库</div>
  <div class="snav-tab">数据仓库</div>
  <div class="snav-tab">服务仓库</div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''

    body = '''<div class="main-scroll">
  <div class="toolbar">
    <div class="search-wrap">
      <svg class="search-icon" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg>
      <input class="search-input" placeholder="搜索业务链路">
    </div>
    <select class="select"><option>全部域</option><option>用户域</option><option>订单域</option><option>支付域</option></select>
    <select class="select"><option>全部状态</option><option>已发布</option><option>草稿</option></select>
  </div>
  <div class="table-wrap">
    <table class="table">
      <thead><tr>
        <th style="width:100px">编号</th><th style="width:180px">链路名称</th><th style="width:100px">所属域</th>
        <th style="width:100px">状态</th><th>描述</th><th style="width:120px">更新时间</th><th style="width:100px">操作</th>
      </tr></thead>
      <tbody>
        <tr onclick="openDrawer('BC-001 用户注册流程')">
          <td style="font-family:monospace;font-size:12px">BC-001</td>
          <td style="font-weight:500">用户注册流程</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td style="color:#8c8c8c">手机号/邮箱注册，含验证码校验</td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('BC-002 用户登录流程')">
          <td style="font-family:monospace;font-size:12px">BC-002</td>
          <td style="font-weight:500">用户登录流程</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td style="color:#8c8c8c">密码/验证码双因素登录</td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('BC-003 下单流程')">
          <td style="font-family:monospace;font-size:12px">BC-003</td>
          <td style="font-weight:500">下单流程</td>
          <td><span class="tag tag-purple">订单域</span></td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td style="color:#8c8c8c">选品、加购、结算、创建订单</td>
          <td class="text-gray">2026-05-12</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('BC-004 支付流程')">
          <td style="font-family:monospace;font-size:12px">BC-004</td>
          <td style="font-weight:500">支付流程</td>
          <td><span class="tag tag-green">支付域</span></td>
          <td><span class="tag tag-blue"><span class="dot dot-blue"></span>草稿</span></td>
          <td style="color:#8c8c8c">发起支付、回调处理、状态同步</td>
          <td class="text-gray">2026-05-15</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
      </tbody>
    </table>
  </div>
</div>'''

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
    with open(f'{OUT}/0520-业务仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-业务仓库.html')


# ── Page 9: 数据仓库 ─────────────────────────────────────────────────────────

def gen_data_repo():
    snav = '''<div class="snav">
  <span class="snav-project">公共仓库</span>
  <div class="snav-tab">业务仓库</div>
  <div class="snav-tab active">数据仓库</div>
  <div class="snav-tab">服务仓库</div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''

    body = '''<div class="main-scroll">
  <div class="toolbar">
    <div class="search-wrap">
      <svg class="search-icon" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg>
      <input class="search-input" placeholder="搜索实体名称">
    </div>
    <select class="select"><option>全部域</option><option>用户域</option><option>订单域</option><option>支付域</option></select>
  </div>
  <div class="table-wrap">
    <table class="table">
      <thead><tr>
        <th style="width:160px">实体名</th><th style="width:100px">所属域</th>
        <th style="width:80px">字段数</th><th>描述</th><th style="width:120px">更新时间</th><th style="width:100px">操作</th>
      </tr></thead>
      <tbody>
        <tr onclick="openDrawer('User 实体')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">User</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td style="color:#8c8c8c">8</td>
          <td style="color:#8c8c8c">用户基础信息表</td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('UserProfile 实体')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">UserProfile</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td style="color:#8c8c8c">12</td>
          <td style="color:#8c8c8c">用户扩展信息表</td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('Order 实体')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">Order</td>
          <td><span class="tag tag-purple">订单域</span></td>
          <td style="color:#8c8c8c">15</td>
          <td style="color:#8c8c8c">订单主表</td>
          <td class="text-gray">2026-05-12</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('OrderItem 实体')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">OrderItem</td>
          <td><span class="tag tag-purple">订单域</span></td>
          <td style="color:#8c8c8c">10</td>
          <td style="color:#8c8c8c">订单明细表</td>
          <td class="text-gray">2026-05-12</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('Payment 实体')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">Payment</td>
          <td><span class="tag tag-green">支付域</span></td>
          <td style="color:#8c8c8c">11</td>
          <td style="color:#8c8c8c">支付记录表</td>
          <td class="text-gray">2026-05-15</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
      </tbody>
    </table>
  </div>
</div>'''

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
      <div class="table-wrap"><table class="table"><thead><tr><th>字段名</th><th>类型</th><th>说明</th></tr></thead>
      <tbody>
        <tr><td style="font-family:monospace;font-size:12px">id</td><td><span class="tag tag-purple">BIGINT</span></td><td style="color:#8c8c8c">主键</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">username</td><td><span class="tag tag-blue">VARCHAR</span></td><td style="color:#8c8c8c">用户名</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">email</td><td><span class="tag tag-blue">VARCHAR</span></td><td style="color:#8c8c8c">邮箱</td></tr>
        <tr><td style="font-family:monospace;font-size:12px">status</td><td><span class="tag tag-orange">TINYINT</span></td><td style="color:#8c8c8c">状态</td></tr>
      </tbody></table></div>
    </div>
  </div>
</div>'''

    script = drawer_js(['dt-basic', 'dt-fields'])
    html = page_wrap('数据仓库', lnav('repo', 'data_repo'), snav, body, drawer, script)
    with open(f'{OUT}/0520-数据仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-数据仓库.html')


# ── Page 10: 服务仓库 ─────────────────────────────────────────────────────────

def gen_svc_repo():
    snav = '''<div class="snav">
  <span class="snav-project">公共仓库</span>
  <div class="snav-tab">业务仓库</div>
  <div class="snav-tab">数据仓库</div>
  <div class="snav-tab active">服务仓库</div>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>'''

    body = '''<div class="main-scroll">
  <div class="toolbar">
    <div class="search-wrap">
      <svg class="search-icon" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg>
      <input class="search-input" placeholder="搜索服务名称">
    </div>
    <select class="select"><option>全部域</option><option>用户域</option><option>订单域</option><option>支付域</option></select>
    <select class="select"><option>全部状态</option><option>已发布</option><option>开发中</option></select>
  </div>
  <div class="table-wrap">
    <table class="table">
      <thead><tr>
        <th style="width:100px">编号</th><th style="width:160px">服务名称</th><th style="width:160px">标识</th>
        <th style="width:100px">所属域</th><th style="width:80px">操作数</th><th style="width:100px">状态</th>
        <th style="width:120px">更新时间</th><th style="width:100px">操作</th>
      </tr></thead>
      <tbody>
        <tr onclick="openDrawer('SVC-001 用户服务')">
          <td style="font-family:monospace;font-size:12px">SVC-001</td>
          <td style="font-weight:500">用户服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">UserService</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td style="color:#8c8c8c">5</td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('SVC-002 订单服务')">
          <td style="font-family:monospace;font-size:12px">SVC-002</td>
          <td style="font-weight:500">订单服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">OrderService</td>
          <td><span class="tag tag-purple">订单域</span></td>
          <td style="color:#8c8c8c">4</td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td class="text-gray">2026-05-12</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('SVC-003 支付服务')">
          <td style="font-family:monospace;font-size:12px">SVC-003</td>
          <td style="font-weight:500">支付服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">PaymentService</td>
          <td><span class="tag tag-green">支付域</span></td>
          <td style="color:#8c8c8c">3</td>
          <td><span class="tag tag-blue"><span class="dot dot-blue"></span>开发中</span></td>
          <td class="text-gray">2026-05-15</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('SVC-004 商品服务')">
          <td style="font-family:monospace;font-size:12px">SVC-004</td>
          <td style="font-weight:500">商品服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">ProductService</td>
          <td><span class="tag tag-orange">商品域</span></td>
          <td style="color:#8c8c8c">4</td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td class="text-gray">2026-05-14</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer('SVC-005 消息服务')">
          <td style="font-family:monospace;font-size:12px">SVC-005</td>
          <td style="font-weight:500">消息服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">MessageService</td>
          <td><span class="tag tag-cyan">消息域</span></td>
          <td style="color:#8c8c8c">2</td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td class="text-gray">2026-05-11</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
      </tbody>
    </table>
  </div>
</div>'''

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
    with open(f'{OUT}/0520-服务仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('done: 0520-服务仓库.html')


# ── Main ─────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    gen_proj_list()
    gen_func_model()
    gen_biz_orch()
    gen_svc_model()
    gen_data_model()
    gen_comp_view()
    gen_deploy_view()
    gen_biz_repo()
    gen_data_repo()
    gen_svc_repo()
    print('\nAll done!')
