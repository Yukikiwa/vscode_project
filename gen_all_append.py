
# This file appends remaining functions to gen_all.py
import sys

code = '''

# -- Page 8: 业务仓库 --

def gen_biz_repo():
    rows = [
        ('BC-001','用户注册流程','用户域','电商平台','已发布','tag-green','张三','2026-05-10'),
        ('BC-002','用户登录流程','用户域','电商平台','已发布','tag-green','张三','2026-05-10'),
        ('BC-003','下单流程','订单域','电商平台','已发布','tag-green','李四','2026-05-12'),
        ('BC-004','支付流程','支付域','电商平台','草稿','tag-gray','王五','2026-05-15'),
        ('BC-005','退款流程','支付域','电商平台','草稿','tag-gray','王五','2026-05-16'),
        ('BC-006','商品上架流程','商品域','电商平台','已发布','tag-green','赵六','2026-05-08'),
        ('BC-007','风控决策流程','风控域','金融风控平台','已发布','tag-green','孙七','2026-04-20'),
        ('BC-008','货物追踪流程','物流域','物流管理系统','草稿','tag-gray','周八','2026-05-18'),
    ]
    trows = ''
    for bid,name,domain,proj,st,st_cls,owner,date in rows:
        trows += f'<tr><td style="color:#8c8c8c">{bid}</td><td style="font-weight:500;color:#1677ff">{name}</td><td><span class="tag tag-purple">{domain}</span></td><td>{proj}</td><td><span class="tag {st_cls}">{st}</span></td><td>{owner}</td><td style="color:#8c8c8c">{date}</td><td><button class="btn-link">查看</button><button class="btn-link">引用</button></td></tr>'
    content = f\'\'\'<div class="main-scroll">
<div class="page-header"><div class="page-title">业务仓库</div><button class="btn btn-primary">+ 新增业务链路</button></div>
<div class="toolbar">
  <div class="search-wrap"><svg class="search-icon" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg><input class="search-input" placeholder="搜索业务链路名称"></div>
  <select class="select"><option>全部域</option><option>用户域</option><option>订单域</option><option>支付域</option><option>商品域</option></select>
  <select class="select"><option>全部项目</option><option>电商平台</option><option>金融风控平台</option><option>物流管理系统</option></select>
  <select class="select"><option>全部状态</option><option>已发布</option><option>草稿</option></select>
</div>
<div class="table-wrap"><table class="table"><thead><tr>
  <th style="width:80px">编号</th><th style="width:180px">链路名称</th><th style="width:90px">所属域</th>
  <th style="width:140px">来源项目</th><th style="width:80px">状态</th><th style="width:80px">创建人</th>
  <th style="width:110px">更新时间</th><th style="width:100px">操作</th>
</tr></thead><tbody>{trows}</tbody></table></div>
<div style="display:flex;align-items:center;justify-content:flex-end;margin-top:16px;gap:8px;font-size:13px;color:#8c8c8c">
  共 {len(rows)} 条
  <button class="btn btn-default btn-sm">上一页</button><button class="btn btn-primary btn-sm">1</button><button class="btn btn-default btn-sm">下一页</button>
</div></div>\'\'\'
    html = page_wrap('业务仓库', topbar('repo'), sidebar_repo('biz'), content)
    with open(f'{OUT}/0520-公共仓库-业务仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('✓ 0520-公共仓库-业务仓库.html')


# -- Page 9: 数据仓库 --

def gen_data_repo():
    rows = [
        ('DO-001','User','用户对象','用户域','电商平台','已发布','tag-green',8,'张三','2026-05-10'),
        ('DO-002','Order','订单对象','订单域','电商平台','已发布','tag-green',12,'李四','2026-05-12'),
        ('DO-003','OrderItem','订单明细','订单域','电商平台','已发布','tag-green',6,'李四','2026-05-12'),
        ('DO-004','Payment','支付记录','支付域','电商平台','草稿','tag-gray',7,'王五','2026-05-15'),
        ('DO-005','Product','商品对象','商品域','电商平台','已发布','tag-green',15,'赵六','2026-05-08'),
        ('DO-006','RiskRecord','风控记录','风控域','金融风控平台','已发布','tag-green',10,'孙七','2026-04-20'),
        ('DO-007','Shipment','货运单','物流域','物流管理系统','草稿','tag-gray',9,'周八','2026-05-18'),
    ]
    trows = ''
    for oid,name,desc,domain,proj,st,st_cls,fields,owner,date in rows:
        trows += f'<tr><td style="color:#8c8c8c">{oid}</td><td style="font-weight:500;color:#1677ff">{name}</td><td style="color:#8c8c8c">{desc}</td><td><span class="tag tag-purple">{domain}</span></td><td>{proj}</td><td><span class="tag {st_cls}">{st}</span></td><td style="color:#8c8c8c">{fields}</td><td>{owner}</td><td style="color:#8c8c8c">{date}</td><td><button class="btn-link">查看</button><button class="btn-link">引用</button></td></tr>'
    content = f\'\'\'<div class="main-scroll">
<div class="page-header"><div class="page-title">数据仓库</div><button class="btn btn-primary">+ 新增数据对象</button></div>
<div class="toolbar">
  <div class="search-wrap"><svg class="search-icon" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg><input class="search-input" placeholder="搜索数据对象名称"></div>
  <select class="select"><option>全部域</option><option>用户域</option><option>订单域</option><option>支付域</option><option>商品域</option></select>
  <select class="select"><option>全部项目</option><option>电商平台</option><option>金融风控平台</option><option>物流管理系统</option></select>
  <select class="select"><option>全部状态</option><option>已发布</option><option>草稿</option></select>
</div>
<div class="table-wrap"><table class="table"><thead><tr>
  <th style="width:80px">编号</th><th style="width:120px">对象名称</th><th>描述</th>
  <th style="width:90px">所属域</th><th style="width:140px">来源项目</th><th style="width:80px">状态</th>
  <th style="width:60px">字段数</th><th style="width:80px">创建人</th><th style="width:110px">更新时间</th><th style="width:100px">操作</th>
</tr></thead><tbody>{trows}</tbody></table></div>
<div style="display:flex;align-items:center;justify-content:flex-end;margin-top:16px;gap:8px;font-size:13px;color:#8c8c8c">
  共 {len(rows)} 条
  <button class="btn btn-default btn-sm">上一页</button><button class="btn btn-primary btn-sm">1</button><button class="btn btn-default btn-sm">下一页</button>
</div></div>\'\'\'
    html = page_wrap('数据仓库', topbar('repo'), sidebar_repo('data'), content)
    with open(f'{OUT}/0520-公共仓库-数据仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('✓ 0520-公共仓库-数据仓库.html')


# -- Page 10: 服务仓库 --

def gen_svc_repo():
    rows = [
        ('SVC-001','用户服务','UserService','用户域','电商平台','已发布','tag-green',5,'张三','2026-05-10'),
        ('SVC-002','订单服务','OrderService','订单域','电商平台','已发布','tag-green',6,'李四','2026-05-12'),
        ('SVC-003','支付服务','PaymentService','支付域','电商平台','草稿','tag-gray',4,'王五','2026-05-15'),
        ('SVC-004','商品服务','ProductService','商品域','电商平台','已发布','tag-green',8,'赵六','2026-05-08'),
        ('SVC-005','消息服务','MessageService','基础设施','电商平台','已发布','tag-green',3,'孙七','2026-05-06'),
        ('SVC-006','风控服务','RiskService','风控域','金融风控平台','已发布','tag-green',7,'周八','2026-04-20'),
        ('SVC-007','物流服务','LogisticsService','物流域','物流管理系统','草稿','tag-gray',5,'吴九','2026-05-18'),
    ]
    trows = ''
    for sid,name,code,domain,proj,st,st_cls,ops,owner,date in rows:
        trows += f'<tr><td style="color:#8c8c8c">{sid}</td><td style="font-weight:500;color:#1677ff">{name}</td><td style="font-family:monospace;font-size:12px;color:#8c8c8c">{code}</td><td><span class="tag tag-purple">{domain}</span></td><td>{proj}</td><td><span class="tag {st_cls}">{st}</span></td><td style="color:#8c8c8c">{ops}</td><td>{owner}</td><td style="color:#8c8c8c">{date}</td><td><button class="btn-link">查看</button><button class="btn-link">引用</button></td></tr>'
    content = f\'\'\'<div class="main-scroll">
<div class="page-header"><div class="page-title">服务仓库</div><button class="btn btn-primary">+ 新增服务</button></div>
<div class="toolbar">
  <div class="search-wrap"><svg class="search-icon" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8c8c8c" stroke-width="1.5"><circle cx="6" cy="6" r="4"/><path d="M10 10l2.5 2.5"/></svg><input class="search-input" placeholder="搜索服务名称"></div>
  <select class="select"><option>全部域</option><option>用户域</option><option>订单域</option><option>支付域</option><option>商品域</option></select>
  <select class="select"><option>全部项目</option><option>电商平台</option><option>金融风控平台</option><option>物流管理系统</option></select>
  <select class="select"><option>全部状态</option><option>已发布</option><option>草稿</option></select>
</div>
<div class="table-wrap"><table class="table"><thead><tr>
  <th style="width:80px">编号</th><th style="width:120px">服务名称</th><th style="width:160px">服务标识</th>
  <th style="width:90px">所属域</th><th style="width:140px">来源项目</th><th style="width:80px">状态</th>
  <th style="width:60px">操作数</th><th style="width:80px">创建人</th><th style="width:110px">更新时间</th><th style="width:100px">操作</th>
</tr></thead><tbody>{trows}</tbody></table></div>
<div style="display:flex;align-items:center;justify-content:flex-end;margin-top:16px;gap:8px;font-size:13px;color:#8c8c8c">
  共 {len(rows)} 条
  <button class="btn btn-default btn-sm">上一页</button><button class="btn btn-primary btn-sm">1</button><button class="btn btn-default btn-sm">下一页</button>
</div></div>\'\'\'
    html = page_wrap('服务仓库', topbar('repo'), sidebar_repo('svc'), content)
    with open(f'{OUT}/0520-公共仓库-服务仓库.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('✓ 0520-公共仓库-服务仓库.html')


# -- main --

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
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
    print('\\nAll done.')
'''

with open('d:/vscode_project/gen_all.py', 'a', encoding='utf-8') as f:
    f.write(code)
print('appended')
