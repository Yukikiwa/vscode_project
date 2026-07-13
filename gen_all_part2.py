
# ── Page 2: 功能建模 ────────────────────────────────────────────────────────

def gen_func_model():
    tree = '''<div class="panel-left">
<div class="panel-header"><span class="panel-title">功能树</span>
  <button class="btn btn-primary btn-sm">+ 新增</button>
</div>
<div style="padding:8px 0">
  <div class="tree-item active" onclick="showDetail('F1')">
    <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="3" width="12" height="9" rx="1.5"/><path d="M5 3V2M9 3V2"/></svg>
    F1 用户管理
  </div>
  <div class="tree-item indent1" onclick="showDetail('F1-1')">
    <span class="tree-arrow"></span>
    <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6" cy="4" r="2.5"/><path d="M1 11c0-2.8 2.2-5 5-5s5 2.2 5 5"/></svg>
    F1-1 用户注册
  </div>
  <div class="tree-item indent1" onclick="showDetail('F1-2')">
    <span class="tree-arrow"></span>
    <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="3" width="10" height="7" rx="1"/><path d="M4 3V2M8 3V2"/></svg>
    F1-2 用户登录
  </div>
  <div class="tree-item indent1" onclick="showDetail('F1-3')">
    <span class="tree-arrow"></span>
    <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 1l1.5 3 3.5.5-2.5 2.5.5 3.5L6 9l-3 1.5.5-3.5L1 4.5 4.5 4z"/></svg>
    F1-3 权限管理
  </div>
  <div class="tree-item" onclick="showDetail('F2')">
    <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="3" width="12" height="9" rx="1.5"/><path d="M5 3V2M9 3V2"/></svg>
    F2 订单管理
  </div>
  <div class="tree-item indent1" onclick="showDetail('F2-1')">
    <span class="tree-arrow"></span>
    <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 2h8l-1 7H3z"/><path d="M5 5v2M7 5v2"/></svg>
    F2-1 创建订单
  </div>
  <div class="tree-item indent1" onclick="showDetail('F2-2')">
    <span class="tree-arrow"></span>
    <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M4 6l1.5 1.5L8 4"/></svg>
    F2-2 订单查询
  </div>
  <div class="tree-item" onclick="showDetail('F3')">
    <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="3" width="12" height="9" rx="1.5"/><path d="M5 3V2M9 3V2"/></svg>
    F3 支付管理
  </div>
  <div class="tree-item" onclick="showDetail('F4')">
    <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="3" width="12" height="9" rx="1.5"/><path d="M5 3V2M9 3V2"/></svg>
    F4 商品管理
  </div>
</div>
</div>'''

    detail = '''<div class="panel-right" id="detailPanel">
<div class="panel-header"><span class="panel-title" id="detailTitle">F1 用户管理</span></div>
<div class="tabs">
  <div class="tab active" onclick="switchTab(this,'tab-basic')">基本信息</div>
  <div class="tab" onclick="switchTab(this,'tab-chain')">业务链路</div>
  <div class="tab" onclick="switchTab(this,'tab-svc')">关联服务</div>
</div>
<div id="tab-basic" class="slide-panel-body" style="display:block">
  <div class="form-row"><div class="form-item"><div class="form-label">功能编号</div><div style="font-size:13px;color:#1d2129;padding:6px 0">F1</div></div></div>
  <div class="form-row"><div class="form-item"><div class="form-label">功能名称</div><div style="font-size:13px;color:#1d2129;padding:6px 0">用户管理</div></div></div>
  <div class="form-row"><div class="form-item"><div class="form-label">功能描述</div><div style="font-size:13px;color:#8c8c8c;padding:6px 0;line-height:1.6">负责系统用户的注册、登录、权限分配等核心功能，支持多角色权限体系。</div></div></div>
  <div class="form-row"><div class="form-item"><div class="form-label">优先级</div><span class="tag tag-red">P0</span></div></div>
  <div class="form-row"><div class="form-item"><div class="form-label">完成进度</div>
    <div style="margin-top:6px">
      <div style="height:6px;background:#f0f0f0;border-radius:3px;overflow:hidden"><div style="width:65%;height:100%;background:#1677ff;border-radius:3px"></div></div>
      <div style="font-size:12px;color:#8c8c8c;margin-top:4px">65%</div>
    </div>
  </div></div>
</div>
<div id="tab-chain" class="slide-panel-body" style="display:none">
  <div style="font-size:13px;color:#8c8c8c;margin-bottom:12px">关联业务链路</div>
  <div style="background:#f5f5f5;border-radius:4px;padding:12px;font-size:13px">
    <div style="display:flex;align-items:center;gap:8px;margin-bottom:8px">
      <span class="tag tag-blue">BC-001</span><span>用户注册流程</span>
    </div>
    <div style="display:flex;align-items:center;gap:8px">
      <span class="tag tag-blue">BC-002</span><span>用户登录流程</span>
    </div>
  </div>
</div>
<div id="tab-svc" class="slide-panel-body" style="display:none">
  <div style="font-size:13px;color:#8c8c8c;margin-bottom:12px">关联服务操作</div>
  <div class="table-wrap">
    <table class="table">
      <thead><tr><th>服务名称</th><th>操作</th><th>类型</th></tr></thead>
      <tbody>
        <tr><td>用户服务</td><td>createUser</td><td><span class="tag tag-blue">写</span></td></tr>
        <tr><td>用户服务</td><td>getUserById</td><td><span class="tag tag-green">读</span></td></tr>
        <tr><td>权限服务</td><td>assignRole</td><td><span class="tag tag-blue">写</span></td></tr>
      </tbody>
    </table>
  </div>
</div>
</div>'''

    mid = '''<div class="panel-mid">
<div class="panel-header">
  <span class="panel-title">功能列表</span>
  <div style="display:flex;gap:8px">
    <input class="search-input" placeholder="搜索功能" style="width:160px">
    <select class="select"><option>全部优先级</option><option>P0</option><option>P1</option><option>P2</option></select>
  </div>
</div>
<div style="flex:1;overflow-y:auto">
<div class="table-wrap" style="border:none;border-radius:0">
  <table class="table">
    <thead><tr>
      <th style="width:100px">编号</th>
      <th>功能名称</th>
      <th style="width:80px">优先级</th>
      <th style="width:100px">状态</th>
      <th style="width:120px">进度</th>
      <th style="width:100px">操作</th>
    </tr></thead>
    <tbody>
      <tr class="active-row" onclick="showDetail('F1')"><td>F1</td><td>用户管理</td><td><span class="tag tag-red">P0</span></td><td><span class="tag tag-blue">进行中</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:65%;height:100%;background:#1677ff;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
      <tr onclick="showDetail('F1-1')"><td>F1-1</td><td>用户注册</td><td><span class="tag tag-red">P0</span></td><td><span class="tag tag-green">已完成</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:100%;height:100%;background:#52c41a;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
      <tr onclick="showDetail('F1-2')"><td>F1-2</td><td>用户登录</td><td><span class="tag tag-red">P0</span></td><td><span class="tag tag-green">已完成</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:100%;height:100%;background:#52c41a;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
      <tr onclick="showDetail('F1-3')"><td>F1-3</td><td>权限管理</td><td><span class="tag tag-orange">P1</span></td><td><span class="tag tag-blue">进行中</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:40%;height:100%;background:#1677ff;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
      <tr onclick="showDetail('F2')"><td>F2</td><td>订单管理</td><td><span class="tag tag-red">P0</span></td><td><span class="tag tag-blue">进行中</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:50%;height:100%;background:#1677ff;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
      <tr onclick="showDetail('F2-1')"><td>F2-1</td><td>创建订单</td><td><span class="tag tag-red">P0</span></td><td><span class="tag tag-blue">进行中</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:70%;height:100%;background:#1677ff;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
      <tr onclick="showDetail('F2-2')"><td>F2-2</td><td>订单查询</td><td><span class="tag tag-orange">P1</span></td><td><span class="tag tag-gray">规划中</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:0%;height:100%;background:#1677ff;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
      <tr onclick="showDetail('F3')"><td>F3</td><td>支付管理</td><td><span class="tag tag-red">P0</span></td><td><span class="tag tag-gray">规划中</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:10%;height:100%;background:#1677ff;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
      <tr onclick="showDetail('F4')"><td>F4</td><td>商品管理</td><td><span class="tag tag-orange">P1</span></td><td><span class="tag tag-gray">规划中</span></td><td><div style="height:4px;background:#f0f0f0;border-radius:2px"><div style="width:5%;height:100%;background:#1677ff;border-radius:2px"></div></div></td><td><button class="btn-link">编辑</button></td></tr>
    </tbody>
  </table>
</div>
</div>
</div>'''

    content = f'<div class="three-panel">{tree}{mid}{detail}</div>'
    script = '''
function showDetail(id){document.getElementById('detailTitle').textContent=id;}
function switchTab(el,id){
  el.closest('.tabs').querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));
  el.classList.add('active');
  ['tab-basic','tab-chain','tab-svc'].forEach(t=>{
    var el2=document.getElementById(t);
    if(el2) el2.style.display=t===id?'block':'none';
  });
}
'''
    from gen_all import page_wrap, topbar, sidebar_design, OUT
    html = page_wrap('功能建模', topbar('proj'), sidebar_design('func'), content, '', script)
    with open(f'{OUT}/0520-设计空间-功能建模.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('✓ 0520-设计空间-功能建模.html')
