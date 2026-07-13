# gen_repos.py - appends repo pages + main block to gen_all.py
OUT_FILE = 'd:/vscode_project/gen_all.py'

REPOS = '''

# ── Page 8: 业务仓库 ─────────────────────────────────────────────────────────

def gen_biz_repo():
    snav = \'\'\'<div class="snav">
  <span style="font-size:13px;font-weight:600;color:#1d2129;padding:0 4px">业务仓库</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>\'\'\'

    body = \'\'\'<div class="main-scroll">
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
        <tr onclick="openDrawer(\'BC-001 用户注册流程\')">
          <td style="font-family:monospace;font-size:12px">BC-001</td>
          <td style="font-weight:500">用户注册流程</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td style="color:#8c8c8c">手机号/邮箱注册，含验证码校验</td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'BC-002 用户登录流程\')">
          <td style="font-family:monospace;font-size:12px">BC-002</td>
          <td style="font-weight:500">用户登录流程</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td style="color:#8c8c8c">密码/验证码双因素登录</td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'BC-003 下单流程\')">
          <td style="font-family:monospace;font-size:12px">BC-003</td>
          <td style="font-weight:500">下单流程</td>
          <td><span class="tag tag-purple">订单域</span></td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td style="color:#8c8c8c">选品、加购、结算、创建订单</td>
          <td class="text-gray">2026-05-12</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'BC-004 支付流程\')">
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
</div>\'\'\'

    drawer = \'\'\'<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">BC-001 用户注册流程</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,\'dt-basic\')">基本信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-steps\')">步骤</div>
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
</div>\'\'\'

    script = drawer_js([\'dt-basic\', \'dt-steps\'])
    html = page_wrap(\'业务仓库\', lnav(\'repo\', \'biz_repo\'), snav, body, drawer, script)
    with open(f\'{OUT}/0520-业务仓库.html\', \'w\', encoding=\'utf-8\') as f:
        f.write(html)
    print(\'done: 0520-业务仓库.html\')


# ── Page 9: 数据仓库 ─────────────────────────────────────────────────────────

def gen_data_repo():
    snav = \'\'\'<div class="snav">
  <span style="font-size:13px;font-weight:600;color:#1d2129;padding:0 4px">数据仓库</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>\'\'\'

    body = \'\'\'<div class="main-scroll">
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
        <tr onclick="openDrawer(\'User 实体\')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">User</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td style="color:#8c8c8c">8</td>
          <td style="color:#8c8c8c">用户基础信息表</td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'UserProfile 实体\')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">UserProfile</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td style="color:#8c8c8c">12</td>
          <td style="color:#8c8c8c">用户扩展信息表</td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'Order 实体\')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">Order</td>
          <td><span class="tag tag-purple">订单域</span></td>
          <td style="color:#8c8c8c">15</td>
          <td style="color:#8c8c8c">订单主表</td>
          <td class="text-gray">2026-05-12</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'OrderItem 实体\')">
          <td style="font-family:monospace;font-size:12px;font-weight:500">OrderItem</td>
          <td><span class="tag tag-purple">订单域</span></td>
          <td style="color:#8c8c8c">10</td>
          <td style="color:#8c8c8c">订单明细表</td>
          <td class="text-gray">2026-05-12</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'Payment 实体\')">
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
</div>\'\'\'

    drawer = \'\'\'<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">User 实体</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,\'dt-basic\')">实体信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-fields\')">字段列表</div>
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
</div>\'\'\'

    script = drawer_js([\'dt-basic\', \'dt-fields\'])
    html = page_wrap(\'数据仓库\', lnav(\'repo\', \'data_repo\'), snav, body, drawer, script)
    with open(f\'{OUT}/0520-数据仓库.html\', \'w\', encoding=\'utf-8\') as f:
        f.write(html)
    print(\'done: 0520-数据仓库.html\')


# ── Page 10: 服务仓库 ─────────────────────────────────────────────────────────

def gen_svc_repo():
    snav = \'\'\'<div class="snav">
  <span style="font-size:13px;font-weight:600;color:#1d2129;padding:0 4px">服务仓库</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增</button>
  </div>
</div>\'\'\'

    body = \'\'\'<div class="main-scroll">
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
        <tr onclick="openDrawer(\'SVC-001 用户服务\')">
          <td style="font-family:monospace;font-size:12px">SVC-001</td>
          <td style="font-weight:500">用户服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">UserService</td>
          <td><span class="tag tag-blue">用户域</span></td>
          <td style="color:#8c8c8c">5</td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td class="text-gray">2026-05-10</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'SVC-002 订单服务\')">
          <td style="font-family:monospace;font-size:12px">SVC-002</td>
          <td style="font-weight:500">订单服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">OrderService</td>
          <td><span class="tag tag-purple">订单域</span></td>
          <td style="color:#8c8c8c">4</td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td class="text-gray">2026-05-12</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'SVC-003 支付服务\')">
          <td style="font-family:monospace;font-size:12px">SVC-003</td>
          <td style="font-weight:500">支付服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">PaymentService</td>
          <td><span class="tag tag-green">支付域</span></td>
          <td style="color:#8c8c8c">3</td>
          <td><span class="tag tag-blue"><span class="dot dot-blue"></span>开发中</span></td>
          <td class="text-gray">2026-05-15</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'SVC-004 商品服务\')">
          <td style="font-family:monospace;font-size:12px">SVC-004</td>
          <td style="font-weight:500">商品服务</td>
          <td style="font-family:monospace;font-size:12px;color:#8c8c8c">ProductService</td>
          <td><span class="tag tag-orange">商品域</span></td>
          <td style="color:#8c8c8c">4</td>
          <td><span class="tag tag-green"><span class="dot dot-green"></span>已发布</span></td>
          <td class="text-gray">2026-05-14</td>
          <td><button class="btn btn-default btn-sm">查看</button></td>
        </tr>
        <tr onclick="openDrawer(\'SVC-005 消息服务\')">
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
</div>\'\'\'

    drawer = \'\'\'<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">SVC-001 用户服务</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,\'dt-basic\')">服务信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-ops\')">操作列表</div>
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
</div>\'\'\'

    script = drawer_js([\'dt-basic\', \'dt-ops\'])
    html = page_wrap(\'服务仓库\', lnav(\'repo\', \'svc_repo\'), snav, body, drawer, script)
    with open(f\'{OUT}/0520-服务仓库.html\', \'w\', encoding=\'utf-8\') as f:
        f.write(html)
    print(\'done: 0520-服务仓库.html\')


# ── Main ─────────────────────────────────────────────────────────────────────

if __name__ == \'__main__\':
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
    print(\'\\nAll done!\')
'''

with open(OUT_FILE, 'a', encoding='utf-8') as f:
    f.write(REPOS)
print('appended repo pages and main block')
