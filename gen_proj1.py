html = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>项目设计 - 项目列表 | Nexus Workbench</title>
<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei', sans-serif; font-size: 14px; color: #1d2129; background: #f2f4f7; display: flex; flex-direction: column; height: 100vh; overflow: hidden; }
.topbar { height: 48px; background: #fff; border-bottom: 1px solid #e5e6eb; display: flex; align-items: center; padding: 0 20px; gap: 12px; flex-shrink: 0; }
.logo { display: flex; align-items: center; gap: 8px; font-weight: 600; font-size: 15px; color: #1d2129; min-width: 180px; }
.logo-icon { width: 28px; height: 28px; background: #1a6fe8; border-radius: 6px; display: flex; align-items: center; justify-content: center; }
.nav-tabs { display: flex; align-items: center; flex: 1; }
.nav-tab { padding: 0 16px; height: 48px; display: flex; align-items: center; font-size: 14px; color: #4e5969; cursor: pointer; border-bottom: 2px solid transparent; transition: all 0.15s; }
.nav-tab:hover { color: #1a6fe8; }
.nav-tab.active { color: #1a6fe8; border-bottom-color: #1a6fe8; font-weight: 500; }
.topbar-right { display: flex; align-items: center; gap: 12px; }
.avatar { width: 30px; height: 30px; border-radius: 50%; background: #1a6fe8; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 600; cursor: pointer; }
.main { flex: 1; overflow-y: auto; padding: 24px; }
.page-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 20px; }
.page-title { font-size: 18px; font-weight: 600; }
.toolbar { display: flex; align-items: center; gap: 8px; margin-bottom: 20px; }
.search-wrap { position: relative; }
.search-icon { position: absolute; left: 9px; top: 50%; transform: translateY(-50%); pointer-events: none; }
.search-input { height: 32px; border: 1px solid #e5e6eb; border-radius: 4px; padding: 0 10px 0 30px; font-size: 13px; outline: none; width: 220px; background: #fff; }
.search-input:focus { border-color: #1a6fe8; }
.select { height: 32px; border: 1px solid #e5e6eb; border-radius: 4px; padding: 0 8px; font-size: 13px; outline: none; background: #fff; cursor: pointer; }
.btn { height: 32px; padding: 0 14px; border-radius: 4px; font-size: 13px; cursor: pointer; border: none; display: inline-flex; align-items: center; gap: 6px; transition: all 0.15s; }
.btn-primary { background: #1a6fe8; color: #fff; }
.btn-primary:hover { background: #1664d8; }
.btn-default { background: #fff; color: #4e5969; border: 1px solid #e5e6eb; }
.btn-default:hover { border-color: #1a6fe8; color: #1a6fe8; }
.project-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
.project-card { background: #fff; border: 1px solid #e5e6eb; border-radius: 8px; padding: 20px; cursor: pointer; transition: box-shadow 0.15s; }
.project-card:hover { box-shadow: 0 4px 16px rgba(0,0,0,0.1); }
.card-top { display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: 12px; }
.project-icon { width: 40px; height: 40px; border-radius: 8px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
.more-btn { color: #86909c; cursor: pointer; padding: 4px; border-radius: 4px; }
.more-btn:hover { background: #f2f3f5; }
.project-name { font-size: 15px; font-weight: 600; margin-bottom: 6px; }
.project-desc { font-size: 12px; color: #86909c; line-height: 1.5; margin-bottom: 14px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.project-tags { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 14px; }
.tag { display: inline-flex; align-items: center; height: 20px; padding: 0 8px; border-radius: 3px; font-size: 11px; font-weight: 500; }
.tag-blue { background: #e8f3ff; color: #1a6fe8; }
.tag-green { background: #e8ffea; color: #00b42a; }
.tag-gray { background: #f2f3f5; color: #86909c; }
.tag-orange { background: #fff7e8; color: #ff7d00; }
.tag-purple { background: #f5e8ff; color: #722ed1; }
.card-footer { display: flex; align-items: center; justify-content: space-between; padding-top: 12px; border-top: 1px solid #f2f3f5; }
.members { display: flex; }
.m-avatar { width: 22px; height: 22px; border-radius: 50%; border: 2px solid #fff; display: flex; align-items: center; justify-content: center; font-size: 10px; font-weight: 600; color: #fff; margin-left: -6px; }
.m-avatar:first-child { margin-left: 0; }
.card-time { font-size: 12px; color: #c9cdd4; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.45); display: flex; align-items: center; justify-content: center; z-index: 100; }
.modal { background: #fff; border-radius: 8px; width: 520px; box-shadow: 0 8px 32px rgba(0,0,0,0.15); }
.modal-header { padding: 20px 24px 16px; border-bottom: 1px solid #e5e6eb; display: flex; align-items: center; justify-content: space-between; }
.modal-title { font-size: 16px; font-weight: 600; }
.modal-close { cursor: pointer; color: #86909c; padding: 4px; border-radius: 4px; }
.modal-close:hover { background: #f2f3f5; }
.modal-body { padding: 24px; }
.form-row { display: flex; gap: 16px; margin-bottom: 16px; }
.form-item { flex: 1; }
.form-label { font-size: 13px; color: #4e5969; margin-bottom: 6px; }
.req { color: #f53f3f; margin-left: 2px; }
.form-input { width: 100%; height: 32px; border: 1px solid #e5e6eb; border-radius: 4px; padding: 0 10px; font-size: 13px; outline: none; font-family: inherit; }
.form-input:focus { border-color: #1a6fe8; }
.form-textarea { width: 100%; height: 72px; border: 1px solid #e5e6eb; border-radius: 4px; padding: 8px 10px; font-size: 13px; outline: none; resize: none; font-family: inherit; }
.form-textarea:focus { border-color: #1a6fe8; }
.modal-footer { padding: 16px 24px; border-top: 1px solid #e5e6eb; display: flex; justify-content: flex-end; gap: 8px; }
</style>
</head>
<body>
<div class="topbar">
  <div class="logo">
    <div class="logo-icon">
      <svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="1.5"><rect x="2" y="2" width="5" height="5" rx="1"/><rect x="9" y="2" width="5" height="5" rx="1"/><rect x="2" y="9" width="5" height="5" rx="1"/><rect x="9" y="9" width="5" height="5" rx="1"/></svg>
    </div>
    Nexus Workbench
  </div>
  <div class="nav-tabs">
    <div class="nav-tab active">项目设计</div>
    <div class="nav-tab">公共仓库</div>
    <div class="nav-tab">系统管理</div>
  </div>
  <div class="topbar-right">
    <svg width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="#86909c" stroke-width="1.5"><circle cx="9" cy="9" r="7"/><path d="M9 6v3l2 2"/></svg>
    <div class="avatar">张</div>
  </div>
</div>
<div class="main">
  <div class="page-header">
    <div class="page-title">我的项目</div>
    <button class="btn btn-primary" onclick="document.getElementById('createModal').style.display='flex'">
      <svg width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#fff" stroke-width="1.5"><path d="M7 2v10M2 7h10"/></svg>
      新建项目
    </button>
  </div>
  <div class="toolbar">
    <div class="search-wrap">
      <svg class="search-icon" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#86909c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg>
      <input class="search-input" type="text" placeholder="搜索项目名称" id="searchInput" oninput="filterProjects()">
    </div>
    <select class="select" id="statusFilter" onchange="filterProjects()">
      <option value="">全部状态</option><option>进行中</option><option>已完成</option><option>已归档</option>
    </select>
    <select class="select" id="typeFilter" onchange="filterProjects()">
      <option value="">全部类型</option><option>电商</option><option>金融</option><option>基础设施</option>
    </select>
  </div>
  <div class="project-grid" id="projectGrid">
    <div class="project-card" data-name="电商平台重构项目" data-status="进行中" data-type="电商">
      <div class="card-top">
        <div class="project-icon" style="background:#e8f3ff;"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#1a6fe8" stroke-width="1.5"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="12" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="12" width="7" height="7" rx="1.5"/><rect x="12" y="12" width="7" height="7" rx="1.5"/></svg></div>
        <div class="more-btn" onclick="event.stopPropagation()"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="8" cy="4" r="1"/><circle cx="8" cy="8" r="1"/><circle cx="8" cy="12" r="1"/></svg></div>
      </div>
      <div class="project-name">电商平台重构项目</div>
      <div class="project-desc">对现有电商平台进行微服务架构重构，拆分用户、订单、商品、支付等核心域，提升系统可扩展性。</div>
      <div class="project-tags"><span class="tag tag-blue">进行中</span><span class="tag tag-orange">电商</span></div>
      <div class="card-footer">
        <div class="members">
          <div class="m-avatar" style="background:#1a6fe8;">张</div>
          <div class="m-avatar" style="background:#00b42a;">李</div>
          <div class="m-avatar" style="background:#ff7d00;">王</div>
          <div class="m-avatar" style="background:#86909c;">+5</div>
        </div>
        <span class="card-time">2026-05-18</span>
      </div>
    </div>
    <div class="project-card" data-name="金融风控系统设计" data-status="进行中" data-type="金融">
      <div class="card-top">
        <div class="project-icon" style="background:#e8ffea;"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#00b42a" stroke-width="1.5"><path d="M11 3l7 4v5c0 3.5-3 6.5-7 8-4-1.5-7-4.5-7-8V7l7-4z"/></svg></div>
        <div class="more-btn" onclick="event.stopPropagation()"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="8" cy="4" r="1"/><circle cx="8" cy="8" r="1"/><circle cx="8" cy="12" r="1"/></svg></div>
      </div>
      <div class="project-name">金融风控系统设计</div>
      <div class="project-desc">设计实时风控决策引擎，包含规则引擎、模型调用、黑名单管理等核心功能模块的服务建模。</div>
      <div class="project-tags"><span class="tag tag-blue">进行中</span><span class="tag tag-green">金融</span></div>
      <div class="card-footer">
        <div class="members">
          <div class="m-avatar" style="background:#722ed1;">赵</div>
          <div class="m-avatar" style="background:#1a6fe8;">钱</div>
          <div class="m-avatar" style="background:#ff4d4f;">孙</div>
        </div>
        <span class="card-time">2026-05-17</span>
      </div>
    </div>
    <div class="project-card" data-name="消息中台服务建模" data-status="已完成" data-type="基础设施">
      <div class="card-top">
        <div class="project-icon" style="background:#f5e8ff;"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#722ed1" stroke-width="1.5"><path d="M4 4h14a1 1 0 011 1v9a1 1 0 01-1 1H8l-4 3V5a1 1 0 011-1z"/></svg></div>
        <div class="more-btn" onclick="event.stopPropagation()"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="8" cy="4" r="1"/><circle cx="8" cy="8" r="1"/><circle cx="8" cy="12" r="1"/></svg></div>
      </div>
      <div class="project-name">消息中台服务建模</div>
      <div class="project-desc">统一消息推送平台的服务接口设计，支持短信、邮件、站内信、Push等多渠道消息发送。</div>
      <div class="project-tags"><span class="tag tag-gray">已完成</span><span class="tag tag-gray">基础设施</span></div>
      <div class="card-footer">
        <div class="members">
          <div class="m-avatar" style="background:#ff7d00;">周</div>
          <div class="m-avatar" style="background:#1a6fe8;">吴</div>
        </div>
        <span class="card-time">2026-05-10</span>
      </div>
    </div>
    <div class="project-card" data-name="用户中心2.0设计" data-status="进行中" data-type="电商">
      <div class="card-top">
        <div class="project-icon" style="background:#fff7e8;"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#ff7d00" stroke-width="1.5"><circle cx="11" cy="8" r="4"/><path d="M4 19c0-3.9 3.1-7 7-7s7 3.1 7 7"/></svg></div>
        <div class="more-btn" onclick="event.stopPropagation()"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="8" cy="4" r="1"/><circle cx="8" cy="8" r="1"/><circle cx="8" cy="12" r="1"/></svg></div>
      </div>
      <div class="project-name">用户中心2.0设计</div>
      <div class="project-desc">升级用户账号体系，新增企业账号、子账号管理、权限分级等功能，支持多租户架构。</div>
      <div class="project-tags"><span class="tag tag-blue">进行中</span><span class="tag tag-orange">电商</span></div>
      <div class="card-footer">
        <div class="members">
          <div class="m-avatar" style="background:#1a6fe8;">郑</div>
          <div class="m-avatar" style="background:#00b42a;">王</div>
          <div class="m-avatar" style="background:#722ed1;">冯</div>
          <div class="m-avatar" style="background:#86909c;">+2</div>
        </div>
        <span class="card-time">2026-05-15</span>
      </div>
    </div>
    <div class="project-card" data-name="支付网关接口设计" data-status="已完成" data-type="金融">
      <div class="card-top">
        <div class="project-icon" style="background:#e8f3ff;"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#1a6fe8" stroke-width="1.5"><rect x="3" y="6" width="16" height="12" rx="2"/><path d="M3 10h16M7 14h2M13 14h2"/></svg></div>
        <div class="more-btn" onclick="event.stopPropagation()"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="8" cy="4" r="1"/><circle cx="8" cy="8" r="1"/><circle cx="8" cy="12" r="1"/></svg></div>
      </div>
      <div class="project-name">支付网关接口设计</div>
      <div class="project-desc">统一支付网关服务接口规范，对接微信支付、支付宝、银联等主流支付渠道，提供标准化支付能力。</div>
      <div class="project-tags"><span class="tag tag-gray">已完成</span><span class="tag tag-green">金融</span></div>
      <div class="card-footer">
        <div class="members">
          <div class="m-avatar" style="background:#ff4d4f;">陈</div>
          <div class="m-avatar" style="background:#1a6fe8;">褚</div>
        </div>
        <span class="card-time">2026-04-28</span>
      </div>
    </div>
    <div class="project-card" data-name="数据中台建模项目" data-status="已归档" data-type="基础设施">
      <div class="card-top">
        <div class="project-icon" style="background:#f2f3f5;"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#86909c" stroke-width="1.5"><ellipse cx="11" cy="6" rx="7" ry="3"/><path d="M4 6v5c0 1.7 3.1 3 7 3s7-1.3 7-3V6M4 11v5c0 1.7 3.1 3 7 3s7-1.3 7-3v-5"/></svg></div>
        <div class="more-btn" onclick="event.stopPropagation()"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="8" cy="4" r="1"/><circle cx="8" cy="8" r="1"/><circle cx="8" cy="12" r="1"/></svg></div>
      </div>
      <div class="project-name">数据中台建模项目</div>
      <div class="project-desc">构建企业数据中台的数据对象模型，定义核心业务实体、数据字典及数据流转规范。</div>
      <div class="project-tags"><span class="tag tag-gray">已归档</span><span class="tag tag-gray">基础设施</span></div>
      <div class="card-footer">
        <div class="members">
          <div class="m-avatar" style="background:#86909c;">卫</div>
          <div class="m-avatar" style="background:#86909c;">蒋</div>
        </div>
        <span class="card-time">2026-03-15</span>
      </div>
    </div>
  </div>
</div>
<div class="modal-overlay" id="createModal" style="display:none;" onclick="if(event.target===this)this.style.display='none'">
  <div class="modal">
    <div class="modal-header">
      <span class="modal-title">新建项目</span>
      <div class="modal-close" onclick="document.getElementById('createModal').style.display='none'"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 4l8 8M12 4l-8 8"/></svg></div>
    </div>
    <div class="modal-body">
      <div class="form-row">
        <div class="form-item"><div class="form-label">项目名称<span class="req">*</span></div><input class="form-input" type="text" placeholder="请输入项目名称"></div>
        <div class="form-item"><div class="form-label">项目类型<span class="req">*</span></div><select class="form-input" style="cursor:pointer;"><option value="">请选择类型</option><option>电商</option><option>金融</option><option>基础设施</option><option>其他</option></select></div>
      </div>
      <div class="form-row"><div class="form-item"><div class="form-label">项目描述</div><textarea class="form-textarea" placeholder="请输入项目描述（选填）"></textarea></div></div>
      <div class="form-row">
        <div class="form-item"><div class="form-label">负责人<span class="req">*</span></div><input class="form-input" type="text" value="张三"></div>
        <div class="form-item"><div class="form-label">截止日期</div><input class="form-input" type="date" value="2026-06-30"></div>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-default" onclick="document.getElementById('createModal').style.display='none'">取消</button>
      <button class="btn btn-primary" onclick="document.getElementById('createModal').style.display='none'">确认创建</button>
    </div>
  </div>
</div>
<script>
function filterProjects() {
  const q = document.getElementById('searchInput').value.toLowerCase();
  const status = document.getElementById('statusFilter').value;
  const type = document.getElementById('typeFilter').value;
  document.querySelectorAll('.project-card').forEach(card => {
    const show = (!q || card.dataset.name.toLowerCase().includes(q)) && (!status || card.dataset.status === status) && (!type || card.dataset.type === type);
    card.style.display = show ? '' : 'none';
  });
}
</script>
</body>
</html>"""

with open("D:/桌面/需求设计/原型输出/0520-项目设计-项目列表.html", "w", encoding="utf-8") as f:
    f.write(html)
print("done")
