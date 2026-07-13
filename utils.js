window.DD = {
  currentPage: 'home',
  currentNode: null,
  pdmViews: [],
  pdmEntities: [],
  pdmIdls: [],
  ldmEntities: [],
  ldmMeasurements: [],
  cdmObservables: [],
  cdmEntities: []
};

// ─── Navigation ───────────────────────────────────────────────────────────────
function nav(pageId) {
  const pages = document.querySelectorAll('.page');
  pages.forEach(p => p.classList.remove('active'));
  const target = document.getElementById(pageId);
  if (target) target.classList.add('active');

  document.querySelectorAll('[data-nav]').forEach(el => {
    el.classList.toggle('active', el.dataset.nav === pageId);
  });

  window.DD.currentPage = pageId;
  updateBreadcrumb(pageId);
}

function updateBreadcrumb(pageId) {
  const crumb = document.getElementById('breadcrumb');
  if (!crumb) return;
  const labels = {
    home: '首页',
    pdm: '物理数据模型',
    ldm: '逻辑数据模型',
    cdm: '概念数据模型',
    pdm_view: 'PDM视图',
    pdm_entity: 'PDM实体',
    pdm_idl: 'PDM IDL',
    ldm_entity: 'LDM实体',
    ldm_measurement: 'LDM测量',
    cdm_observable: 'CDM可观测量',
    cdm_entity: 'CDM实体'
  };
  const parts = pageId.split('_');
  let html = '<span data-nav="home" onclick="nav(\'home\')" style="cursor:pointer">首页</span>';
  if (pageId !== 'home') {
    const top = parts[0];
    if (labels[top]) {
      html += ` / <span data-nav="${top}" onclick="nav('${top}')" style="cursor:pointer">${labels[top]}</span>`;
    }
    if (parts.length > 1 && labels[pageId]) {
      html += ` / <span>${labels[pageId]}</span>`;
    }
  }
  crumb.innerHTML = html;
}

// ─── Tree Component ────────────────────────────────────────────────────────────
function renderTree(data, containerId, options = {}) {
  const container = document.getElementById(containerId);
  if (!container) return;
  const {
    onSelect = null,
    onContextMenu = null,
    icons = {},
    expandAll = false
  } = options;

  function buildNode(node, depth = 0) {
    const hasChildren = node.children && node.children.length > 0;
    const div = document.createElement('div');
    div.className = 'tree-node';
    div.style.paddingLeft = `${depth * 16}px`;
    div.dataset.id = node.id || '';
    div.dataset.type = node.type || '';

    const row = document.createElement('div');
    row.className = 'tree-row';
    row.style.display = 'flex';
    row.style.alignItems = 'center';
    row.style.padding = '3px 6px';
    row.style.cursor = 'pointer';
    row.style.borderRadius = '4px';
    row.style.userSelect = 'none';

    if (hasChildren) {
      const toggle = document.createElement('span');
      toggle.className = 'tree-toggle';
      toggle.innerHTML = expandAll ? '&#9660;' : '&#9654;';
      toggle.style.marginRight = '4px';
      toggle.style.fontSize = '10px';
      toggle.style.width = '12px';
      toggle.style.display = 'inline-block';
      toggle.style.color = '#888';
      row.appendChild(toggle);
    } else {
      const spacer = document.createElement('span');
      spacer.style.width = '16px';
      spacer.style.display = 'inline-block';
      row.appendChild(spacer);
    }

    const iconKey = node.type || (hasChildren ? 'folder' : 'file');
    const iconStr = icons[iconKey] || (hasChildren ? '📁' : '📄');
    const iconSpan = document.createElement('span');
    iconSpan.style.marginRight = '6px';
    iconSpan.textContent = iconStr;
    row.appendChild(iconSpan);

    const label = document.createElement('span');
    label.textContent = node.label || node.name || node.id || '';
    label.style.fontSize = '13px';
    row.appendChild(label);

    if (node.tag) {
      const badge = document.createElement('span');
      badge.textContent = node.tag;
      badge.style.cssText = 'margin-left:8px;padding:1px 6px;border-radius:10px;font-size:11px;background:#e8f0fe;color:#1a73e8;';
      row.appendChild(badge);
    }

    div.appendChild(row);

    let childContainer = null;
    if (hasChildren) {
      childContainer = document.createElement('div');
      childContainer.className = 'tree-children';
      childContainer.style.display = expandAll ? 'block' : 'none';
      node.children.forEach(child => {
        childContainer.appendChild(buildNode(child, depth + 1));
      });
      div.appendChild(childContainer);

      row.querySelector('.tree-toggle').addEventListener('click', (e) => {
        e.stopPropagation();
        const open = childContainer.style.display !== 'none';
        childContainer.style.display = open ? 'none' : 'block';
        row.querySelector('.tree-toggle').innerHTML = open ? '&#9654;' : '&#9660;';
      });
    }

    row.addEventListener('click', () => {
      container.querySelectorAll('.tree-row').forEach(r => r.classList.remove('selected'));
      row.classList.add('selected');
      window.DD.currentNode = node;
      if (onSelect) onSelect(node);
    });

    if (onContextMenu) {
      row.addEventListener('contextmenu', (e) => {
        e.preventDefault();
        onContextMenu(node, e.clientX, e.clientY);
      });
    }

    return div;
  }

  container.innerHTML = '';
  (Array.isArray(data) ? data : [data]).forEach(node => {
    container.appendChild(buildNode(node));
  });
}

// ─── Table Component ───────────────────────────────────────────────────────────
function renderTable(columns, rows, containerId) {
  const container = document.getElementById(containerId);
  if (!container) return;

  const wrapper = document.createElement('div');
  wrapper.style.overflowX = 'auto';

  const table = document.createElement('table');
  table.style.cssText = 'width:100%;border-collapse:collapse;font-size:13px;';

  const thead = document.createElement('thead');
  const headerRow = document.createElement('tr');
  headerRow.style.background = '#f8f9fa';
  columns.forEach(col => {
    const th = document.createElement('th');
    th.textContent = col.label || col.key;
    th.style.cssText = 'padding:8px 12px;text-align:left;border-bottom:2px solid #dee2e6;font-weight:600;color:#495057;white-space:nowrap;';
    if (col.width) th.style.width = col.width;
    headerRow.appendChild(th);
  });
  thead.appendChild(headerRow);
  table.appendChild(thead);

  const tbody = document.createElement('tbody');
  rows.forEach((row, idx) => {
    const tr = document.createElement('tr');
    tr.style.background = idx % 2 === 0 ? '#fff' : '#f8f9fa';
    tr.style.cursor = 'pointer';
    tr.addEventListener('mouseover', () => tr.style.background = '#e8f0fe');
    tr.addEventListener('mouseout', () => tr.style.background = idx % 2 === 0 ? '#fff' : '#f8f9fa');
    tr.addEventListener('click', () => {
      tbody.querySelectorAll('tr').forEach(r => r.style.outline = '');
      tr.style.outline = '2px solid #1a73e8';
      if (row._onSelect) row._onSelect(row);
    });

    columns.forEach(col => {
      const td = document.createElement('td');
      td.style.cssText = 'padding:8px 12px;border-bottom:1px solid #dee2e6;';
      const val = row[col.key];
      if (col.render) {
        const rendered = col.render(val, row);
        if (typeof rendered === 'string') {
          td.innerHTML = rendered;
        } else if (rendered instanceof HTMLElement) {
          td.appendChild(rendered);
        }
      } else if (val === null || val === undefined) {
        td.textContent = '-';
        td.style.color = '#aaa';
      } else {
        td.textContent = String(val);
      }
      tr.appendChild(td);
    });
    tbody.appendChild(tr);
  });
  table.appendChild(tbody);
  wrapper.appendChild(table);
  container.innerHTML = '';
  container.appendChild(wrapper);
}

// ─── Modal System ──────────────────────────────────────────────────────────────
function openModal(id) {
  const modal = document.getElementById(id);
  if (!modal) return;
  modal.style.display = 'flex';
  modal.style.position = 'fixed';
  modal.style.inset = '0';
  modal.style.background = 'rgba(0,0,0,0.45)';
  modal.style.zIndex = '9999';
  modal.style.alignItems = 'center';
  modal.style.justifyContent = 'center';
  document.body.style.overflow = 'hidden';
}

function closeModal(id) {
  const modal = document.getElementById(id);
  if (!modal) return;
  modal.style.display = 'none';
  document.body.style.overflow = '';
}

function showConflictModal(conflicts, onConfirm) {
  let modal = document.getElementById('_conflict_modal');
  if (!modal) {
    modal = document.createElement('div');
    modal.id = '_conflict_modal';
    modal.innerHTML = `
      <div style="background:#fff;border-radius:8px;padding:24px;max-width:480px;width:90%;box-shadow:0 8px 32px rgba(0,0,0,0.18);">
        <h3 style="margin:0 0 12px;font-size:16px;color:#d93025;">⚠️ 发现冲突</h3>
        <div id="_conflict_list" style="font-size:13px;color:#333;margin-bottom:16px;max-height:200px;overflow-y:auto;"></div>
        <div style="display:flex;gap:10px;justify-content:flex-end;">
          <button onclick="closeModal('_conflict_modal')" style="padding:7px 18px;border:1px solid #ccc;border-radius:4px;background:#fff;cursor:pointer;font-size:13px;">取消</button>
          <button id="_conflict_confirm" style="padding:7px 18px;border:none;border-radius:4px;background:#1a73e8;color:#fff;cursor:pointer;font-size:13px;">确认覆盖</button>
        </div>
      </div>`;
    document.body.appendChild(modal);
  }
  const listEl = modal.querySelector('#_conflict_list');
  listEl.innerHTML = conflicts.map(c => `<div style="padding:4px 0;border-bottom:1px solid #f0f0f0;">• ${c}</div>`).join('');
  modal.querySelector('#_conflict_confirm').onclick = () => {
    closeModal('_conflict_modal');
    if (onConfirm) onConfirm();
  };
  openModal('_conflict_modal');
}

// ─── Notification ──────────────────────────────────────────────────────────────
function showNotif(msg, type = 'success') {
  const colors = {
    success: { bg: '#e6f4ea', border: '#34a853', icon: '✓' },
    error:   { bg: '#fce8e6', border: '#d93025', icon: '✕' },
    warning: { bg: '#fef7e0', border: '#f9ab00', icon: '⚠' },
    info:    { bg: '#e8f0fe', border: '#1a73e8', icon: 'ℹ' }
  };
  const c = colors[type] || colors.info;

  const notif = document.createElement('div');
  notif.style.cssText = `
    position:fixed;top:20px;right:20px;z-index:99999;
    background:${c.bg};border-left:4px solid ${c.border};
    padding:12px 18px;border-radius:6px;font-size:13px;color:#333;
    box-shadow:0 4px 16px rgba(0,0,0,0.12);
    display:flex;align-items:center;gap:8px;
    max-width:320px;word-break:break-word;
    opacity:0;transform:translateX(20px);
    transition:opacity 0.25s,transform 0.25s;
  `;
  notif.innerHTML = `<span style="font-weight:bold;color:${c.border}">${c.icon}</span><span>${msg}</span>`;
  document.body.appendChild(notif);

  requestAnimationFrame(() => {
    notif.style.opacity = '1';
    notif.style.transform = 'translateX(0)';
  });

  setTimeout(() => {
    notif.style.opacity = '0';
    notif.style.transform = 'translateX(20px)';
    setTimeout(() => notif.remove(), 280);
  }, 2500);
}

// ─── Context Menu ──────────────────────────────────────────────────────────────
function showContextMenu(items, x, y) {
  let existing = document.getElementById('_ctx_menu');
  if (existing) existing.remove();

  const menu = document.createElement('div');
  menu.id = '_ctx_menu';
  menu.style.cssText = `
    position:fixed;left:${x}px;top:${y}px;z-index:99998;
    background:#fff;border:1px solid #dadce0;border-radius:6px;
    box-shadow:0 4px 16px rgba(0,0,0,0.14);
    min-width:150px;padding:4px 0;font-size:13px;
  `;

  items.forEach(item => {
    if (item === 'separator') {
      const sep = document.createElement('div');
      sep.style.cssText = 'border-top:1px solid #f0f0f0;margin:3px 0;';
      menu.appendChild(sep);
      return;
    }
    const el = document.createElement('div');
    el.style.cssText = `
      padding:7px 16px;cursor:pointer;color:${item.danger ? '#d93025' : '#333'};
      display:flex;align-items:center;gap:8px;
    `;
    if (item.icon) {
      el.innerHTML = `<span>${item.icon}</span><span>${item.label}</span>`;
    } else {
      el.textContent = item.label;
    }
    el.addEventListener('mouseover', () => el.style.background = '#f0f4ff');
    el.addEventListener('mouseout', () => el.style.background = '');
    el.addEventListener('click', () => {
      menu.remove();
      if (item.action) item.action();
    });
    if (item.disabled) {
      el.style.opacity = '0.4';
      el.style.pointerEvents = 'none';
    }
    menu.appendChild(el);
  });

  document.body.appendChild(menu);

  const rect = menu.getBoundingClientRect();
  if (rect.right > window.innerWidth) menu.style.left = `${x - rect.width}px`;
  if (rect.bottom > window.innerHeight) menu.style.top = `${y - rect.height}px`;

  const dismiss = (e) => {
    if (!menu.contains(e.target)) {
      menu.remove();
      document.removeEventListener('mousedown', dismiss);
    }
  };
  setTimeout(() => document.addEventListener('mousedown', dismiss), 0);
}

// ─── Tab Switching ─────────────────────────────────────────────────────────────
function switchTab(tabGroupId, tabId) {
  const group = document.getElementById(tabGroupId);
  if (!group) return;

  group.querySelectorAll('[data-tab-btn]').forEach(btn => {
    btn.classList.toggle('active', btn.dataset.tabBtn === tabId);
  });

  group.querySelectorAll('[data-tab-pane]').forEach(pane => {
    pane.style.display = pane.dataset.tabPane === tabId ? 'block' : 'none';
  });
}

// ─── Form Utilities ────────────────────────────────────────────────────────────
function getFormData(formId) {
  const form = document.getElementById(formId);
  if (!form) return {};
  const data = {};
  const elements = form.querySelectorAll('input, select, textarea');
  elements.forEach(el => {
    if (!el.name) return;
    if (el.type === 'checkbox') {
      data[el.name] = el.checked;
    } else if (el.type === 'radio') {
      if (el.checked) data[el.name] = el.value;
    } else {
      data[el.name] = el.value;
    }
  });
  return data;
}

function setFormData(formId, data) {
  const form = document.getElementById(formId);
  if (!form || !data) return;
  Object.entries(data).forEach(([key, value]) => {
    const el = form.querySelector(`[name="${key}"]`);
    if (!el) return;
    if (el.type === 'checkbox') {
      el.checked = Boolean(value);
    } else if (el.type === 'radio') {
      const radio = form.querySelector(`[name="${key}"][value="${value}"]`);
      if (radio) radio.checked = true;
    } else {
      el.value = value !== null && value !== undefined ? String(value) : '';
    }
  });
}

// ─── Mock Data Generator ───────────────────────────────────────────────────────
function generateMockData() {
  window.DD.pdmViews = [
    {
      id: 'pdmv_001',
      name: 'NavigationData',
      display_name: '导航数据',
      description: '包含导航系统所需的全部信号、传感器数据包及控制指令的顶层视图',
      topic: 'NAV_DATA',
      version: '2.1.0',
      status: 'active',
      created_at: '2024-03-15',
      updated_at: '2025-11-20',
      entity_count: 7,
      owner: '导航系统团队'
    }
  ];

  window.DD.pdmEntities = [
    {
      id: 'pdme_001',
      name: 'NavSignal',
      display_name: '导航信号',
      type: 'NORMAL',
      view_id: 'pdmv_001',
      description: '基础导航信号结构体，包含位置、速度和姿态信息',
      field_count: 8,
      size_bytes: 64,
      alignment: 8,
      fields: [
        { name: 'timestamp', type: 'uint64', offset: 0, size: 8, description: 'UNIX时间戳(微秒)' },
        { name: 'latitude',  type: 'double', offset: 8, size: 8, description: '纬度(度)' },
        { name: 'longitude', type: 'double', offset: 16, size: 8, description: '经度(度)' },
        { name: 'altitude',  type: 'float',  offset: 24, size: 4, description: '海拔高度(米)' },
        { name: 'vel_x',     type: 'float',  offset: 28, size: 4, description: 'X轴速度(m/s)' },
        { name: 'vel_y',     type: 'float',  offset: 32, size: 4, description: 'Y轴速度(m/s)' },
        { name: 'vel_z',     type: 'float',  offset: 36, size: 4, description: 'Z轴速度(m/s)' },
        { name: 'accuracy',  type: 'uint8',  offset: 40, size: 1, description: '精度等级(0-5)' }
      ]
    },
    {
      id: 'pdme_002',
      name: 'SensorDataPacket',
      display_name: '传感器数据包',
      type: 'ARRAY',
      view_id: 'pdmv_001',
      description: '传感器读数数组，最多支持16个传感器节点',
      field_count: 3,
      element_type: 'SensorReading',
      max_elements: 16,
      size_bytes: 256,
      fields: [
        { name: 'sensor_count', type: 'uint8',  offset: 0, size: 1, description: '有效传感器数量' },
        { name: 'readings',     type: 'SensorReading[16]', offset: 4, size: 240, description: '传感器读数数组' },
        { name: 'checksum',     type: 'uint32', offset: 244, size: 4, description: 'CRC32校验和' }
      ]
    },
    {
      id: 'pdme_003',
      name: 'SensorReading',
      display_name: '传感器读数',
      type: 'NORMAL',
      view_id: 'pdmv_001',
      description: '单个传感器节点的原始读数',
      field_count: 5,
      size_bytes: 15,
      fields: [
        { name: 'sensor_id',    type: 'uint8',  offset: 0,  size: 1,  description: '传感器编号' },
        { name: 'sensor_type',  type: 'uint8',  offset: 1,  size: 1,  description: '传感器类型枚举' },
        { name: 'raw_value',    type: 'float',  offset: 2,  size: 4,  description: '原始ADC值' },
        { name: 'calibrated',   type: 'float',  offset: 6,  size: 4,  description: '校准后物理量值' },
        { name: 'status_flags', type: 'uint32', offset: 10, size: 4,  description: '状态位掩码' }
      ]
    },
    {
      id: 'pdme_004',
      name: 'ControlCommand',
      display_name: '控制指令联合体',
      type: 'UNION',
      view_id: 'pdmv_001',
      description: '统一控制指令格式，根据指令类型选择对应解释',
      field_count: 1,
      size_bytes: 32,
      discriminant_field: 'cmd_type',
      variants: ['ThrustCmd', 'AttitudeCmd', 'WaypointCmd', 'EmergencyCmd']
    },
    {
      id: 'pdme_005',
      name: 'ThrustCmd',
      display_name: '推力指令',
      type: 'UNION_VARIANT',
      parent_id: 'pdme_004',
      view_id: 'pdmv_001',
      description: '发动机推力控制指令',
      field_count: 4,
      size_bytes: 16,
      fields: [
        { name: 'thrust_x', type: 'float', offset: 0, size: 4, description: 'X轴推力(N)' },
        { name: 'thrust_y', type: 'float', offset: 4, size: 4, description: 'Y轴推力(N)' },
        { name: 'thrust_z', type: 'float', offset: 8, size: 4, description: 'Z轴推力(N)' },
        { name: 'duration', type: 'uint32', offset: 12, size: 4, description: '持续时间(ms)' }
      ]
    },
    {
      id: 'pdme_006',
      name: 'AttitudeCmd',
      display_name: '姿态指令',
      type: 'UNION_VARIANT',
      parent_id: 'pdme_004',
      view_id: 'pdmv_001',
      description: '飞行器姿态调整指令',
      field_count: 4,
      size_bytes: 16,
      fields: [
        { name: 'roll',    type: 'float',  offset: 0,  size: 4, description: '横滚角(rad)' },
        { name: 'pitch',   type: 'float',  offset: 4,  size: 4, description: '俯仰角(rad)' },
        { name: 'yaw',     type: 'float',  offset: 8,  size: 4, description: '偏航角(rad)' },
        { name: 'rate',    type: 'float',  offset: 12, size: 4, description: '角速率(rad/s)' }
      ]
    },
    {
      id: 'pdme_007',
      name: 'NavStatusFlags',
      display_name: '导航状态标志',
      type: 'NORMAL',
      view_id: 'pdmv_001',
      description: '系统健康与导航状态位字段',
      field_count: 6,
      size_bytes: 4,
      fields: [
        { name: 'gps_valid',    type: 'bit:1', offset: 0, size: 0, description: 'GPS信号有效' },
        { name: 'imu_ok',       type: 'bit:1', offset: 0, size: 0, description: 'IMU正常' },
        { name: 'baro_ok',      type: 'bit:1', offset: 0, size: 0, description: '气压计正常' },
        { name: 'mag_ok',       type: 'bit:1', offset: 0, size: 0, description: '磁力计正常' },
        { name: 'nav_mode',     type: 'bit:4', offset: 0, size: 0, description: '导航模式(0-15)' },
        { name: 'reserved',     type: 'bit:24', offset: 0, size: 0, description: '保留位' }
      ]
    }
  ];

  window.DD.pdmIdls = [
    {
      id: 'pdmi_001',
      entity_id: 'pdme_001',
      entity_name: 'NavSignal',
      platform: 'DDS',
      platform_type: 'sensor_msgs::NavSatFix',
      idl_text: 'struct NavSignal {\n  uint64 timestamp;\n  double latitude;\n  double longitude;\n  float altitude;\n  float vel_x;\n  float vel_y;\n  float vel_z;\n  uint8 accuracy;\n};',
      serialization: 'CDR',
      version: '1.0',
      generated_at: '2025-01-10'
    },
    {
      id: 'pdmi_002',
      entity_id: 'pdme_001',
      entity_name: 'NavSignal',
      platform: 'Protobuf',
      platform_type: 'navigation.NavSignal',
      idl_text: 'message NavSignal {\n  uint64 timestamp = 1;\n  double latitude = 2;\n  double longitude = 3;\n  float altitude = 4;\n  float vel_x = 5;\n  float vel_y = 6;\n  float vel_z = 7;\n  uint32 accuracy = 8;\n}',
      serialization: 'protobuf3',
      version: '1.0',
      generated_at: '2025-01-10'
    },
    {
      id: 'pdmi_003',
      entity_id: 'pdme_002',
      entity_name: 'SensorDataPacket',
      platform: 'DDS',
      platform_type: 'sensor_msgs::SensorPacket',
      idl_text: 'struct SensorDataPacket {\n  uint8 sensor_count;\n  sequence<SensorReading, 16> readings;\n  uint32 checksum;\n};',
      serialization: 'CDR',
      version: '1.0',
      generated_at: '2025-01-10'
    },
    {
      id: 'pdmi_004',
      entity_id: 'pdme_003',
      entity_name: 'SensorReading',
      platform: 'C_Struct',
      platform_type: 'struct sensor_reading_t',
      idl_text: '#pragma pack(1)\ntypedef struct {\n  uint8_t  sensor_id;\n  uint8_t  sensor_type;\n  float    raw_value;\n  float    calibrated;\n  uint32_t status_flags;\n} sensor_reading_t;',
      serialization: 'raw',
      version: '1.1',
      generated_at: '2025-02-05'
    },
    {
      id: 'pdmi_005',
      entity_id: 'pdme_004',
      entity_name: 'ControlCommand',
      platform: 'DDS',
      platform_type: 'control_msgs::ControlCommand',
      idl_text: 'union ControlCommand switch(uint8) {\n  case 0: ThrustCmd   thrust;\n  case 1: AttitudeCmd attitude;\n  case 2: WaypointCmd waypoint;\n  case 3: EmergencyCmd emergency;\n};',
      serialization: 'CDR',
      version: '1.0',
      generated_at: '2025-01-15'
    },
    {
      id: 'pdmi_006',
      entity_id: 'pdme_005',
      entity_name: 'ThrustCmd',
      platform: 'ROS2',
      platform_type: 'geometry_msgs/msg/Vector3Stamped',
      idl_text: 'module control_msgs {\n  struct ThrustCmd {\n    float thrust_x;\n    float thrust_y;\n    float thrust_z;\n    unsigned long duration;\n  };\n};',
      serialization: 'CDR',
      version: '1.0',
      generated_at: '2025-01-15'
    },
    {
      id: 'pdmi_007',
      entity_id: 'pdme_007',
      entity_name: 'NavStatusFlags',
      platform: 'C_Struct',
      platform_type: 'struct nav_status_t',
      idl_text: 'typedef struct {\n  uint32_t gps_valid  : 1;\n  uint32_t imu_ok     : 1;\n  uint32_t baro_ok    : 1;\n  uint32_t mag_ok     : 1;\n  uint32_t nav_mode   : 4;\n  uint32_t reserved   : 24;\n} nav_status_t;',
      serialization: 'raw',
      version: '1.0',
      generated_at: '2025-03-01'
    }
  ];

  window.DD.ldmEntities = [
    {
      id: 'ldme_001',
      name: 'Position',
      display_name: '位置',
      domain: '空间',
      description: '三维地理空间位置表示',
      measurement_count: 3,
      related_pdm: ['pdme_001']
    },
    {
      id: 'ldme_002',
      name: 'Velocity',
      display_name: '速度',
      domain: '运动学',
      description: '飞行器三轴速度向量',
      measurement_count: 3,
      related_pdm: ['pdme_001']
    },
    {
      id: 'ldme_003',
      name: 'Attitude',
      display_name: '姿态',
      domain: '运动学',
      description: '飞行器欧拉角姿态表示',
      measurement_count: 3,
      related_pdm: ['pdme_006']
    },
    {
      id: 'ldme_004',
      name: 'SensorHealth',
      display_name: '传感器健康',
      domain: '系统监控',
      description: '传感器状态与可用性',
      measurement_count: 4,
      related_pdm: ['pdme_003', 'pdme_007']
    },
    {
      id: 'ldme_005',
      name: 'ControlInput',
      display_name: '控制输入',
      domain: '控制',
      description: '外部控制指令的逻辑抽象',
      measurement_count: 2,
      related_pdm: ['pdme_004', 'pdme_005']
    }
  ];

  window.DD.ldmMeasurements = [
    {
      id: 'ldmm_001',
      name: 'latitude',
      display_name: '纬度',
      entity_id: 'ldme_001',
      entity_name: '位置',
      unit: '°(度)',
      data_type: 'double',
      min_value: -90.0,
      max_value: 90.0,
      resolution: 1e-7,
      description: 'WGS84椭球体纬度坐标',
      constraints: 'range:[-90,90], precision:7位小数'
    },
    {
      id: 'ldmm_002',
      name: 'longitude',
      display_name: '经度',
      entity_id: 'ldme_001',
      entity_name: '位置',
      unit: '°(度)',
      data_type: 'double',
      min_value: -180.0,
      max_value: 180.0,
      resolution: 1e-7,
      description: 'WGS84椭球体经度坐标',
      constraints: 'range:[-180,180], precision:7位小数'
    },
    {
      id: 'ldmm_003',
      name: 'altitude_msl',
      display_name: '海拔高度',
      entity_id: 'ldme_001',
      entity_name: '位置',
      unit: 'm(米)',
      data_type: 'float',
      min_value: -500,
      max_value: 50000,
      resolution: 0.1,
      description: '相对平均海平面(MSL)的高度',
      constraints: 'range:[-500,50000]m'
    },
    {
      id: 'ldmm_004',
      name: 'ground_speed',
      display_name: '地速',
      entity_id: 'ldme_002',
      entity_name: '速度',
      unit: 'm/s',
      data_type: 'float',
      min_value: 0,
      max_value: 340,
      resolution: 0.01,
      description: '相对地面的合速度',
      constraints: 'range:[0,340]m/s, non-negative'
    },
    {
      id: 'ldmm_005',
      name: 'vertical_speed',
      display_name: '垂直速度',
      entity_id: 'ldme_002',
      entity_name: '速度',
      unit: 'm/s',
      data_type: 'float',
      min_value: -50,
      max_value: 50,
      resolution: 0.01,
      description: '垂直方向速度分量，正值向上',
      constraints: 'range:[-50,50]m/s'
    },
    {
      id: 'ldmm_006',
      name: 'roll_angle',
      display_name: '横滚角',
      entity_id: 'ldme_003',
      entity_name: '姿态',
      unit: 'rad',
      data_type: 'float',
      min_value: -3.14159,
      max_value: 3.14159,
      resolution: 1e-4,
      description: '绕机体X轴的旋转角',
      constraints: 'range:[-π,π]rad'
    },
    {
      id: 'ldmm_007',
      name: 'sensor_accuracy',
      display_name: '传感器精度等级',
      entity_id: 'ldme_004',
      entity_name: '传感器健康',
      unit: '(无量纲)',
      data_type: 'uint8',
      min_value: 0,
      max_value: 5,
      resolution: 1,
      description: '传感器综合精度评级，0最低5最高',
      constraints: 'range:[0,5], integer'
    }
  ];

  window.DD.cdmObservables = [
    {
      id: 'cdmo_001',
      name: 'NavigationQuality',
      display_name: '导航质量',
      category: '系统性能',
      description: '综合评估导航系统输出质量的可观测量',
      dimensions: ['精度', '可用性', '连续性', '完好性'],
      linked_ldm: ['ldme_001', 'ldme_002', 'ldme_004'],
      semantic_type: 'QualityIndicator'
    },
    {
      id: 'cdmo_002',
      name: 'FlightState',
      display_name: '飞行状态',
      category: '运动状态',
      description: '飞行器当前运动状态的抽象概念',
      dimensions: ['位置', '速度', '姿态'],
      linked_ldm: ['ldme_001', 'ldme_002', 'ldme_003'],
      semantic_type: 'PhysicalState'
    },
    {
      id: 'cdmo_003',
      name: 'ControlIntention',
      display_name: '控制意图',
      category: '控制语义',
      description: '操作员或自驾仪发出的控制意图抽象',
      dimensions: ['指令类型', '目标值', '优先级'],
      linked_ldm: ['ldme_005'],
      semantic_type: 'Intent'
    },
    {
      id: 'cdmo_004',
      name: 'SensorFusion',
      display_name: '传感器融合',
      category: '信息融合',
      description: '多传感器数据融合后的置信度观测量',
      dimensions: ['一致性', '冗余度', '置信度'],
      linked_ldm: ['ldme_004'],
      semantic_type: 'FusionResult'
    },
    {
      id: 'cdmo_005',
      name: 'MissionProgress',
      display_name: '任务进度',
      category: '任务管理',
      description: '当前飞行任务执行进度与完成度',
      dimensions: ['航点完成率', '时间余量', '燃料余量'],
      linked_ldm: ['ldme_001', 'ldme_005'],
      semantic_type: 'ProgressIndicator'
    }
  ];

  window.DD.cdmEntities = [
    {
      id: 'cdme_001',
      name: 'NavigationSystem',
      display_name: '导航系统',
      type: 'System',
      description: '完整导航子系统的概念实体，负责位置感知与路径规划',
      responsibilities: ['位置确定', '速度估算', '姿态解算', '完好性监测'],
      linked_observables: ['cdmo_001', 'cdmo_002', 'cdmo_004'],
      interfaces: ['GPS接收机', 'IMU', '气压计', '磁力计']
    },
    {
      id: 'cdme_002',
      name: 'FlightControlSystem',
      display_name: '飞行控制系统',
      type: 'System',
      description: '负责接收控制指令并调节飞行器姿态与轨迹',
      responsibilities: ['姿态控制', '推力管理', '航迹跟踪'],
      linked_observables: ['cdmo_002', 'cdmo_003'],
      interfaces: ['控制面舵机', '发动机ECU', '自动驾驶仪']
    },
    {
      id: 'cdme_003',
      name: 'DataBus',
      display_name: '数据总线',
      type: 'Infrastructure',
      description: '系统内部各组件间数据交换的抽象中间件概念',
      responsibilities: ['消息路由', '格式适配', '时序同步'],
      linked_observables: ['cdmo_004'],
      interfaces: ['DDS中间件', 'ARINC 429', 'MIL-STD-1553']
    },
    {
      id: 'cdme_004',
      name: 'MissionManagement',
      display_name: '任务管理',
      type: 'Application',
      description: '飞行任务规划、监控与调度的顶层概念实体',
      responsibilities: ['航路规划', '任务调度', '进度监控', '异常处置'],
      linked_observables: ['cdmo_003', 'cdmo_005'],
      interfaces: ['地面站链路', '机载计算机', '传感器网络']
    }
  ];

  return window.DD;
}
