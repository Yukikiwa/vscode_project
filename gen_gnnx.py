# gen_gnnx.py
# Functional Modeling (NR-2) HTML prototype for Nexus Workbench
import os

OUT = ('D:'+chr(92)+chr(26684)+chr(38754)+chr(92)
       +chr(38656)+chr(27714)+chr(35774)+chr(35745)+chr(92)
       +chr(21407)+chr(22411)+chr(36755)+chr(20986)+chr(92)
       +'0520-'+chr(35774)+chr(35745)+chr(31354)+chr(38388)
       +'-'+chr(21151)+chr(33021)+chr(24314)+chr(27169)+'.html')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>功能建模 - Nexus Workbench</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',sans-serif;font-size:14px;color:#1d2129;background:#f2f4f7;height:100vh;display:flex;flex-direction:column;overflow:hidden}
.topbar{height:48px;background:#fff;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;padding:0 16px;gap:12px;flex-shrink:0;z-index:100}
.topbar-logo{font-size:16px;font-weight:600;color:#1a6fe8;white-space:nowrap;margin-right:8px}
.topbar-divider{width:1px;height:20px;background:#e5e6eb}
.breadcrumb{display:flex;align-items:center;gap:6px;color:#86909c;font-size:13px}
.breadcrumb span{color:#4e5969}.breadcrumb .current{color:#1d2129;font-weight:500}.breadcrumb-sep{color:#c9cdd4}
.topbar-right{margin-left:auto;display:flex;align-items:center;gap:12px}
.icon-btn{width:32px;height:32px;border-radius:6px;border:none;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#4e5969}
.icon-btn:hover{background:#f2f4f7}
.avatar{width:32px;height:32px;border-radius:50%;background:#1a6fe8;color:#fff;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:500;cursor:pointer}
.body-layout{display:flex;flex:1;overflow:hidden}
.left-panel{width:320px;background:#fff;border-right:1px solid #e5e6eb;display:flex;flex-direction:column;flex-shrink:0;overflow:hidden}
.left-header{padding:12px 16px 8px;display:flex;align-items:center;gap:8px;border-bottom:1px solid #e5e6eb}
.left-header-title{font-size:14px;font-weight:600;color:#1d2129;flex:1}
.btn-icon-sm{width:26px;height:26px;border-radius:5px;border:none;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#4e5969}
.btn-icon-sm:hover{background:#f2f4f7;color:#1a6fe8}
.left-toolbar{padding:8px 12px;border-bottom:1px solid #e5e6eb}
.search-input{width:100%;height:28px;border:1px solid #e5e6eb;border-radius:5px;padding:0 8px 0 28px;font-size:12px;color:#1d2129;background:#f7f8fa;outline:none;position:relative}
.search-wrap{position:relative}
.search-wrap svg{position:absolute;left:8px;top:50%;transform:translateY(-50%);color:#86909c;pointer-events:none}
.search-input:focus{border-color:#1a6fe8;background:#fff}
.tree-container{flex:1;overflow-y:auto;padding:4px 0}
.tree-group{margin-bottom:2px}
.tree-node{user-select:none}
.tree-row{display:flex;align-items:center;gap:6px;padding:7px 12px;color:#1d2129;font-size:13px;cursor:pointer;transition:background .15s;position:relative}
.tree-row:hover{background:#f7f8fa}
.tree-row.active{background:#e6f4ff;color:#1a6fe8}
.tree-arrow{width:16px;height:16px;flex-shrink:0;transition:transform .2s;color:#c9cdd4;display:flex;align-items:center;justify-content:center}
.tree-arrow.open{transform:rotate(90deg)}
.tree-arrow.leaf{visibility:hidden}
.tree-label{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tree-num{color:#86909c;font-size:12px;margin-right:2px}
.progress-badge{font-size:11px;padding:1px 5px;border-radius:3px;background:#f2f3f5;color:#86909c;flex-shrink:0}
.progress-badge.p-high{background:#e8f3ff;color:#1a6fe8}
.status-dot{width:7px;height:7px;border-radius:50%;flex-shrink:0}
.dot-green{background:#00b42a}.dot-blue{background:#1a6fe8}.dot-gray{background:#c9cdd4}.dot-orange{background:#ff7d00}
.tree-children{display:none;padding-left:16px}
.tree-children.open{display:block}
.tree-leaf-row{display:flex;align-items:center;gap:6px;padding:6px 12px 6px 8px;color:#4e5969;font-size:13px;cursor:pointer;transition:background .15s}
.tree-leaf-row:hover{background:#f7f8fa}
.tree-leaf-row.active{background:#e6f4ff;color:#1a6fe8}
.right-panel{flex:1;background:#f2f4f7;display:flex;flex-direction:column;overflow:hidden;min-width:0}
.right-empty{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#86909c;gap:12px}
.right-empty svg{color:#c9cdd4}
.right-content{flex:1;overflow-y:auto;padding:20px}
.detail-header{background:#fff;border-radius:8px;padding:16px 20px;margin-bottom:16px;display:flex;align-items:center;gap:12px}
.detail-title{font-size:18px;font-weight:600;color:#1d2129;flex:1}
.status-badge{display:inline-flex;align-items:center;padding:3px 10px;border-radius:4px;font-size:12px;font-weight:500}
.badge-blue{background:#e8f3ff;color:#1a6fe8}
.badge-green{background:#e8ffea;color:#00b42a}
.badge-gray{background:#f2f3f5;color:#86909c}
.badge-orange{background:#fff7e8;color:#ff7d00}
.btn-edit{height:30px;padding:0 14px;border:1px solid #e5e6eb;border-radius:5px;background:#fff;color:#4e5969;font-size:13px;cursor:pointer;display:flex;align-items:center;gap:5px}
.btn-edit:hover{border-color:#1a6fe8;color:#1a6fe8}
.section-card{background:#fff;border-radius:8px;padding:16px 20px;margin-bottom:16px}
.section-title{font-size:14px;font-weight:600;color:#1d2129;margin-bottom:14px;display:flex;align-items:center;justify-content:space-between}
.btn-add-sm{height:26px;padding:0 10px;border:1px solid #e5e6eb;border-radius:4px;background:#fff;color:#4e5969;font-size:12px;cursor:pointer;display:flex;align-items:center;gap:4px}
.btn-add-sm:hover{border-color:#1a6fe8;color:#1a6fe8;background:#e6f4ff}
.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px 20px}
.form-item{display:flex;flex-direction:column;gap:4px}
.form-item.full{grid-column:1/-1}
.form-label{font-size:12px;color:#86909c}
.form-value{font-size:13px;color:#1d2129}
.form-select{height:32px;border:1px solid #e5e6eb;border-radius:5px;padding:0 8px;font-size:13px;color:#1d2129;background:#fff;outline:none;cursor:pointer;width:100%}
.form-select:focus{border-color:#1a6fe8}
.form-textarea{width:100%;min-height:72px;border:1px solid #e5e6eb;border-radius:5px;padding:8px;font-size:13px;color:#1d2129;background:#fff;outline:none;resize:vertical;font-family:inherit}
.form-textarea:focus{border-color:#1a6fe8}
.chain-card{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1px solid #e5e6eb;border-radius:6px;margin-bottom:8px;background:#fafafa}
.chain-name{flex:1;font-size:13px;color:#1d2129;font-weight:500}
.chain-tag{font-size:11px;padding:2px 7px;border-radius:3px;background:#e8f3ff;color:#1a6fe8}
.btn-link{height:26px;padding:0 10px;border:1px solid #e5e6eb;border-radius:4px;background:#fff;color:#4e5969;font-size:12px;cursor:pointer}
.btn-link:hover{border-color:#1a6fe8;color:#1a6fe8}
.btn-unlink{height:26px;padding:0 10px;border:1px solid #e5e6eb;border-radius:4px;background:#fff;color:#86909c;font-size:12px;cursor:pointer}
.btn-unlink:hover{border-color:#f53f3f;color:#f53f3f}
.svc-row{display:flex;align-items:center;gap:10px;padding:8px 12px;border:1px solid #e5e6eb;border-radius:6px;margin-bottom:8px;background:#fafafa}
.svc-name{font-size:13px;color:#1d2129;font-weight:500;flex:1}
.svc-owner{font-size:12px;color:#86909c}
.progress-section{}
.progress-bar-wrap{height:8px;background:#f2f3f5;border-radius:4px;overflow:hidden;margin-bottom:8px}
.progress-bar-fill{height:100%;background:#1a6fe8;border-radius:4px;transition:width .3s}
.progress-label{font-size:12px;color:#86909c;margin-bottom:12px}
.task-list{display:flex;flex-direction:column;gap:6px}
.task-item{display:flex;align-items:center;gap:8px;font-size:13px;color:#4e5969}
.task-item input[type=checkbox]{width:14px;height:14px;accent-color:#1a6fe8;cursor:pointer}
.task-item.done{color:#86909c;text-decoration:line-through}
.context-menu{position:fixed;background:#fff;border:1px solid #e5e6eb;border-radius:6px;box-shadow:0 4px 16px rgba(0,0,0,.12);z-index:999;min-width:160px;padding:4px 0;display:none}
.context-menu.show{display:block}
.ctx-item{padding:8px 16px;font-size:13px;color:#1d2129;cursor:pointer;display:flex;align-items:center;gap:8px}
.ctx-item:hover{background:#f7f8fa;color:#1a6fe8}
.ctx-item.danger{color:#f53f3f}
.ctx-item.danger:hover{background:#fff2f0}
.ctx-divider{height:1px;background:#e5e6eb;margin:4px 0}
.modal-overlay{position:fixed;inset:0;background:rgba(0,0,0,.4);z-index:1000;display:none;align-items:center;justify-content:center}
.modal-overlay.show{display:flex}
.modal{background:#fff;border-radius:8px;width:480px;max-width:90vw;box-shadow:0 8px 32px rgba(0,0,0,.16)}
.modal-header{padding:16px 20px;border-bottom:1px solid #e5e6eb;display:flex;align-items:center;justify-content:space-between}
.modal-title{font-size:15px;font-weight:600;color:#1d2129}
.modal-close{width:28px;height:28px;border:none;background:transparent;cursor:pointer;display:flex;align-items:center;justify-content:center;color:#86909c;border-radius:4px}
.modal-close:hover{background:#f2f4f7;color:#1d2129}
.modal-body{padding:20px}
.modal-footer{padding:12px 20px;border-top:1px solid #e5e6eb;display:flex;justify-content:flex-end;gap:8px}
.mform-item{margin-bottom:14px}
.mform-label{font-size:13px;color:#4e5969;margin-bottom:5px;display:flex;align-items:center;gap:4px}
.mform-label .req{color:#f53f3f}
.mform-input{width:100%;height:34px;border:1px solid #e5e6eb;border-radius:5px;padding:0 10px;font-size:13px;color:#1d2129;outline:none;font-family:inherit}
.mform-input:focus{border-color:#1a6fe8}
.mform-input.auto{background:#f7f8fa;color:#86909c}
.mform-select{width:100%;height:34px;border:1px solid #e5e6eb;border-radius:5px;padding:0 10px;font-size:13px;color:#1d2129;outline:none;background:#fff;cursor:pointer;font-family:inherit}
.mform-select:focus{border-color:#1a6fe8}
.mform-textarea{width:100%;min-height:80px;border:1px solid #e5e6eb;border-radius:5px;padding:8px 10px;font-size:13px;color:#1d2129;outline:none;resize:vertical;font-family:inherit}
.mform-textarea:focus{border-color:#1a6fe8}
.btn-primary{height:32px;padding:0 18px;border:none;border-radius:5px;background:#1a6fe8;color:#fff;font-size:13px;cursor:pointer;font-family:inherit}
.btn-primary:hover{background:#1562d6}
.btn-default{height:32px;padding:0 18px;border:1px solid #e5e6eb;border-radius:5px;background:#fff;color:#4e5969;font-size:13px;cursor:pointer;font-family:inherit}
.btn-default:hover{border-color:#1a6fe8;color:#1a6fe8}
::-webkit-scrollbar{width:5px;height:5px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:#e5e6eb;border-radius:3px}
::-webkit-scrollbar-thumb:hover{background:#c9cdd4}
</style>
</head>
<body>"""

with open(OUT, 'w', encoding='utf-8') as f:
    f.write(HTML)
print('Written to', OUT)
