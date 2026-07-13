# gen_views.py - appends gen_comp_view and gen_deploy_view to gen_all.py
OUT_FILE = 'd:/vscode_project/gen_all.py'

COMP_VIEW = '''

# ── Page 6: 综合视图 ─────────────────────────────────────────────────────────

def gen_comp_view():
    snav = \'\'\'<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">综合视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
  </div>
</div>\'\'\'

    canvas = \'\'\'<div class="canvas-area" style="position:relative;overflow:auto">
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
  <div style="position:absolute;left:20px;top:20px;border:1.5px solid #1677ff;border-radius:10px;padding:16px;background:rgba(230,244,255,.15);width:190px" onclick="openDrawer(\'用户域\')">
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
  <div style="position:absolute;left:20px;top:180px;border:1.5px solid #722ed1;border-radius:10px;padding:16px;background:rgba(249,240,255,.15);width:190px" onclick="openDrawer(\'订单域\')">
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
  <div style="position:absolute;left:20px;top:340px;border:1.5px solid #52c41a;border-radius:10px;padding:16px;background:rgba(246,255,237,.15);width:190px" onclick="openDrawer(\'支付域\')">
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
  <div style="position:absolute;left:350px;top:20px;border:1.5px solid #fa8c16;border-radius:10px;padding:16px;background:rgba(255,247,230,.15);width:190px" onclick="openDrawer(\'商品域\')">
    <div style="font-size:11px;font-weight:600;color:#fa8c16;margin-bottom:10px;display:flex;align-items:center;gap:6px">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fa8c16" stroke-width="1.5"><path d="M2 2h8l-1 7H3L2 2z"/><path d="M4 2V1M8 2V1"/></svg>商品域
    </div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#fff7e6;border-radius:4px;padding:6px 8px;font-size:11px;color:#fa8c16">F4 商品管理</div>
      <div style="background:#fff7e6;border-radius:4px;padding:6px 8px;font-size:11px;color:#fa8c16">SVC-004 商品服务</div>
    </div>
  </div>
  <!-- 消息域 -->
  <div style="position:absolute;left:350px;top:180px;border:1.5px solid #13c2c2;border-radius:10px;padding:16px;background:rgba(230,255,251,.15);width:190px" onclick="openDrawer(\'消息域\')">
    <div style="font-size:11px;font-weight:600;color:#13c2c2;margin-bottom:10px;display:flex;align-items:center;gap:6px">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#13c2c2" stroke-width="1.5"><path d="M1 2h10v7H1z"/><path d="M1 2l5 4 5-4"/></svg>消息域
    </div>
    <div style="display:flex;flex-direction:column;gap:6px">
      <div style="background:#e6fffb;border-radius:4px;padding:6px 8px;font-size:11px;color:#13c2c2">SVC-005 消息服务</div>
    </div>
  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{canvas}</div>\'

    drawer = \'\'\'<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">用户域</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,\'dt-basic\')">域信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-items\')">包含内容</div>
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
</div>\'\'\'

    script = drawer_js([\'dt-basic\', \'dt-items\'])
    html = page_wrap(\'综合视图\', lnav(\'design\', \'comp\'), snav, body, drawer, script)
    with open(f\'{OUT}/0520-设计空间-综合视图.html\', \'w\', encoding=\'utf-8\') as f:
        f.write(html)
    print(\'done: 0520-设计空间-综合视图.html\')
'''

DEPLOY_VIEW = '''

# ── Page 7: 组件视图 ─────────────────────────────────────────────────────────

def gen_deploy_view():
    snav = \'\'\'<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">组件视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增组件</button>
  </div>
</div>\'\'\'

    canvas = \'\'\'<div class="canvas-area" style="position:relative;overflow:auto">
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
  <div style="position:absolute;left:20px;top:20px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'Web前端\')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">前端</div>
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">Web前端</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">React 18</div>
    <div style="margin-top:6px"><span class="tag tag-blue" style="font-size:10px">SPA</span></div>
  </div>
  <div style="position:absolute;left:20px;top:160px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'移动端\')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">前端</div>
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">移动端</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">React Native</div>
    <div style="margin-top:6px"><span class="tag tag-blue" style="font-size:10px">App</span></div>
  </div>
  <div style="position:absolute;left:20px;top:300px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'管理后台\')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">前端</div>
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">管理后台</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Vue 3</div>
    <div style="margin-top:6px"><span class="tag tag-blue" style="font-size:10px">SPA</span></div>
  </div>
  <!-- 网关层 -->
  <div style="position:absolute;left:270px;top:20px;border:1.5px solid #722ed1;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'API网关\')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">网关</div>
    <div style="font-size:12px;font-weight:600;color:#722ed1;margin-bottom:8px">API网关</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Nginx</div>
    <div style="margin-top:6px"><span class="tag tag-purple" style="font-size:10px">Gateway</span></div>
  </div>
  <div style="position:absolute;left:270px;top:160px;border:1.5px solid #722ed1;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'认证中心\')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">网关</div>
    <div style="font-size:12px;font-weight:600;color:#722ed1;margin-bottom:8px">认证中心</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">OAuth2</div>
    <div style="margin-top:6px"><span class="tag tag-purple" style="font-size:10px">Auth</span></div>
  </div>
  <!-- 服务层 -->
  <div style="position:absolute;left:530px;top:20px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'用户服务\')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">用户服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Spring Boot</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">Microservice</span></div>
  </div>
  <div style="position:absolute;left:530px;top:160px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'订单服务\')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">订单服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Spring Boot</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">Microservice</span></div>
  </div>
  <div style="position:absolute;left:530px;top:300px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'支付服务\')">
    <div style="font-size:11px;color:#8c8c8c;margin-bottom:4px">服务</div>
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">支付服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">Spring Boot</div>
    <div style="margin-top:6px"><span class="tag tag-green" style="font-size:10px">Microservice</span></div>
  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{canvas}</div>\'

    drawer = \'\'\'<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">Web前端</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,\'dt-basic\')">组件信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-dep\')">依赖关系</div>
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
</div>\'\'\'

    script = drawer_js([\'dt-basic\', \'dt-dep\'])
    html = page_wrap(\'组件视图\', lnav(\'design\', \'deploy\'), snav, body, drawer, script)
    with open(f\'{OUT}/0520-设计空间-组件视图.html\', \'w\', encoding=\'utf-8\') as f:
        f.write(html)
    print(\'done: 0520-设计空间-组件视图.html\')
'''

with open(OUT_FILE, 'a', encoding='utf-8') as f:
    f.write(COMP_VIEW)
    f.write(DEPLOY_VIEW)
print('appended gen_comp_view and gen_deploy_view')
