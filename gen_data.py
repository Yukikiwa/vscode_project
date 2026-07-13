# gen_data.py - appends gen_data_model to gen_all.py
OUT_FILE = 'd:/vscode_project/gen_all.py'

DATA_MODEL = '''

# ── Page 5: 数据视图 (TABLE layout) ──────────────────────────────────────────

def gen_data_model():
    snav = \'\'\'<div class="snav">
  <span style="font-size:13px;color:#8c8c8c">电商平台</span>
  <span style="color:#d9d9d9;margin:0 8px">/</span>
  <span style="font-size:13px;font-weight:600">数据视图</span>
  <div class="snav-right">
    <button class="btn btn-default btn-sm">导出</button>
    <button class="btn btn-primary btn-sm">+ 新增实体</button>
  </div>
</div>\'\'\'

    tree = \'\'\'<div style="width:220px;background:#fff;border-right:1px solid #f0f0f0;display:flex;flex-direction:column;flex-shrink:0;overflow-y:auto">
  <div style="padding:10px 12px;border-bottom:1px solid #f0f0f0;display:flex;align-items:center;justify-content:space-between">
    <span style="font-size:13px;font-weight:600">实体树</span>
    <button class="btn-link" style="font-size:12px">+ 新增</button>
  </div>
  <div style="padding:4px 0">
    <div class="tree-node l1 active" onclick="selectEntity(\'用户域\')">
      <span class="tree-arrow open"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>用户域</span>
    </div>
    <div class="tree-node l2 active" onclick="selectEntity(\'User\')">
      <span class="tree-arrow"></span>
      <svg width="11" height="11" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="1" width="9" height="9" rx="1"/><path d="M1 4h9"/></svg>
      <span>User</span>
    </div>
    <div class="tree-node l2" onclick="selectEntity(\'UserProfile\')">
      <span class="tree-arrow"></span>
      <svg width="11" height="11" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="1" width="9" height="9" rx="1"/><path d="M1 4h9"/></svg>
      <span>UserProfile</span>
    </div>
    <div class="tree-node l1" onclick="selectEntity(\'订单域\')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>订单域</span>
    </div>
    <div class="tree-node l1" onclick="selectEntity(\'支付域\')">
      <span class="tree-arrow"><svg width="10" height="10" viewBox="0 0 10 10" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 2l4 3-4 3"/></svg></span>
      <svg width="13" height="13" viewBox="0 0 13 13" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="1" y="2" width="11" height="9" rx="1.5"/><path d="M4 2V1M9 2V1"/></svg>
      <span>支付域</span>
    </div>
  </div>
</div>\'\'\'

    table_area = \'\'\'<div style="flex:1;display:flex;flex-direction:column;overflow:hidden">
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
          <tr onclick="openDrawer(\'id 字段详情\')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">id</td>
            <td><span class="tag tag-purple">BIGINT</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td><span style="color:#1677ff">PK</span></td>
            <td style="color:#8c8c8c">用户唯一标识</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer(\'username 字段详情\')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">username</td>
            <td><span class="tag tag-blue">VARCHAR(64)</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">用户名，唯一</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer(\'email 字段详情\')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">email</td>
            <td><span class="tag tag-blue">VARCHAR(128)</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">邮箱地址</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer(\'phone 字段详情\')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">phone</td>
            <td><span class="tag tag-blue">VARCHAR(20)</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">手机号</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer(\'status 字段详情\')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">status</td>
            <td><span class="tag tag-orange">TINYINT</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">状态：0禁用 1启用</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer(\'created_at 字段详情\')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">created_at</td>
            <td><span class="tag tag-cyan">DATETIME</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">创建时间</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer(\'updated_at 字段详情\')">
            <td style="font-family:monospace;font-size:12px;font-weight:500">updated_at</td>
            <td><span class="tag tag-cyan">DATETIME</span></td>
            <td><span style="color:#52c41a">✓</span></td>
            <td style="color:#8c8c8c">—</td>
            <td style="color:#8c8c8c">更新时间</td>
            <td><button class="btn-link" style="font-size:12px">编辑</button></td>
          </tr>
          <tr onclick="openDrawer(\'deleted_at 字段详情\')">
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
</div>\'\'\'

    body = f\'<div style="flex:1;display:flex;overflow:hidden">{tree}{table_area}</div>\'

    drawer = \'\'\'<div id="drawer" class="drawer">
  <div class="drawer-header">
    <span class="drawer-title" id="drawerTitle">id 字段详情</span>
    <button class="modal-close" onclick="closeDrawer()"><svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 3l8 8M11 3l-8 8"/></svg></button>
  </div>
  <div class="drawer-tabs">
    <div class="drawer-tab active" onclick="switchDrawerTab(this,\'dt-basic\')">字段信息</div>
    <div class="drawer-tab" onclick="switchDrawerTab(this,\'dt-rel\')">关联关系</div>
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
</div>\'\'\'

    script = drawer_js([\'dt-basic\', \'dt-rel\']) + "\\nfunction selectEntity(name){document.querySelector(\'.drawer-title\') && openDrawer(name);}"
    html = page_wrap(\'数据视图\', lnav(\'design\', \'data\'), snav, body, drawer, script)
    with open(f\'{OUT}/0520-设计空间-数据建模.html\', \'w\', encoding=\'utf-8\') as f:
        f.write(html)
    print(\'done: 0520-设计空间-数据建模.html\')
'''

with open(OUT_FILE, 'a', encoding='utf-8') as f:
    f.write(DATA_MODEL)
print('appended gen_data_model')
