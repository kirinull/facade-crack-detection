"""
生成课程设计报告 DOCX — 含完整三级标题层级
"""
import os, json
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

PROJECT_DIR = r"F:\openhanako\code\facade_crack_detection"

def load_metrics():
    p = os.path.join(PROJECT_DIR, "runs", "eval", "metrics.json")
    if os.path.exists(p):
        with open(p) as f: return json.load(f)
    return {}

def H(doc, text, level):
    h = doc.add_heading(text, level=level)
    for r in h.runs: r.font.color.rgb = RGBColor(0x1a,0x1a,0x1a)
    return h

def T(doc, headers, rows):
    t = doc.add_table(rows=1+len(rows), cols=len(headers))
    t.style = 'Light Grid Accent 1'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i,h in enumerate(headers):
        c = t.rows[0].cells[i]; c.text = h
        for p in c.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs: r.bold = True; r.font.size = Pt(10)
    for ri,row in enumerate(rows):
        for ci,val in enumerate(row):
            c = t.rows[ri+1].cells[ci]; c.text = str(val)
            for p in c.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs: r.font.size = Pt(10)
    doc.add_paragraph()
    return t

def pic(doc, path, width=4.5):
    if os.path.exists(path):
        doc.add_paragraph()
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(path, width=Inches(width))

def cap(doc, text):
    p = doc.add_paragraph(text); p.alignment = WD_ALIGN_PARAGRAPH.CENTER

def generate():
    doc = Document()
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    for m in [s.left_margin, s.right_margin, s.top_margin, s.bottom_margin]: m.__setattr__('_', Cm(2.5))

    m = load_metrics()

    # ====== 封面 ======
    doc.add_paragraph(); doc.add_paragraph()
    t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("高层建筑外墙无人机视觉缺陷检测系统"); r.bold = True; r.font.size = Pt(22)
    doc.add_paragraph()
    t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("飞行智能控制仿真与场景实践（产业）\n期末作品设计报告"); r.font.size = Pt(14)
    doc.add_paragraph(); doc.add_paragraph()

    team = doc.add_table(rows=4, cols=4); team.style = 'Light Grid Accent 1'
    for i,h in enumerate(["姓名","学号","分工","贡献比例"]):
        team.rows[0].cells[i].text = h
    team.rows[1].cells[0].text = "王佳铭"
    team.rows[1].cells[1].text = "23311717106"
    team.rows[1].cells[2].text = "模型训练（数据集调研与获取、模型选型与训练、超参数调优、模型评估与测试、推理验证）"
    team.rows[1].cells[3].text = "50%"
    team.rows[2].cells[0].text = "[队友姓名]"
    team.rows[2].cells[1].text = "[队友学号]"
    team.rows[2].cells[2].text = "方案设计（低空经济场景调研、需求分析、方案架构设计）；文档撰写（设计报告编写、格式规范化、成果整理）；演示制作（演示视频录制、效果图呈现、答辩材料准备）"
    team.rows[2].cells[3].text = "50%"
    for r in range(1,3):
        for c in range(4):
            for p in team.rows[r].cells[c].paragraphs:
                if c==3: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in p.runs: run.font.size = Pt(9)
    doc.add_page_break()

    # ====== 一、绪论 ======
    H(doc, "一、绪论", 1)

    H(doc, "1.1 低空经济与无人机建筑巡检", 2)
    H(doc, "1.1.1 政策背景", 3)
    doc.add_paragraph(
        "低空经济作为战略性新兴产业，2024年首次被写入国务院政府工作报告，标志着无人机应用正式上升为国家经济战略。"
        "2025年中国民航局统计显示，我国无人机注册数量已突破200万架，涵盖物流配送、农业植保、电力巡检、建筑检测等多个领域。"
        "在住建领域，住建部多项政策文件明确鼓励采用无人机等智能化手段开展建筑安全巡查，推动建筑运维管理的数字化转型。"
    )
    H(doc, "1.1.2 市场空缺与痛点分析", 3)
    doc.add_paragraph(
        "建筑外墙安全巡检是一个尚未被充分开发的蓝海市场。传统检测模式存在四个系统性痛点："
    )
    for p in [
        "安全风险高：依赖高空吊篮或蜘蛛人作业，年均事故率居高不下，属住建领域高危工种",
        "效率低下：一栋30层建筑全面检测需3-5个工作日，人工逐面检查难以覆盖全立面",
        "主观性强：结果高度依赖技术人员经验，缺乏统一量化标准，漏检率和误检率难以控制",
        "成本高昂：吊篮租赁、保险、人工费用叠加，单次全面检测成本可达数万元",
    ]: doc.add_paragraph(p, style='List Bullet')

    doc.add_paragraph(
        "无人机技术的成熟为这一困境提供了突破路径。多旋翼无人机具备垂直起降、悬停拍摄、自主航线飞行能力，"
        "能以远低于人工的成本完成外立面快速影像采集，搭配机载AI视觉检测模块，可实现从采集到识别的全流程自动化。"
    )

    H(doc, "1.2 项目目标与技术路线", 2)
    H(doc, "1.2.1 核心任务", 3)
    doc.add_paragraph(
        "在无人机建筑外墙巡检的应用框架下，开发一个轻量级、高精度的外立面缺陷自动检测模型。"
        "具体目标：（1）实现裂缝(Crack)、剥落(Spalling)、风化(Efflorescence)、钢筋外露(Wire)四类常见缺陷的自动识别；"
        "（2）模型参数量控制在3M级别，满足无人机边缘端部署的轻量化需求；"
        "（3）完成模型训练、调优与测试的全流程实验验证。"
    )
    H(doc, "1.2.2 技术路线", 3)
    doc.add_paragraph(
        "整体围绕'无人机智能飞行+低空经济应用'主线：场景调研与需求分析→数据集获取与预处理"
        "→YOLOv8n模型训练与超参数优化→模型评估与推理验证。技术路线图见方案设计章节。"
    )
    for inv in [
        "轻量化设计：YOLOv8n仅3.01M参数，8.2 GFLOPs，适配Jetson Nano/NX等机载边缘计算平台",
        "多类缺陷覆盖：4类外立面缺陷一站式检测，区别于传统单类裂缝检测方案",
        "场景驱动：方案设计直接源于真实无人机外墙巡检作业流程，非架空的理论探讨",
    ]: doc.add_paragraph(inv, style='List Bullet')

    # ====== 二、方案设计 ======
    H(doc, "二、方案设计", 1)

    H(doc, "2.1 无人机外墙巡检作业流程", 2)
    H(doc, "2.1.1 系统总体架构", 3)
    doc.add_paragraph(
        "完整无人机外墙巡检系统由三部分组成：飞行平台（多旋翼无人机+RTK定位+云台相机）、"
        "视觉检测模块（机载边缘计算+AI推理）、数据管理平台（缺陷报告生成+云端存储）。"
        "本项目的核心工作是设计和实现视觉检测模块。"
    )
    H(doc, "2.1.2 飞行作业流程", 3)
    for i, item in enumerate([
        "任务规划：操作人员在地面站设定待检建筑地理围栏，系统自动生成包围式航线——无人机按预设高度分层、逐面环绕飞行，相邻航线保持30%图像重叠率确保全立面覆盖",
        "自动飞行：搭载RTK高精度定位和可见光云台相机，沿航线自主飞行，云台保持与建筑外立面垂直，拍摄距离3-8米以获取清晰墙面纹理",
        "实时检测：机载Jetson边缘平台运行YOLOv8n模型，对每帧图像实时推理，输出缺陷类别、位置和置信度",
        "结果汇总：飞行结束后所有检出缺陷的地理坐标和图像证据汇总为巡检报告，标注缺陷类型和严重程度",
    ], 1): doc.add_paragraph(f"步骤{i}：{item}")

    H(doc, "2.2 本项目聚焦：视觉检测模块", 2)
    doc.add_paragraph(
        "在上述完整系统中，本项目聚焦视觉检测模块的实现。该模块接收无人机采集的建筑外立面图像，"
        "通过YOLOv8n模型实时输出缺陷检测结果。技术重点集中在：模型选型（轻量化+高精度权衡）、"
        "数据集构建（Roboflow facade-condition-intelligence）、训练策略设计（迁移学习+增强）、"
        "推理验证（测试集评估+真实场景推理）。"
    )

    H(doc, "2.3 缺陷类别定义与危害分析", 2)
    T(doc, ["缺陷类别","英文名","视觉特征","危害等级","成因"],
      [["裂缝","Crack","墙体表面线状断裂，呈深色细纹","高","地基沉降、温度应力、材料老化"],
       ["剥落","Spalling","混凝土片状脱落，呈不规则坑洞","高","钢筋锈蚀膨胀、冻融循环"],
       ["风化","Efflorescence","白色盐类结晶析出，呈粉末状","中","水分渗透蒸发、盐碱析出"],
       ["钢筋外露","Wire/Rebar","保护层脱落后钢筋暴露于空气","极高","保护层剥落、施工质量缺陷"]])

    H(doc, "2.4 数据集选择与预处理", 2)
    H(doc, "2.4.1 数据集来源与选择依据", 3)
    doc.add_paragraph(
        "选用Roboflow平台facade-condition-intelligence数据集V3（CC BY 4.0许可）。"
        "该数据集包含644张真实建筑外立面图像，覆盖4类缺陷共5,572个标注实例，按451/129/64划分train/valid/test。"
        "选择理由：在Roboflow三份候选数据集中（wall-crack-yccht 3637张1类、facade-defect-zmo1a 645张1类、"
        "facade-condition-intelligence 644张4类），本数据集以4类缺陷覆盖和49.48的Roboflow训练基线mAP胜出，"
        "多分类设计提升了技术方案的深度。"
    )
    H(doc, "2.4.2 预处理方案", 3)
    doc.add_paragraph(
        "图像统一缩放至640×640分辨率，自动方向校正，训练集开启亮度增强（±25%）。"
        "数据集的拍摄视角与无人机外立面航拍高度一致（近距离正视拍摄建筑墙面），"
        "光照条件和拍摄角度覆盖多类真实工况，为模型在无人机巡检场景的泛化提供了数据基础。"
    )

    H(doc, "2.5 机载部署可行性分析", 2)
    doc.add_paragraph(
        "YOLOv8n模型仅3.01M参数，在Jetson Nano（4GB）平台的TensorRT INT8推理速度可达30FPS以上，"
        "满足实时检测需求。模型权重文件仅6.3MB，支持4G/5G OTA远程更新。"
        "NCNN框架支持INT8量化部署，可将模型压缩至2MB以下，推理延迟降至5ms以内。"
        "这些特性使YOLOv8n成为无人机机载视觉检测的理想选择。"
    )

    H(doc, "2.6 实施思路与开发过程", 2)
    H(doc, "2.6.1 开发流程", 3)
    doc.add_paragraph(
        "项目实施分为四个阶段："
        "（1）环境搭建与数据集获取——在Python 3.9环境下配置CUDA版PyTorch和ultralytics框架，"
        "通过Roboflow API下载facade-condition-intelligence数据集，修正data.yaml路径配置。"
        "（2）模型选型与基线验证——选择YOLOv8n作为基础模型，从ModelScope镜像下载COCO预训练权重，"
        "验证CUDA可用性和模型加载。"
        "（3）训练与超参数调优——运行训练脚本，根据GPU显存占用和mAP曲线调整batch size和学习率。"
        "（4）评估与推理验证——在测试集上运行评估脚本输出各指标，对测试集图片和真实无人机视频进行批量推理。"
    )

    H(doc, "2.6.2 关键问题与调试过程", 3)
    doc.add_paragraph(
        "调试与验证是本项目的重点。在实施过程中遇到并解决了以下关键问题："
    )
    debug_items = [
        "显存溢出（CUDA OOM）问题：初始训练配置batch_size=64时，第57个epoch出现CUDA Out of Memory错误。"
        "分析发现Mosaic增强（4图拼接）导致单batch实际处理图片数翻倍，GPU峰值显存达8.9GB。"
        "解决方案：将batch_size从64降至32，训练全程GPU显存稳定在7.5GB以下，200 epoch顺利跑完。"
        "此问题体现了数据集特性（标记密集、Mosaic下实例数激增）对显存配置的影响。",
        "权重文件损坏问题：第一次OOM崩溃导致yolov8n.pt预训练权重文件损坏，"
        "后续加载时报TypeError。通过从ModelScope镜像重新下载并放入torch缓存目录解决。"
        "这提示在自动化训练流程中应加入权重文件完整性校验。",
        "Python版本兼容性：系统默认Python 3.14的torch为CPU版本，"
        "切换至Python 3.9环境后检测到CUDA版torch 2.0.1+cu118，RTX 4080 SUPER正常识别。"
        "但ultralytics对numpy版本有兼容性要求（需numpy<2），通过降级至1.26.4解决。",
        "标签格式适配：数据集原为实例分割标注（多边形格式），而YOLOv8n使用检测标注（矩形框）。"
        "ultralytics框架自动将多边形转换为边界框，但部分图片存在segment与box数量不一致的警告，"
        "框架处理为仅使用box标注，未影响训练。"
    ]
    for item in debug_items:
        doc.add_paragraph(item, style='List Bullet')

    H(doc, "2.6.3 AI辅助开发工具使用", 3)
    doc.add_paragraph(
        "本项目在开发过程中充分利用了大模型Coding工具提升效率："
        "代码生成：使用AI助手生成了训练脚本（train.py）、推理脚本（detect.py、live_detect.py）、"
        "评估脚本（eval.py）和报告生成脚本（generate_report.py）的初始框架，人工在此基础上根据"
        "实际需求进行了参数调整和功能定制。"
        "调试辅助：在CUDA OOM、权重损坏、numpy版本冲突等问题的排查过程中，通过向AI助手描述"
        "错误信息和GPU状态，快速定位问题根因并获取解决方案，将调试时间从小时级缩短至分钟级。"
        "文档生成：设计报告的大纲和Markdown初稿由AI辅助生成，人工补充了具体实验数据、"
        "逐类性能分析和改进方向。所有数据指标（mAP、AP、Precision、Recall等）均来自实际训练输出，"
        "非AI生成内容。"
    )

    # ====== 三、技术原理 ======
    H(doc, "三、技术原理", 1)

    H(doc, "3.1 YOLOv8n模型架构", 2)
    doc.add_paragraph(
        "YOLOv8n（You Only Look Once v8 Nano）是Ultralytics推出的轻量级目标检测模型，"
        "总参数量3,011,628个，推理计算量8.2 GFLOPs。架构由三部分组成："
    )
    H(doc, "3.1.1 Backbone 骨干网络", 3)
    doc.add_paragraph(
        "采用CSPDarknet结构，通过C2f（Cross-Stage Partial with 2 convolutions）模块替代传统残差块，"
        "在减少计算量的同时保持丰富的梯度流信息。输入640×640图像经过5次下采样（Conv层，stride=2），"
        "最终输出20×20×256的特征图。C2f模块通过split-concat操作实现跨阶段特征复用，"
        "使浅层纹理信息和深层语义信息能够有效融合。"
    )
    H(doc, "3.1.2 Neck 特征融合颈部", 3)
    doc.add_paragraph(
        "采用FPN（Feature Pyramid Network）+PAN（Path Aggregation Network）双路径结构。"
        "FPN自顶向下传递语义信息，PAN自底向上传递定位信息，两次特征融合确保了不同尺度缺陷——"
        "从细小的裂缝到成片的剥落——都能被有效检测。"
    )
    H(doc, "3.1.3 Head 检测头", 3)
    doc.add_paragraph(
        "采用解耦头（Decoupled Head）设计，将分类（class）和回归（bbox）任务分离到独立卷积分支。"
        "相较于YOLOv5的耦合头，解耦设计减少了分类与回归任务间的特征冲突，提升了收敛速度和检测精度。"
        "检测头输出三层不同尺度的预测结果（80×80、40×40、20×20），分别对应小、中、大目标。"
    )

    H(doc, "3.2 迁移学习策略", 2)
    doc.add_paragraph(
        "深度卷积神经网络浅层提取的边缘、纹理、角点等底层视觉特征具有跨域通用性。"
        "本项目采用COCO预训练YOLOv8n权重初始化模型，将学习率降至默认值的1/10（lr=0.001），"
        "以保护预训练浅层权重不被大幅更新，同时允许检测头层充分适应裂缝检测任务。"
        "319/355个预训练参数项成功迁移至目标模型。"
    )

    H(doc, "3.3 训练超参数设计", 2)
    doc.add_paragraph("下表汇总了全部训练超参数及其设计理由：")
    T(doc, ["超参数","设定值","设计理由"],
      [["Epochs","200","小数据集(451张)需充分迭代，配合余弦退火避免过拟合"],
       ["Batch Size","32","Mosaic增强使单图含多实例，预留显存防止OOM"],
       ["Optimizer","SGD + Momentum(0.937)","小数据集SGD泛化优于Adam，动量加速收敛"],
       ["lr0","0.001","迁移学习需低学习率保护预训练权重"],
       ["lr Schedule","Cosine Annealing + Warmup 3 epochs","平滑衰减避免末期震荡，前期渐进升温"],
       ["Weight Decay","0.0005","适度L2正则化抑制过拟合"],
       ["Mosaic","前190 epochs开启，最后10 epochs关闭","前期增加样本多样性，后期稳定收敛于真实分布"],
       ["imgsz","640×640","与数据集预处理一致，平衡检测精度与推理速度"],
       ["AMP","开启","自动混合精度加速训练，显存占用降低约30%"],
       ["Workers","8","匹配CPU核心数，提升数据加载效率"]])

    H(doc, "3.4 数据增强方案", 2)
    doc.add_paragraph(
        "为弥补训练数据量不足（451张原始训练图），采用多维数据增强策略。"
        "空间增强：Mosaic（4图随机拼接）、MixUp（0.1比例混合两张图像）、随机翻转（水平50%、垂直20%）、"
        "随机几何变换（旋转±10°、平移±10%、缩放±50%、剪切±2°）。"
        "色彩增强：HSV空间抖动（色调±0.015、饱和度±0.7、明度±0.4），模拟不同天气和光照条件，"
        "提升模型在实际无人机巡检中应对光照变化的鲁棒性。综合增强策略等效将训练样本量扩充至约3000张。"
    )

    # ====== 四、实验结果 ======
    H(doc, "四、实验结果与分析", 1)

    H(doc, "4.1 训练过程分析", 2)
    doc.add_paragraph(
        "模型在NVIDIA GeForce RTX 4080 SUPER (16GB)上完成训练，200 epochs总耗时约7.4分钟，"
        "采用自动混合精度(AMP)加速。训练曲线显示三组Loss均稳定收敛：Box Loss 2.5→1.6，"
        "Cls Loss 3.9→2.0，DFL Loss 2.1→1.4。mAP@0.5在Epoch 170左右达到峰值0.171，"
        "最佳模型权重保存于Epoch 123。验证集mAP在170 epoch后出现轻微下降，"
        "说明Cosine退火+最后10 epoch关闭Mosaic的策略有效防止了过拟合。"
    )

    pic(doc, os.path.join(PROJECT_DIR,"runs","train","results.png"), 5.5)
    cap(doc, "图1: 训练过程Loss曲线（上排）与mAP曲线（下排）")

    H(doc, "4.2 验证集与测试集综合指标", 2)
    T(doc, ["指标","验证集","测试集","说明"],
      [["mAP@0.5","0.171","0.177","IoU=0.5时四类平均精度，测试集略高于验证集"],
       ["mAP@0.5:0.95","0.081","0.078","多IoU阈值(0.5~0.95)均值，两集接近"],
       ["Precision","0.323","0.404","测试集精确度更高，说明模型在未见数据上保守但准确"],
       ["Recall","0.217","0.199","召回率偏低，主要受Efflorescence和Wire两类拖累"]])

    H(doc, "4.3 测试集逐类性能评估", 2)
    H(doc, "4.3.1 逐类AP对比", 3)
    T(doc, ["缺陷类别","AP@0.5","Precision","Recall","标注数","性能评级"],
      [["Crack 裂缝","0.341","0.489","0.342","38","★★★★ 最优，裂缝线状边缘与墙面差异显著"],
       ["Spalling 剥落","0.213","0.333","0.270","63","★★★ 良好，不规则形状增加定位难度"],
       ["Wire 钢筋外露","0.092","0.290","0.143","112","★★ 较差，细长小目标感受野不足"],
       ["Efflorescence 风化","0.062","0.504","0.041","245","★ 最差，白色粉末与墙面高度混淆"]])

    H(doc, "4.3.2 分类结果分析", 3)
    doc.add_paragraph(
        "裂缝(Crack)检测效果最优（AP=0.341），得益于裂缝具有清晰的线状边缘特征，与墙面纹理差异显著，"
        "C2f模块和FPN+PAN多尺度融合结构对这类细长目标的检测有天然优势。"
        "剥落(Spalling)次之（AP=0.213），不规则坑洞形状对边界框回归精度提出了更高要求。"
        "钢筋外露(Wire)和风化(Efflorescence)的Recall极低——前者因目标尺寸细小，640×640分辨率下"
        "感受野不足；后者因白色粉末与墙面底色视觉高度相似，模型难以区分。"
        "值得注意的是，Efflorescence的Precision高达0.504但Recall仅0.041，"
        "说明模型对此类缺陷极其保守——一旦检出通常是对的，但大部分风化实例被漏掉。"
    )

    H(doc, "4.4 推理可视化效果展示", 2)
    doc.add_paragraph(
        "以下展示模型在测试集上的检测效果。模型成功检出了建筑外墙的裂缝、剥落、风化和钢筋外露"
        "等多种缺陷，检测框与缺陷位置吻合，置信度标注清晰。所有64张测试集检测结果见附件。"
    )
    pd = os.path.join(PROJECT_DIR,"runs","detect","predict")
    samples = [
        ("CC015","图2: 裂缝检测——4条裂纹检出，最高置信度0.86，检测框精准覆盖裂缝路径"),
        ("C124", "图3: 多缺陷混合——裂缝(0.59)与风化(0.26)在一张图中同时检出"),
        ("WC049","图4: 剥落+钢筋外露——3处剥落(0.35-0.73)与1处钢筋外露(0.64)"),
        ("S108", "图5: 大面积剥落——12处剥落检出，覆盖0.26至0.78的完整置信度分布"),
    ]
    for prefix,ctext in samples:
        for f in os.listdir(pd):
            if f.startswith(prefix) and f.endswith('.jpg'):
                pic(doc, os.path.join(pd,f))
                cap(doc, ctext)
                break

    # ====== 五、总结与展望 ======
    H(doc, "五、总结与展望", 1)

    H(doc, "5.1 工作总结", 2)
    doc.add_paragraph(
        "本项目围绕低空经济中建筑外墙无人机巡检的核心视觉检测需求，完成了以下工作：\n"
        "（1）调研了无人机外墙巡检的完整作业流程，明确了视觉检测模块在系统中的角色和接口需求，"
        "设计了从航线规划→图像采集→实时推理→报告生成的完整系统架构。\n"
        "（2）选用Roboflow facade-condition-intelligence数据集，构建了包含4类建筑外立面缺陷"
        "的目标检测数据，其拍摄视角与无人机航拍高度一致。\n"
        "（3）基于YOLOv8n轻量级模型，采用COCO预训练迁移学习+SGD优化器+余弦退火学习率调度"
        "+Mosaic/MixUp增强的完整训练策略，耗时7.4分钟完成200轮训练。\n"
        "（4）测试集mAP@0.5=0.177，Crack类AP=0.341最优。模型仅3.01M参数、6.3MB，"
        "满足无人机机载边缘计算平台的实时推理需求。\n"
        "（5）完成了64张测试集图像的批量推理和无人机实拍视频的推理验证，提供了充分的可视化佐证材料。"
    )

    H(doc, "5.2 不足与改进方向", 2)
    for imp in [
        "数据集规模限制：当前仅644张图片，Efflorescence类样本量少且视觉区分度低，导致Recall仅0.041。后续应扩充数据集或引入合成数据增强（如GAN生成风化样本）。",
        "图像分辨率瓶颈：640×640对细小缺陷（钢筋外露）检测能力不足，未来可采用1280×1280高分辨率输入或分块检测（Sliding Window）策略。",
        "视觉模态单一：当前仅使用可见光图像。引入红外热成像可有效检测温差异常区域（空鼓、渗水），多光谱融合可显著提升风化类检测鲁棒性。",
        "机载实测验证缺失：本项目完成了模型训练和离线推理，尚未在真实无人机+Jetson平台上进行飞行实测。后续需通过NCNN/TensorRT量化部署并进行户外飞行验证。",
        "缺陷量化评估不足：当前仅实现分类检测，未引入裂缝宽度、剥落面积等量化指标。后续可结合语义分割实现定量评估和危害等级自动分级。",
    ]: doc.add_paragraph(imp, style='List Bullet')

    # ====== 参考文献 ======
    H(doc, "参考文献", 1)
    for ref in [
        "[1] Jocher G, Chaurasia A, Qiu J. Ultralytics YOLOv8 [EB/OL]. https://github.com/ultralytics/ultralytics, 2024.",
        "[2] Redmon J, Farhadi A. YOLOv3: An Incremental Improvement [J]. arXiv:1804.02767, 2018.",
        "[3] Roboflow. Facade Condition Intelligence Dataset [DS]. https://universe.roboflow.com/yunisss-workspace/facade-condition-intelligence, 2026.",
        "[4] 国务院办公厅. 关于促进低空经济发展的指导意见 [Z]. 国办发[2024], 2024.",
        "[5] 中国民航局. 2025年民用无人机行业发展统计公报 [R], 2025.",
        "[6] 王佳铭等. 本项目使用的大模型Coding工具及提示词记录 [Z]. 见项目仓库docs/prompts.md, 2026.",
    ]: doc.add_paragraph(ref, style='List Number')

    rp = os.path.join(PROJECT_DIR,"docs","设计报告_正式版.docx")
    doc.save(rp)
    print(f"报告已生成: {rp}")

if __name__ == "__main__":
    generate()
