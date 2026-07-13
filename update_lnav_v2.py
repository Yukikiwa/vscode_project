# Update lnav to match the screenshot: white background, icon+text, only 项目设计 and 公共仓库
with open('d:/vscode_project/gen_all.py', 'r', encoding='utf-8') as f:
    src = f.read()

# 1. Replace lnav CSS
old_css = '''/* ── left sidebar (narrow dark icon-only) ── */
.lnav{width:56px;background:#1a1d24;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto;z-index:20;align-items:center;padding:12px 0;gap:4px}
.lnav-logo{width:32px;height:32px;background:linear-gradient(135deg,#0d466f,#1677ff);border-radius:6px;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-bottom:12px}
.lnav-item{width:40px;height:40px;display:flex;align-items:center;justify-content:center;border-radius:6px;color:#8b8f99;cursor:pointer;transition:all .15s;position:relative}
.lnav-item:hover{color:#fff;background:rgba(255,255,255,.08)}
.lnav-item.active{color:#fff;background:rgba(255,255,255,.08)}
.lnav-item.active::before{content:'';position:absolute;left:-12px;top:50%;transform:translateY(-50%);width:3px;height:20px;background:#1677ff;border-radius:0 2px 2px 0}
.lnav-item svg{opacity:.7}
.lnav-item:hover svg,.lnav-item.active svg{opacity:1}
.lnav-divider{width:24px;height:1px;background:rgba(255,255,255,.1);margin:4px 0}'''

new_css = '''/* ── left sidebar (white icon+text) ── */
.lnav{width:180px;background:#fff;border-right:1px solid #e5e6eb;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto;z-index:20}
.lnav-logo{height:56px;display:flex;align-items:center;justify-content:center;border-bottom:1px solid #f0f0f0;flex-shrink:0}
.lnav-logo svg{width:28px;height:28px}
.lnav-section{padding:8px 0}
.lnav-item{display:flex;align-items:center;gap:10px;padding:0 16px;height:40px;font-size:14px;color:#4e5969;cursor:pointer;transition:all .15s;margin:0 12px;border-radius:6px}
.lnav-item:hover{background:#f5f5f5;color:#1d2129}
.lnav-item.active{background:#e6f4ff;color:#1677ff;font-weight:500}
.lnav-item svg{flex-shrink:0;opacity:.7}
.lnav-item.active svg{opacity:1}
.lnav-divider{height:1px;background:#f0f0f0;margin:8px 16px}'''

src = src.replace(old_css, new_css)

# 2. Replace lnav() function
old_func = '''def lnav(active_section, active_item=None):
    """Left navigation sidebar (narrow dark icon-only)."""
    # Icons only, no labels
    proj_items = [
        ('0520-项目设计-项目列表.html', 'proj_list', 'grid'),
    ]
    design_items = [
        ('0520-设计空间-功能建模.html', 'func', 'func'),
        ('0520-设计空间-业务编排.html', 'biz', 'biz'),
        ('0520-设计空间-服务建模.html', 'svc', 'svc'),
        ('0520-设计空间-数据建模.html', 'data', 'data'),
        ('0520-设计空间-综合视图.html', 'comp', 'comp'),
        ('0520-设计空间-部署视图.html', 'deploy', 'deploy'),
    ]
    repo_items = [
        ('0520-公共仓库-业务仓库.html', 'repo_biz', 'repo_biz'),
        ('0520-公共仓库-数据仓库.html', 'repo_data', 'repo_data'),
        ('0520-公共仓库-服务仓库.html', 'repo_svc', 'repo_svc'),
    ]

    h = '<div class="lnav">'
    h += '<div class="lnav-logo"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="2"><path d="M4 4h6v6H4z"/><path d="M2 2h4v4H2z"/><path d="M10 10h4v4h-4z"/></svg></div>'

    # Project section
    for href, key, icon in proj_items:
        cls = 'lnav-item active' if key == active_item else 'lnav-item'
        h += f'<a href="{href}" class="{cls}" title="项目">{ICONS[icon]}</a>'

    h += '<div class="lnav-divider"></div>'

    # Design space section
    if active_section == 'design':
        for href, key, icon in design_items:
            cls = 'lnav-item active' if key == active_item else 'lnav-item'
            h += f'<a href="{href}" class="{cls}" title="{key}">{ICONS[icon]}</a>'
        h += '<div class="lnav-divider"></div>'

    # Repo section
    for href, key, icon in repo_items:
        cls = 'lnav-item active' if key == active_item else 'lnav-item'
        h += f'<a href="{href}" class="{cls}" title="{key}">{ICONS[icon]}</a>'

    h += '</div>'
    return h'''

new_func = '''def lnav(active_section, active_item=None):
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
    return h'''

src = src.replace(old_func, new_func)

with open('d:/vscode_project/gen_all.py', 'w', encoding='utf-8') as f:
    f.write(src)

print('lnav updated')
