
# ── Page 1: 项目列表 ────────────────────────────────────────────────────────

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
    status_map = {'进行中':'tag-blue','已完成':'tag-green','规划中':'tag-orange','暂停':'tag-gray'}
    dot_map = {'进行中':'dot-blue','已完成':'dot-green','规划中':'dot-orange','暂停':'dot-gray'}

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
  <span style="font-size:14px;font-weight:600;color:#1d2129;padding:0 4px">我的项目</span>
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


# ── Page 2: 功能视图 (canvas with tree + nodes) ─────────────────────────────

def gen_func_model():
    snav = '''<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">功能视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="#fff" stroke-width="2"><path d="M6 1v10M1 6h10"/></svg>新增功能
    </button>
  </div>
</div>'''

    # Tree nodes for left panel inside canvas
    tree = '''<div style="width:220px;background:#fff;border-right:1px solid #f0f0f0;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto">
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
