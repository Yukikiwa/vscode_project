# gen_rest.py - appends remaining functions to gen_all.py
OUT_FILE = 'd:/vscode_project/gen_all.py'

SVC_MODEL = '''

# ── Page 4: 服务视图 ─────────────────────────────────────────────────────────

def gen_svc_model():
    snav = \'\'\'<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">服务视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增服务</button>
  </div>
</div>\'\'\'

    tree = \'\'\'<div style="width:220px;background:#fff;border-right:1px solid #f0f0f0;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto">
  <div style="padding:10px 12px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:13px;font-weight:600">服务树</span>
    <button class="btn-link" style="font-size:12px">+ 新增</button>
  </div>
  <div style="padding:4px 0">
    <div class="tree-node l1 active" onclick="selectNode(\'SVC-001\',\'用户服务\')">
      <span class="tree-arrow open"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="6.5" r="2"/><circle cx="9" cy="3" r="2"/><circle cx="9" cy="10" r="2"/><path d="M6 6.5h1M6 5.5l1-2M6 7.5l1 2"/></svg>
      <span>用户服务</span>
    </div>
    <div class="tree-node l2" onclick="selectNode(\'op-1\',\'createUser\')">
      <span class="tree-arrow"></span>
      <svg width="11" height="11" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 5.5h7M5.5 2v7"/></svg>
      <span>createUser</span>
    </div>
    <div class="tree-node l2" onclick="selectNode(\'op-2\',\'getUserById\')">
      <span class="tree-arrow"></span>
      <svg width="11" height="11" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="5.5" cy="5.5" r="3"/></svg>
      <span>getUserById</span>
    </div>
    <div class="tree-node l1" onclick="selectNode(\'SVC-002\',\'订单服务\')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="6.5" r="2"/><circle cx="9" cy="3" r="2"/><circle cx="9" cy="10" r="2"/><path d="M6 6.5h1M6 5.5l1-2M6 7.5l1 2"/></svg>
      <span>订单服务</span>
    </div>
    <div class="tree-node l1" onclick="selectNode(\'SVC-003\',\'支付服务\')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="6.5" r="2"/><circle cx="9" cy="3" r="2"/><circle cx="9" cy="10" r="2"/><path d="M6 6.5h1M6 5.5l1-2M6 7.5l1 2"/></svg>
      <span>支付服务</span>
    </div>
    <div class="tree-node l1" onclick="selectNode(\'SVC-004\',\'商品服务\')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="4" cy="6.5" r="2"/><circle cx="9" cy="3" r="2"/><circle cx="9" cy="10" r="2"/><path d="M6 6.5h1M6 5.5l1-2M6 7.5l1 2"/></svg>
      <span>商品服务</span>
    </div>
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
    <line x1="170" y1="80" x2="280" y2="80" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="170" y1="200" x2="280" y2="200" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="170" y1="320" x2="280" y2="320" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="170" y1="440" x2="280" y2="440" stroke="#1677ff" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
    <line x1="450" y1="80" x2="560" y2="80" stroke="#722ed1" stroke-width="1.5" marker-end="url(#ah)" stroke-dasharray="5,3"/>
  </svg>
  <!-- SVC-001 用户服务 -->
  <div style="position:absolute;left:30px;top:50px;border:1.5px solid #1677ff;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'SVC-001 用户服务\')">
    <div style="font-size:12px;font-weight:600;color:#1677ff;margin-bottom:8px">用户服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">UserService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#e6f4ff;color:#1677ff;padding:2px 6px;border-radius:3px">createUser</div>
      <div style="font-size:11px;background:#e6f4ff;color:#1677ff;padding:2px 6px;border-radius:3px">getUserById</div>
      <div style="font-size:11px;background:#e6f4ff;color:#1677ff;padding:2px 6px;border-radius:3px">updateUser</div>
    </div>
  </div>
  <!-- SVC-002 订单服务 -->
  <div style="position:absolute;left:30px;top:170px;border:1.5px solid #722ed1;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'SVC-002 订单服务\')">
    <div style="font-size:12px;font-weight:600;color:#722ed1;margin-bottom:8px">订单服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">OrderService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#f9f0ff;color:#722ed1;padding:2px 6px;border-radius:3px">createOrder</div>
      <div style="font-size:11px;background:#f9f0ff;color:#722ed1;padding:2px 6px;border-radius:3px">queryOrder</div>
      <div style="font-size:11px;background:#f9f0ff;color:#722ed1;padding:2px 6px;border-radius:3px">cancelOrder</div>
    </div>
  </div>
  <!-- SVC-003 支付服务 -->
  <div style="position:absolute;left:30px;top:290px;border:1.5px solid #52c41a;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'SVC-003 支付服务\')">
    <div style="font-size:12px;font-weight:600;color:#52c41a;margin-bottom:8px">支付服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">PaymentService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#f6ffed;color:#52c41a;padding:2px 6px;border-radius:3px">initPay</div>
      <div style="font-size:11px;background:#f6ffed;color:#52c41a;padding:2px 6px;border-radius:3px">callback</div>
    </div>
  </div>
  <!-- SVC-004 商品服务 -->
  <div style="position:absolute;left:30px;top:410px;border:1.5px solid #fa8c16;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'SVC-004 商品服务\')">
    <div style="font-size:12px;font-weight:600;color:#fa8c16;margin-bottom:8px">商品服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">ProductService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#fff7e6;color:#fa8c16;padding:2px 6px;border-radius:3px">getProduct</div>
      <div style="font-size:11px;background:#fff7e6;color:#fa8c16;padding:2px 6px;border-radius:3px">listProducts</div>
    </div>
  </div>
  <!-- 消息服务 -->
  <div style="position:absolute;left:290px;top:50px;border:1.5px solid #13c2c2;border-radius:8px;padding:14px;background:#fff;width:130px" onclick="openDrawer(\'SVC-005 消息服务\')">
    <div style="font-size:12px;font-weight:600;color:#13c2c2;margin-bottom:8px">消息服务</div>
    <div style="font-size:11px;color:#8c8c8c;font-family:monospace">MessageService</div>
    <div style="margin-top:8px;display:flex;flex-direction:column;gap:4px">
      <div style="font-size:11px;background:#e6fffb;color:#13c2c2;padding:2px 6px;border-radius:3px">sendSms</div>
      <div style="font-size:11px;background:#e6fffb;color:#13c2c2;padding:2px 6px;border-radius:3px">sendEmail</div>
    </div>
  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>\'

    drawer = \'\'\'<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">SVC-001 用户服务</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,\'dt-basic\')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-ops\')">操作列表</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-dep\')">依赖关系</div>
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
</div>\'\'\'

    script = drawer_js([\'dt-basic\', \'dt-ops\', \'dt-dep\']) + "\\nfunction selectNode(id,name){openDrawer(id+\' \'+name);}"
    html = page_wrap(\'服务视图\', lnav(\'design\', \'svc\'), snav, body, drawer, script)
    with open(f\'{OUT}/0520-设计空间-服务建模.html\', \'w\', encoding=\'utf-8\') as f:
        f.write(html)
    print(\'done: 0520-设计空间-服务建模.html\')
'''

with open(OUT_FILE, 'a', encoding='utf-8') as f:
    f.write(SVC_MODEL)
print('appended gen_svc_model')
