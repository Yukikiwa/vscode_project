import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "产品工作流程AI提效分析"

headers = ["#", "流程", "输入", "输出", "AI能否提效", "实践方式", "实战效果", "后续改进"]

data = [
    (1, "需求理解和问题定义",
     "业务方诉求、用户反馈、数据报告、老板指令",
     "问题定义文档、需求背景说明、目标用户与场景描述",
     "✅ 高度适合",
     "将原始诉求投喂AI，用5W1H框架拆解"用户是谁、真实问题是什么、成功标准是什么"",
     "符合预期。能快速暴露模糊需求中的逻辑漏洞，减少理解偏差导致的返工",
     "建立标准prompt模板，输入原始诉求即可输出结构化问题定义草稿"),
    (2, "需求优先级决策",
     "需求列表、业务目标、资源约束、用户价值评估",
     "优先级排序结果、决策依据说明",
     "⚠️ 辅助为主",
     "用AI套RICE/ICE框架打分，或让AI扮演"挑战者"角色质疑排序逻辑",
     "部分符合预期。能整理维度、暴露遗漏因素，但涉及政治判断（老板意志、部门博弈）时无能为力",
     "将历史优先级决策案例喂给AI，形成项目专属决策参考库"),
    (3, "需求池管理",
     "各渠道收集的原始需求、历史backlog、业务目标",
     "去重归类后的需求列表、关联分析报告、定期清理结论",
     "✅ 高度适合",
     "AI辅助需求去重、归类、关联分析；定期让AI扫描backlog标记"过期/低价值/可合并"条目",
     "符合预期。处理大量积压需求时效率提升明显，人工需最终确认清理决策",
     "建立需求录入规范，结合AI自动打标签（功能域/优先级/来源），降低backlog管理成本"),
    (4, "跨部门沟通与对齐",
     "需求背景、各方立场、会议纪要",
     "对齐结论、行动项、责任人",
     "✅ 会前/会后适合",
     "会前：AI生成沟通材料、预判各方关切点；会后：AI整理会议纪要、提取action item",
     "会后整理效果好，节省30-50%时间。会前预判关切点有参考价值但不够精准",
     "录音转文字后接AI整理，形成标准化会议纪要模板"),
    (5, "用户需求深层解读",
     "用户访谈记录、客服反馈、行为数据、问卷结果",
     "用户真实诉求、痛点归因、机会点",
     "✅ 高度适合",
     "将访谈原文/客服log批量投喂AI，提取高频痛点、做情感分析、归类用户诉求",
     "符合预期。处理大量非结构化文本效率提升显著，需人工抽样验证结论准确性",
     "结合用户分层（新/老/高价值），让AI分群输出洞察，避免结论被大多数用户稀释"),
    (6, "需求设计、需求文档撰写",
     "问题定义、用户故事、交互草图、业务规则",
     "PRD、流程图、原型、验收标准",
     "✅ 提效最明显",
     "AI生成PRD初稿→PM修改补充→AI检查逻辑漏洞和边界case；截图生成原型",
     "符合预期。初稿生成速度提升60-70%，但AI容易遗漏业务特殊规则，需人工补充",
     "建立项目专属业务规则知识库，写PRD时自动注入上下文"),
    (7, "需求对齐与评审",
     "PRD初稿、原型",
     "评审意见、修改版PRD、开发可执行文档",
     "✅ 评审前准备适合",
     "评审前让AI扮演开发/测试/运营角色预先提出质疑；生成评审checklist",
     "符合预期。能提前发现20-30%的常见问题，减少评审会上的低质量讨论",
     "积累历史评审意见，训练项目专属的"评审挑战者"prompt"),
    (8, "验收测试与上线确认",
     "验收标准、测试用例、上线checklist",
     "验收报告、上线确认单、缺陷记录",
     "✅ 用例生成适合",
     "AI根据PRD自动生成测试用例和边界case；生成上线checklist",
     "测试用例覆盖率比人工高。但AI不了解系统历史债务，容易漏掉"老坑"",
     "将历史bug记录喂给AI，生成"高风险区域重点测试"提示"),
    (9, "生产问题协调与跟进",
     "报警信息、用户投诉、错误日志",
     "问题定级、处理进展同步、复盘报告",
     "✅ 复盘阶段适合",
     "AI整理事故时间线、生成复盘报告模板；根据问题描述初步判断影响范围",
     "复盘报告生成效果好。实时协调依赖人际关系和即时判断，AI介入空间小",
     "建立问题分级SOP，让AI辅助快速判断是否需要升级处理"),
    (10, "竞品分析",
     "竞品名称、分析维度、截图/文档",
     "竞品对比报告、差异化机会点",
     "✅ 高度适合",
     "AI搜集公开信息做初步框架；截图投喂AI解析交互逻辑；AI生成对比矩阵",
     "符合预期。信息整合速度快，但AI知识有截止日期，最新动态需人工补充",
     "定期更新竞品知识库；AI分析作为骨架，人工补充实际使用体验"),
    (11, "迭代演示视频",
     "新功能录屏、迭代说明",
     "演示视频、配套文案",
     "✅ 文案脚本适合",
     "AI生成演示脚本、旁白文案；AI工具辅助剪辑字幕",
     "文案生成符合预期。视频制作本身仍需人工操作，AI剪辑工具成熟度参差不齐",
     "探索AI自动生成演示视频工具（Loom AI、HeyGen）；建立演示视频模板"),
    (12, "用户手册更新",
     "新功能PRD、旧版手册、截图",
     "更新后的用户手册",
     "✅ 强烈推荐",
     "AI对比新旧PRD差异，定位需更新章节；根据功能描述自动生成操作步骤文案",
     "符合预期。重复性写作提效明显，语言风格一致性比人工更稳定",
     "建立手册写作风格指南喂给AI；探索手册自动发布流程"),
]

# Styles
header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
header_font = Font(name="微软雅黑", bold=True, color="FFFFFF", size=11)
odd_fill = PatternFill(start_color="EBF3FB", end_color="EBF3FB", fill_type="solid")
even_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
cell_font = Font(name="微软雅黑", size=10)
center_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
left_align = Alignment(horizontal="left", vertical="center", wrap_text=True)
thin_border = Border(
    left=Side(style="thin", color="BDD7EE"),
    right=Side(style="thin", color="BDD7EE"),
    top=Side(style="thin", color="BDD7EE"),
    bottom=Side(style="thin", color="BDD7EE"),
)

# Write headers
for col, h in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = center_align
    cell.border = thin_border

# Write data
for row_idx, row_data in enumerate(data, 2):
    fill = odd_fill if row_idx % 2 == 0 else even_fill
    for col_idx, value in enumerate(row_data, 1):
        cell = ws.cell(row=row_idx, column=col_idx, value=value)
        cell.font = cell_font
        cell.fill = fill
        cell.border = thin_border
        cell.alignment = center_align if col_idx in (1, 5) else left_align

# Column widths
col_widths = [4, 18, 28, 28, 14, 38, 38, 38]
for i, width in enumerate(col_widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = width

# Row heights
ws.row_dimensions[1].height = 28
for i in range(2, len(data) + 2):
    ws.row_dimensions[i].height = 72

# Freeze header row
ws.freeze_panes = "A2"

output_path = "D:/AI学习/产品工作流程AI提效分析.xlsx"
wb.save(output_path)
print(f"已保存：{output_path}")
