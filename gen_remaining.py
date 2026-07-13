# remaining page generators - appends to gen_all.py
OUT_FILE = 'd:/vscode_project/gen_all.py'

BIZ_ORCH = '''

# ── Page 3: 业务视图 ─────────────────────────────────────────────────────────

def gen_biz_orch():
    snav = \'\'\'<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">业务视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增链路</button>
  </div>
</div>\'\'\'

    tree = \'\'\'<div style="width:220px;background:#fff;border-right:1px solid #f0f0f0;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto">
  <div style="padding:10px 12px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:13px;font-weight:600">链路树</span>
    <button class="btn-link" style="font-size:12px">+ 新增</button>
  </div>
  <div style="padding:4px 0">
    <div class="tree-node l1 active" onclick="selectNode(\'BC-001\',\'用户注册流程\')">
      <span class="tree-arrow"></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 6h9M2 3h9M2 9h6"/></svg>
      <span>BC-001 用户注册流程</span>
    </div>
    <div class="tree-node l1" onclick="selectNode(\'BC-002\',\'用户登录流程\')">
      <span class="tree-arrow"></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 6h9M2 3h9M2 9h6"/></svg>
      <span>BC-002 用户登录流程</span>
    </div>
    <div class="tree-node l1" onclick="selectNode(\'BC-003\',\'下单流程\')">
      <span class="tree-arrow"></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 6h9M2 3h9M2 9h6"/></svg>
      <span>BC-003 下单流程</span>
    </div>
    <div class="tree-node l1" onclick="selectNode(\'BC-004\',\'支付流程\')">
      <span class="tree-arrow"></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 6h9M2 3h9M2 9h6"/></svg>
      <span>BC-004 支付流程</span>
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
  <div class="cnode" style="left:40px;top:30px;width:80px;height:50px;border:1.5px solid #1677ff" onclick="openDrawer(\'开始\')">
    <div class="cnode-title" style="color:#1677ff;font-size:11px">开始</div>
  </div>
  <div class="cnode" style="left:240px;top:30px;width:80px;height:50px;border:1.5px solid #1677ff" onclick="openDrawer(\'填写信息\')">
    <div class="cnode-title" style="color:#1677ff;font-size:11px">填写信息</div>
  </div>
  <div class="cnode" style="left:440px;top:30px;width:80px;height:50px;border:1.5px solid #1677ff" onclick="openDrawer(\'提交注册\')">
    <div class="cnode-title" style="color:#1677ff;font-size:11px">提交注册</div>
  </div>
  <div class="cnode" style="left:640px;top:30px;width:80px;height:50px;border:1.5px solid #1677ff" onclick="openDrawer(\'注册成功\')">
    <div class="cnode-title" style="color:#1677ff;font-size:11px">注册成功</div>
  </div>
  <div class="cnode" style="left:840px;top:30px;width:80px;height:50px;border:1.5px solid #52c41a" onclick="openDrawer(\'结束\')">
    <div class="cnode-title" style="color:#52c41a;font-size:11px">结束</div>
  </div>
  <div class="cnode" style="left:440px;top:150px;width:80px;height:50px;border:1.5px solid #722ed1" onclick="openDrawer(\'验证码校验\')">
    <div class="cnode-title" style="color:#722ed1;font-size:11px">验证码校验</div>
  </div>
  <div class="cnode" style="left:640px;top:150px;width:80px;height:50px;border:1.5px solid #722ed1" onclick="openDrawer(\'创建用户\')">
    <div class="cnode-title" style="color:#722ed1;font-size:11px">创建用户</div>
  </div>
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{tree}{canvas}</div>\'

    drawer = \'\'\'<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">BC-001 用户注册流程</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,\'dt-basic\')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-steps\')">步骤详情</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-func\')">关联功能</div>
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
</div>\'\'\'

    script = drawer_js([\'dt-basic\', \'dt-steps\', \'dt-func\']) + "\\nfunction selectNode(id,name){openDrawer(id+\' \'+name);}"
    html = page_wrap(\'业务视图\', lnav(\'design\', \'biz\'), snav, body, drawer, script)
    with open(f\'{OUT}/0520-设计空间-业务编排.html\', \'w\', encoding=\'utf-8\') as f:
        f.write(html)
    print(\'done: 0520-设计空间-业务编排.html\')
'''

with open(OUT_FILE, 'a', encoding='utf-8') as f:
    f.write(BIZ_ORCH)
print('appended gen_biz_orch')
