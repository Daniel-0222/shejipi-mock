"""
Data layer for shejipi.com mock site.
All data stored in memory, resettable via init_data().
"""

import random
from datetime import datetime, timedelta


class Obj:
    """Simple object supporting dot-notation access."""
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

    def __getitem__(self, key):
        return getattr(self, key)

    def get(self, key, default=None):
        return getattr(self, key, default)

    def to_dict(self):
        d = {}
        for k, v in self.__dict__.items():
            if isinstance(v, Obj):
                d[k] = v.to_dict()
            elif isinstance(v, list):
                d[k] = [i.to_dict() if isinstance(i, Obj) else i for i in v]
            elif isinstance(v, datetime):
                d[k] = v.isoformat()
            else:
                d[k] = v
        return d


# ─── Global state ─────────────────────────────────────────────
categories = []
authors = []
tags = []
articles = []
comments = []
competitions = []
users = []

_next_comment_id = 1


def _make_categories():
    data = [
        ("product-design", "产品设计", "探索全球最具创意的产品设计，从工业产品到消费电子，发现改变生活的设计力量。"),
        ("architecture", "建筑设计", "发现世界各地令人惊叹的建筑设计，从住宅到公共空间，感受空间的艺术。"),
        ("fashion", "时尚设计", "追踪最新时尚设计趋势，从高级定制到街头潮流，展现设计与美学的融合。"),
        ("technology", "科技", "关注科技与设计的交汇点，探索智能硬件、人机交互和未来技术的设计创新。"),
        ("creative-life", "创意生活", "发现创意生活方式和设计灵感，从家居装饰到生活美学，让设计点亮日常。"),
        ("visual-design", "视觉设计", "欣赏优秀的视觉设计作品，从平面设计到品牌标识，感受视觉传达的魅力。"),
    ]
    return [Obj(slug=s, name=n, description=d) for s, n, d in data]


def _make_authors():
    data = [
        (1, "林小晨", "资深产品设计师，曾任职于小米、华为设计中心。专注于工业设计与用户体验研究。"),
        (2, "王思远", "建筑设计评论人，毕业于清华大学建筑学院。长期关注可持续建筑与城市设计。"),
        (3, "陈美琪", "时尚设计编辑，曾在《Vogue》中文版工作。热衷于探索东方美学与当代时尚的结合。"),
        (4, "张浩然", "科技与设计跨界探索者，前百度AI交互设计师。关注人工智能时代的设计变革。"),
        (5, "李雨桐", "创意生活博主，室内设计师。致力于推广「设计让生活更美好」的理念。"),
        (6, "赵文轩", "视觉设计师与品牌顾问，为多家知名品牌提供视觉系统设计服务。"),
        (7, "刘诗涵", "工业设计研究员，日本武藏野美术大学硕士。专注于可持续设计与材料创新。"),
        (8, "吴天昊", "数字艺术家，擅长将传统文化元素融入现代设计。作品多次在国际设计展展出。"),
        (9, "周雅婷", "UX设计师与设计思维导师，在多所高校教授设计方法论课程。"),
        (10, "黄凯文", "建筑摄影师与设计写作者，用镜头和文字记录当代建筑的美学价值。"),
        (11, "孙若琳", "交互设计师，毕业于中央美术学院。关注无障碍设计与包容性设计。"),
        (12, "郑明哲", "家具设计师与手工艺人，在景德镇创立了自己的设计工作室。"),
    ]
    return [Obj(id=i, name=n, bio=b, avatar=None, article_count=0) for i, n, b in data]


def _make_tags():
    names = [
        "工业设计", "极简主义", "可持续设计", "智能家居", "用户体验",
        "概念设计", "包装设计", "家具设计", "灯具设计", "交通工具",
        "建筑摄影", "室内设计", "景观设计", "城市规划", "绿色建筑",
        "时尚趋势", "面料创新", "配饰设计", "国潮", "高定",
        "人工智能", "机器人", "VR/AR", "智能穿戴", "3D打印",
        "生活美学", "手工艺", "陶瓷", "木工", "编织",
        "品牌设计", "字体设计", "海报设计", "插画", "UI设计",
        "红点奖", "iF设计奖", "IDEA奖", "设计教育", "设计思维",
    ]
    result = []
    for name in names:
        slug = name.lower().replace("/", "-").replace(" ", "-")
        result.append(Obj(name=name, slug=slug))
    return result


def _make_articles(cats, auths, tag_list):
    """Generate 60 realistic Chinese design articles."""
    base_date = datetime(2025, 5, 1)

    article_data = [
        # (title, summary, category_index, author_index, tag_indices, days_ago)
        ('2025红点设计大奖最佳作品赏析：重新定义日常物品',
         '今年的红点设计大奖评选结果揭晓，众多作品从功能性与美学的角度重新定义了我们日常使用的物品。本文精选了最具代表性的获奖作品进行深度解读。',
         0, 0, [0, 5, 35], 2),

        ('小米最新概念手机亮相：折叠屏设计的新可能',
         '小米在最新发布会上展示了一款突破性的折叠屏概念手机，采用了全新的铰链结构和屏幕材料，为折叠屏手机的未来发展指明了方向。',
         3, 3, [0, 20, 23], 3),

        ('东京新地标建筑「森之塔」落成：隈研吾又一力作',
         '日本著名建筑师隈研吾设计的「森之塔」在东京正式落成。这座融合了木结构与现代技术的建筑，成为东京新的文化地标。',
         1, 1, [10, 14], 5),

        ('2025春夏巴黎时装周：东方美学的复兴',
         '在今年的巴黎时装周上，多个品牌的设计师从东方传统文化中汲取灵感，将水墨、刺绣、汉服元素融入现代时装设计中。',
         2, 2, [15, 18, 19], 7),

        ('苹果Vision Pro 2发布：空间计算的下一步',
         '苹果发布了第二代Vision Pro头显，在重量、显示效果和交互方式上都有显著提升。这标志着空间计算平台进入了一个新的发展阶段。',
         3, 3, [20, 22, 24], 8),

        ('极简主义厨房设计：少即是多的生活哲学',
         '越来越多的人选择极简主义的厨房设计方案。本文介绍了几个优秀的极简厨房案例，探讨如何在有限的空间中实现功能与美学的平衡。',
         4, 4, [1, 7, 11], 10),

        ('全球最具影响力的50位平面设计师',
         '我们评选出了2025年全球最具影响力的50位平面设计师，他们的作品定义了当代视觉传达的方向和标准。',
         5, 5, [30, 32, 33], 12),

        ('可降解材料在产品包装中的创新应用',
         '随着环保意识的增强，越来越多的品牌开始使用可降解材料进行产品包装设计。本文探讨了几种最新的可降解包装材料和设计方案。',
         0, 6, [2, 6], 14),

        ('安藤忠雄新作：光与混凝土的永恒对话',
         '日本建筑大师安藤忠雄的最新作品在大阪落成。这座美术馆延续了他标志性的清水混凝土风格，通过精心设计的光影效果创造出震撼人心的空间体验。',
         1, 9, [10, 12], 16),

        ('深圳设计周2025：湾区设计力量的崛起',
         '2025深圳设计周盛大开幕，汇集了来自粤港澳大湾区及全球各地的优秀设计作品。本届设计周以「共创未来」为主题，展现了湾区设计力量的蓬勃发展。',
         0, 0, [0, 38, 39], 18),

        ('智能家居3.0时代：全屋智能的设计思考',
         '随着智能家居技术的不断成熟，我们正进入全屋智能的3.0时代。本文从设计角度分析了智能家居系统如何与居住空间更好地融合。',
         3, 3, [3, 4, 20], 20),

        ('日本传统手工艺与现代设计的融合',
         '日本有着深厚的手工艺传统，越来越多的现代设计师开始将这些传统技艺融入当代产品设计中，创造出兼具文化内涵与现代审美的作品。',
         4, 11, [26, 27, 28], 22),

        ('字体设计的艺术：从汉字到拉丁字母',
         '字体设计是视觉传达的基础。本文探讨了汉字字体设计的独特挑战，以及中文字体设计师如何在传统与创新之间寻找平衡。',
         5, 7, [31, 33], 24),

        ('戴森最新无叶风扇：气流动力学的设计革新',
         '戴森发布了新一代无叶风扇，采用了全新的气流倍增技术。这款产品不仅在性能上有显著提升，其极简的外形设计也令人印象深刻。',
         0, 0, [0, 1, 9], 26),

        ('城市微更新：小空间大变革的设计实践',
         '城市微更新正成为中国城市设计的新趋势。本文介绍了几个成功的城市微更新项目，展示了如何通过小规模的设计介入改善城市生活品质。',
         1, 1, [12, 13], 28),

        ('可持续时尚：环保面料的创新之路',
         '可持续时尚不再是小众话题。越来越多的品牌开始采用环保面料和可持续生产方式，本文介绍了时尚行业中最前沿的环保材料创新。',
         2, 2, [2, 16, 15], 30),

        ('AI驱动的设计工具：设计师的新伙伴',
         '人工智能正在改变设计行业的工作方式。从AI辅助绘图到自动化排版，本文盘点了最值得关注的AI设计工具和它们对设计流程的影响。',
         3, 8, [20, 34, 39], 32),

        ('北欧风格家居的中国式演绎',
         '北欧简约风格在中国广受欢迎，但简单的复制并不能满足中国家庭的实际需求。本文探讨了如何将北欧设计理念与中国居住文化相结合。',
         4, 4, [7, 11, 25], 34),

        ('2025年度最佳海报设计作品集',
         '我们精选了过去一年中最具视觉冲击力和创意表现力的海报设计作品，涵盖文化活动、商业品牌和社会公益等多个领域。',
         5, 5, [32, 33, 30], 36),

        ('竹材在现代家具设计中的应用',
         '竹子作为一种可再生材料，在家具设计中展现出独特的美学价值和环保优势。本文介绍了几位利用竹材进行创新家具设计的设计师和他们的作品。',
         0, 11, [2, 7, 28], 38),

        ('BIG建筑事务所最新项目：漂浮城市构想',
         '丹麦建筑事务所BIG公布了一个大胆的漂浮城市设计方案，旨在应对海平面上升带来的挑战。这个项目重新定义了人类与海洋的关系。',
         1, 9, [5, 13, 14], 40),

        ('国潮设计的崛起：中国传统元素的当代表达',
         '国潮设计近年来在中国掀起了一股热潮。从服装到日用品，越来越多的设计师将中国传统文化元素与现代设计语言相结合，创造出独特的文化产品。',
         2, 2, [18, 15, 19], 42),

        ('Tesla Bot人形机器人的设计分析',
         '特斯拉最新展示的人形机器人Optimus在外形设计和运动控制上有了显著进步。本文从工业设计的角度分析这款机器人的设计策略。',
         3, 3, [21, 0, 20], 44),

        ('侘寂美学：不完美中的完美',
         '侘寂(Wabi-sabi)是日本传统美学的核心概念。本文探讨了侘寂美学如何影响现代室内设计，以及如何在居家空间中营造这种独特的美学氛围。',
         4, 4, [25, 11, 27], 46),

        ('信息图表设计的黄金法则',
         '在信息爆炸的时代，如何通过设计将复杂的数据变得简单易懂？本文总结了信息图表设计的核心原则和最佳实践。',
         5, 7, [30, 34], 48),

        ('无印良品2025秋季新品：回归材料本质',
         '无印良品发布了2025秋季产品线，延续了品牌「回归材料本质」的设计哲学。新品系列在材料选择和工艺处理上都有新的突破。',
         0, 6, [0, 1, 2], 50),

        ('扎哈事务所最新博物馆设计方案曝光',
         '扎哈·哈迪德建筑事务所公布了一座新博物馆的设计方案，延续了扎哈标志性的流线型设计语言，同时融入了当地的文化特色。',
         1, 1, [10, 12, 5], 52),

        ('运动鞋设计的演变：从功能到时尚的跨越',
         '运动鞋从单纯的运动装备演变成了时尚文化符号。本文梳理了运动鞋设计的发展历程，分析了设计趋势的变迁。',
         2, 2, [15, 17, 0], 54),

        ('量子计算与设计：探索未来的可能性',
         '量子计算技术的发展可能从根本上改变设计工具和流程。本文探讨了量子计算对设计行业的潜在影响。',
         3, 8, [20, 39], 56),

        ('旧物改造：让废弃物品焕发新生',
         '旧物改造不仅是一种环保行为，更是一种创意表达。本文介绍了几位擅长旧物改造的设计师和他们的精彩作品。',
         4, 11, [2, 26, 29], 58),

        ('动态品牌标识设计趋势',
         '在数字时代，越来越多的品牌开始采用动态标识设计。这种能够根据不同场景和平台变化的标识系统，正在重新定义品牌视觉传达的方式。',
         5, 5, [30, 34], 60),

        ('宜家2025年度设计报告解读',
         '宜家发布了2025年度设计报告，揭示了全球家居设计的最新趋势。报告指出，可持续性和多功能空间成为今年的两大核心主题。',
         0, 0, [7, 2, 3], 62),

        ('木建筑的复兴：高层木结构建筑的设计突破',
         '木结构建筑正在经历一次复兴。新型工程木材和建造技术的发展使得高层木建筑成为可能，本文介绍了全球几个具有代表性的高层木建筑项目。',
         1, 9, [14, 2, 10], 64),

        ('汉服复兴运动中的现代设计思考',
         '汉服复兴运动在中国持续升温，越来越多的设计师开始探索如何将传统汉服元素与现代生活方式相结合。',
         2, 2, [18, 19], 66),

        ('AR眼镜的交互设计挑战',
         '随着AR眼镜技术的成熟，交互设计面临全新的挑战。如何在有限的视野中呈现信息？如何设计自然的手势交互？本文探讨了这些关键问题。',
         3, 10, [22, 4, 24], 68),

        ('茶道空间设计：东方静谧之美',
         '茶道空间设计是东方文化中独特的设计门类。本文通过几个精选案例，探讨了如何在现代建筑中营造传统茶道空间的静谧氛围。',
         4, 4, [11, 25, 27], 70),

        ('极简主义Logo设计的力量',
         '在信息过载的时代，极简主义的Logo设计反而具有更强的辨识度和传播力。本文分析了几个经典极简Logo的设计精髓。',
         5, 5, [30, 1], 72),

        ('仿生设计：从自然中汲取灵感',
         '大自然是最伟大的设计师。仿生设计通过模仿自然界的形态和功能，创造出兼具美感和实用性的产品。',
         0, 6, [0, 5, 2], 74),

        ('废弃工厂改造为创意园区的设计策略',
         '旧工厂改造是城市更新中的重要课题。本文总结了几种成功的改造策略，分析了如何在保留历史记忆的同时注入新的设计活力。',
         1, 1, [12, 13, 14], 76),

        ('虚拟时尚：数字服装设计的新纪元',
         '元宇宙概念的兴起推动了虚拟时尚的发展。数字服装设计师正在创造只存在于虚拟世界中的时尚作品，开辟了一个全新的设计领域。',
         2, 2, [22, 15, 20], 78),

        ('自动驾驶汽车内饰设计的未来',
         '当驾驶不再需要人类操控，汽车内部空间将如何被重新设计？本文探讨了自动驾驶技术对汽车内饰设计的深远影响。',
         3, 3, [9, 0, 20], 80),

        ('城市阳台花园设计指南',
         '即使在城市的小小阳台上，也能打造出美丽的花园空间。本文提供了实用的阳台花园设计指南，帮助你在有限空间中创造绿色天地。',
         4, 4, [25, 12], 82),

        ('数据可视化设计的美学追求',
         '数据可视化不仅是信息呈现的工具，更是一种艺术表达。本文展示了几个将数据之美发挥到极致的可视化设计项目。',
         5, 7, [30, 34, 33], 84),

        ('儿童家具设计的安全与趣味',
         '儿童家具设计需要在安全性、功能性和趣味性之间找到平衡。本文介绍了几个优秀的儿童家具设计品牌和他们的设计理念。',
         0, 0, [7, 0, 4], 86),

        ('图书馆建筑设计的新趋势',
         '在数字化时代，图书馆的角色正在发生转变，其建筑设计也随之进化。本文介绍了几座新近建成的图书馆，展现了图书馆建筑设计的新方向。',
         1, 9, [10, 12, 13], 88),

        ('色彩心理学在服装设计中的应用',
         '色彩是服装设计中最直观的元素。本文从色彩心理学的角度分析了不同色彩在服装设计中的情感表达和文化含义。',
         2, 2, [15, 16], 90),

        ('5G时代的产品设计思维',
         '5G技术的普及正在改变产品设计的思维方式。更快的连接速度和更低的延迟为产品设计开辟了新的可能性。',
         3, 3, [20, 0, 3], 92),

        ('日式庭院设计的禅意之美',
         '日式庭院以其独特的禅意美学闻名世界。本文介绍了日式庭院设计的核心原则，以及如何在现代住宅中融入这种设计风格。',
         4, 4, [12, 25, 11], 94),

        ('网页设计趋势2025：拥抱新变化',
         '2025年的网页设计趋势呈现出几个显著特征：大胆的排版、沉浸式体验和更智能的交互设计。本文详细分析了这些趋势。',
         5, 10, [34, 30, 4], 96),

        ('模块化家具设计：灵活空间的完美解决方案',
         '模块化家具设计为现代小户型住宅提供了灵活的空间解决方案。本文介绍了几款创新的模块化家具产品和设计理念。',
         0, 6, [7, 0, 1], 98),

        ('废墟之上的新生：震后重建中的建筑设计',
         '自然灾害后的建筑重建不仅是物质层面的修复，更是精神层面的重建。本文探讨了几个震后重建项目中建筑设计师的思考和实践。',
         1, 1, [10, 14, 2], 100),

        ('可穿戴技术与时尚的跨界合作',
         '可穿戴技术正在与时尚设计深度融合。从智能手表到发光纤维面料，科技与时尚的碰撞创造出令人兴奋的跨界产品。',
         2, 2, [24, 16, 20], 102),

        ('机器人外观设计中的情感化表达',
         '随着机器人越来越多地进入日常生活，其外观设计中的情感化表达变得愈发重要。如何让机器人看起来友善而不令人恐惧？',
         3, 10, [21, 0, 4], 104),

        ('手账设计文化：记录生活的艺术',
         '手账(手帳)文化在年轻人中广泛流行。从精美的手账本到各种贴纸和胶带，手账已经成为一种独特的设计文化现象。',
         4, 4, [25, 26, 33], 106),

        ('摄影中的构图设计法则',
         '好的摄影作品离不开精心的构图设计。本文从设计的角度分析了摄影构图中的核心法则，帮助你拍出更具视觉吸引力的照片。',
         5, 7, [10, 33], 108),

        ('环保包装设计的十大创新案例',
         '环保包装设计是当下设计界的热门话题。本文精选了十个最具创新性的环保包装设计案例，展示了可持续设计的无限可能。',
         0, 0, [6, 2, 0], 110),

        ('世界十大最美博物馆建筑',
         '博物馆建筑本身就是一件艺术品。本文盘点了全球十座最具建筑美学价值的博物馆，带你领略建筑设计的极致之美。',
         1, 9, [10, 12], 112),

        ('Z世代的时尚态度与设计语言',
         'Z世代正在重新定义时尚。他们追求个性化、可持续、无性别的时尚理念，对传统时尚产业产生了深远影响。',
         2, 2, [15, 18, 2], 114),

        ('未来交通设计：飞行汽车与超级高铁',
         '未来交通工具的设计充满了想象力。从飞行汽车到超级高铁，设计师们正在为未来的出行方式描绘蓝图。',
         3, 3, [9, 5, 0], 116),

        ('窗户设计的艺术与科学',
         '窗户不仅是建筑的眼睛，更是室内外空间对话的媒介。本文从设计和科技两个维度探讨了现代窗户设计的创新发展。',
         4, 4, [11, 14], 118),

        ('中文排版设计的独特魅力',
         '中文排版设计有着不同于西文的独特规律和美学。本文探讨了中文排版中的关键设计原则和常见问题的解决方案。',
         5, 5, [31, 30], 120),
    ]

    result = []
    for idx, (title, summary, cat_idx, author_idx, tag_idxs, days_ago) in enumerate(article_data):
        article_id = idx + 1
        cat = cats[cat_idx]
        author = auths[author_idx]
        article_tags = [tag_list[i] for i in tag_idxs if i < len(tag_list)]
        created = base_date - timedelta(days=days_ago)

        content = _generate_article_content(title, cat.name)

        result.append(Obj(
            id=article_id,
            title=title,
            summary=summary,
            content=content,
            category=cat,
            author=author,
            tags=article_tags,
            cover_image=None,
            created_at=created,
            view_count=random.randint(100, 5000),
        ))

    # Update author article counts
    for a in auths:
        a.article_count = sum(1 for art in result if art.author.id == a.id)

    return result


def _generate_article_content(title, category_name):
    """Generate realistic multi-paragraph Chinese article content."""
    intros = {
        "产品设计": [
            "在当代产品设计领域，设计师们不断探索着形式与功能之间的微妙平衡。优秀的产品设计不仅要满足用户的基本需求，更要在审美层面给人带来愉悦的体验。",
            "产品设计的核心在于对用户需求的深刻理解。每一个成功的产品背后，都蕴含着设计团队对目标用户群体的深入研究和洞察。",
            "随着消费者审美水平的不断提升，产品设计已经从简单的功能实现转向了全方位的体验设计。材料、工艺、人机工程学等因素都需要被综合考量。",
        ],
        "建筑设计": [
            "建筑是凝固的音乐，是人类文明最直观的物质表达。每一座优秀的建筑都承载着设计师对空间、光影和材料的独特理解。",
            "当代建筑设计正面临着前所未有的挑战和机遇。可持续发展理念的深入人心，使得建筑师们必须在美学追求与环保责任之间寻找平衡点。",
            "建筑设计是一门综合性的艺术，它不仅涉及空间的创造和组织，还需要考虑结构工程、环境影响、文化传承等多重因素。",
        ],
        "时尚设计": [
            "时尚是社会文化的晴雨表，每个时代的时尚趋势都反映着当下人们的价值观和生活态度。",
            "当代时尚设计正在经历一场深刻的变革。可持续性、包容性和数字化成为了重塑时尚产业的三大驱动力。",
            "时尚设计不仅是关于衣物的创作，更是一种文化表达和社会对话。优秀的时尚设计师能够通过作品传递深刻的社会思考。",
        ],
        "科技": [
            "科技与设计的融合正在创造出前所未有的产品体验。在技术日新月异的今天，设计师的角色变得更加重要——他们需要让技术变得易于理解和使用。",
            "人工智能、物联网、增强现实等新兴技术正在从根本上改变设计的方式和可能性。设计师们需要不断学习和适应这些变化。",
            "技术创新为设计开辟了无限的可能性。但真正伟大的科技产品设计，始终将人的需求放在首位。",
        ],
        "创意生活": [
            "创意不仅存在于设计工作室中，它渗透在我们生活的每一个角落。用设计的眼光看待生活，你会发现日常中蕴藏着无穷的美学可能。",
            "生活美学是一种态度，一种对品质和细节的追求。在快节奏的现代生活中，越来越多的人开始关注生活空间和日用物品的设计品质。",
            "创意生活方式的兴起反映了人们对精神生活品质的更高追求。设计在其中扮演着连接物质世界与精神世界的桥梁角色。",
        ],
        "视觉设计": [
            "视觉设计是信息传达的艺术。在这个图像主导的时代，优秀的视觉设计能够跨越语言和文化的障碍，直接触达人们的内心。",
            "从洞穴壁画到数字界面，视觉传达始终是人类最基本的交流方式之一。当代视觉设计师继承了这一古老传统，并用新的技术和理念不断将其推向新的高度。",
            "视觉设计的力量在于它能够在瞬间传递复杂的信息和情感。一个优秀的视觉设计作品，能够让观者在一眼之间便理解其核心信息。",
        ],
    }

    bodies = [
        "从设计理念来看，这个项目体现了几个重要的设计趋势。首先是对用户体验的极致追求——每一个细节都经过反复推敲和用户测试。其次是材料和工艺的创新运用，设计师们不再局限于传统材料，而是大胆地尝试新型材料和制造工艺。第三是可持续性的深度融入，环保不再是设计的附加选项，而是贯穿整个设计过程的核心原则。",
        "值得注意的是，这一设计方向并非凭空出现。它是对近年来社会变化、技术进步和文化演变的综合回应。消费者越来越注重产品的品质和设计感，他们愿意为好的设计支付更高的价格。同时，社交媒体的普及使得优秀的设计作品能够更快速地传播和被认知。",
        "在实际应用层面，这种设计思路带来了显著的改变。产品的使用体验更加流畅自然，空间的利用效率得到了提升，视觉传达也变得更加清晰有力。多位设计专家表示，这种以人为本的设计方法将在未来几年继续深化和发展。",
        "从行业反馈来看，市场对这类设计创新的接受度正在稳步提升。越来越多的企业认识到，好的设计不仅能够提升产品的竞争力，还能够增强品牌的价值和影响力。设计正在从一个辅助性的角色转变为企业战略的核心要素。",
        "展望未来，我们有理由对设计行业的发展保持乐观。技术的进步为设计提供了更多的工具和可能性，社会对设计价值的认知也在不断提升。但同时，设计师也面临着更高的要求——他们需要具备跨学科的知识储备，能够在技术、商业和人文之间找到最佳的平衡点。",
    ]

    intro_pool = intros.get(category_name, intros["产品设计"])
    intro = random.choice(intro_pool)

    selected_bodies = random.sample(bodies, k=random.randint(3, 4))

    paragraphs = [f"<p>{intro}</p>"]
    for b in selected_bodies:
        paragraphs.append(f"<p>{b}</p>")

    return "\n\n".join(paragraphs)


def _make_comments(articles_list):
    """Generate realistic comments for articles."""
    comment_texts = [
        "非常棒的设计！希望能看到更多这样的作品分享。",
        "作为一名设计专业的学生，这篇文章给了我很多启发。",
        "设计细节处理得非常到位，特别是材料的选择很有讲究。",
        "这个设计理念很超前，期待能够尽快投入市场。",
        "看了这篇文章，感觉设计的力量真的可以改变生活。",
        "色彩搭配非常舒服，有一种高级感。",
        "功能性和美观性兼具，这才是好设计应该有的样子。",
        "请问这个设计有没有考虑到老年人的使用需求？",
        "最近正在做类似的项目，这篇文章对我帮助很大。",
        "极简主义是我一直追求的设计风格，这篇文章说到我心里了。",
        "建筑设计中光影的运用真的很重要，文中的案例很说明问题。",
        "可持续设计是未来的大趋势，希望更多的设计师能够重视。",
        "这个案例的用户调研做得很扎实，值得我们学习。",
        "如果能加入更多的实际案例分析就更好了。",
        "分享给了我的设计团队，大家都觉得很有参考价值。",
        "每次看到好的设计作品都会感到兴奋，这就是设计的魅力。",
        "关于这个设计方案的成本控制方面有没有更多信息？",
        "从东方美学的角度来看，这个设计确实有独特的文化内涵。",
        "技术与设计的结合越来越紧密了，作为设计师需要不断学习。",
        "这篇文章写得很好，深入浅出，适合各个层次的读者。",
        "看完之后对这个设计领域有了全新的认识。",
        "精彩！希望能经常看到这样高质量的内容。",
        "图文并茂，分析透彻，感谢作者的用心创作。",
        "这种设计思维值得在更广泛的领域推广应用。",
        "作者对行业趋势的把握很准确，期待后续的深度报道。",
    ]

    commenter_names = [
        "设计小白", "创意达人", "建筑爱好者", "艺术探索者", "科技宅",
        "美学追求者", "产品经理小王", "设计师阿强", "视觉控", "灵感收集者",
        "城市观察者", "生活美学家", "材料研究员", "交互设计师小刘", "手艺人老张",
    ]

    result = []
    comment_id = 1
    base_date = datetime(2025, 5, 1)

    for art in articles_list:
        n_comments = random.randint(1, 6)
        for _ in range(n_comments):
            days_offset = random.randint(0, 30)
            hours_offset = random.randint(0, 23)
            result.append(Obj(
                id=comment_id,
                article_id=art.id,
                author_name=random.choice(commenter_names),
                content=random.choice(comment_texts),
                created_at=art.created_at + timedelta(days=days_offset, hours=hours_offset),
                like_count=random.randint(0, 20),
            ))
            comment_id += 1

    return result, comment_id


def _make_competitions():
    data = [
        {
            "id": 1,
            "title": "2025全球可持续设计大赛",
            "description": "<p>全球可持续设计大赛旨在鼓励设计师们以可持续发展为核心理念，创造出既美观又环保的设计作品。大赛面向全球设计师开放，无论你是学生还是职业设计师，都可以参加。</p><p>本届大赛以「重塑未来」为主题，鼓励参赛者从材料创新、循环设计、社会影响等多个维度思考设计如何为可持续发展做出贡献。</p>",
            "organizer": "国际设计协会 (IDA)",
            "deadline": datetime(2025, 8, 30),
            "status": "ongoing",
            "prize": "总奖金 ¥500,000",
            "cover_image": None,
            "rules": "<p>1. 参赛作品必须为原创设计<br>2. 每位参赛者最多提交3件作品<br>3. 作品需包含设计说明、效果图和可持续性分析<br>4. 提交截止后不可修改</p>",
            "timeline": [
                {"date": "2025年3月1日", "description": "报名开始"},
                {"date": "2025年6月30日", "description": "作品提交截止"},
                {"date": "2025年7月-8月", "description": "专家评审"},
                {"date": "2025年8月30日", "description": "结果公布"},
            ],
            "website": "#",
            "category": "综合设计",
        },
        {
            "id": 2,
            "title": "中国青年建筑师设计竞赛",
            "description": "<p>中国青年建筑师设计竞赛致力于发现和培养中国建筑设计的新锐力量。竞赛面向35岁以下的中国青年建筑师和建筑学专业学生。</p><p>本届竞赛聚焦「乡村振兴中的建筑设计」这一主题，期望参赛者能够为中国乡村的未来发展提供创新的建筑设计方案。</p>",
            "organizer": "中国建筑学会",
            "deadline": datetime(2025, 10, 15),
            "status": "ongoing",
            "prize": "一等奖 ¥100,000 + 实习机会",
            "cover_image": None,
            "rules": "<p>1. 参赛者年龄不超过35周岁<br>2. 中国国籍或在中国学习/工作<br>3. 作品需包含图纸、模型照片和设计陈述<br>4. 团队参赛不超过3人</p>",
            "timeline": [
                {"date": "2025年4月15日", "description": "竞赛发布"},
                {"date": "2025年10月15日", "description": "提交截止"},
                {"date": "2025年11月", "description": "评审"},
                {"date": "2025年12月", "description": "颁奖典礼"},
            ],
            "website": "#",
            "category": "建筑设计",
        },
        {
            "id": 3,
            "title": "亚洲学生包装设计大赛",
            "description": "<p>亚洲学生包装设计大赛是亚太地区规模最大的学生包装设计赛事之一。大赛旨在激发亚洲设计院校学生的创意潜能，推动包装设计教育的发展。</p><p>本届大赛与多家知名品牌合作，提供真实的设计课题，让学生有机会将课堂所学应用于实际商业项目。</p>",
            "organizer": "亚洲包装设计协会",
            "deadline": datetime(2025, 7, 1),
            "status": "upcoming",
            "prize": "金奖 ¥50,000 + 品牌实习",
            "cover_image": None,
            "rules": "<p>1. 仅限在校学生参加<br>2. 亚太地区设计院校学生<br>3. 作品类别：食品包装、日化包装、概念包装<br>4. 需提交实物模型或3D渲染图</p>",
            "timeline": [
                {"date": "2025年5月1日", "description": "报名开始"},
                {"date": "2025年7月1日", "description": "提交截止"},
                {"date": "2025年8月", "description": "线上初审"},
                {"date": "2025年9月", "description": "决赛答辩"},
            ],
            "website": "#",
            "category": "包装设计",
        },
        {
            "id": 4,
            "title": "2024国际家具设计大赛",
            "description": "<p>国际家具设计大赛已成功举办了十五届，是全球家具设计领域最具权威性的赛事之一。上一届大赛共收到来自60多个国家和地区的超过5000件参赛作品。</p>",
            "organizer": "米兰家具展组委会",
            "deadline": datetime(2024, 12, 31),
            "status": "ended",
            "prize": "大奖 €30,000 + 米兰展览机会",
            "cover_image": None,
            "rules": "<p>1. 面向全球设计师开放<br>2. 参赛作品需为可量产的家具设计<br>3. 需提交1:1实物模型或可操作原型</p>",
            "timeline": [
                {"date": "2024年6月", "description": "报名开始"},
                {"date": "2024年12月31日", "description": "提交截止"},
                {"date": "2025年2月", "description": "评审完成"},
                {"date": "2025年4月", "description": "颁奖（米兰家具展）"},
            ],
            "website": "#",
            "category": "家具设计",
        },
    ]
    return [Obj(**d) for d in data]


def _make_users():
    return [
        Obj(id=1, name="测试用户", email="test@shejipi.com", password="123456", is_authenticated=False),
        Obj(id=2, name="设计爱好者", email="design@shejipi.com", password="123456", is_authenticated=False),
        Obj(id=3, name="管理员", email="admin@shejipi.com", password="admin123", is_authenticated=False),
    ]


# ─── Pagination helper ────────────────────────────────────────

class Pagination:
    def __init__(self, items, page, per_page, total):
        self.items = items
        self.page = page
        self.per_page = per_page
        self.total = total
        self.pages = max(1, (total + per_page - 1) // per_page)
        self.has_prev = page > 1
        self.has_next = page < self.pages
        self.prev_num = page - 1 if self.has_prev else None
        self.next_num = page + 1 if self.has_next else None

    def iter_pages(self, left_edge=2, left_current=2, right_current=3, right_edge=2):
        last = 0
        for num in range(1, self.pages + 1):
            if (num <= left_edge or
                (self.page - left_current <= num <= self.page + right_current) or
                num > self.pages - right_edge):
                if last + 1 != num:
                    yield None
                yield num
                last = num


def paginate(items_list, page, per_page=12):
    page = max(1, page)
    total = len(items_list)
    start = (page - 1) * per_page
    end = start + per_page
    page_items = items_list[start:end]
    return page_items, Pagination(page_items, page, per_page, total)


# ─── Search ───────────────────────────────────────────────────

def search_articles(query, category_slug=None):
    """Search articles by keyword in title, summary, content. Optionally filter by category."""
    if not query:
        return []
    query_lower = query.lower()
    results = []
    for art in articles:
        if category_slug and art.category.slug != category_slug:
            continue
        if (query_lower in art.title.lower() or
                query_lower in art.summary.lower() or
                query_lower in art.content.lower()):
            results.append(art)
    return results


def get_articles_by_category(slug):
    return [a for a in articles if a.category.slug == slug]


def get_articles_by_tag(tag_slug):
    return [a for a in articles if any(t.slug == tag_slug for t in a.tags)]


def get_articles_by_author(author_id):
    return [a for a in articles if a.author.id == author_id]


def get_article(article_id):
    for a in articles:
        if a.id == article_id:
            return a
    return None


def get_author(author_id):
    for a in authors:
        if a.id == author_id:
            return a
    return None


def get_tag(tag_slug):
    for t in tags:
        if t.slug == tag_slug:
            return t
    return None


def get_category(slug):
    for c in categories:
        if c.slug == slug:
            return c
    return None


def get_competition(comp_id):
    for c in competitions:
        if c.id == comp_id:
            return c
    return None


def get_comments_for_article(article_id):
    return sorted(
        [c for c in comments if c.article_id == article_id],
        key=lambda c: c.created_at,
        reverse=True,
    )


def get_trending_articles(n=5):
    return sorted(articles, key=lambda a: a.view_count, reverse=True)[:n]


def get_related_articles(article, n=4):
    same_cat = [a for a in articles if a.category.slug == article.category.slug and a.id != article.id]
    random.shuffle(same_cat)
    return same_cat[:n]


def add_comment(article_id, author_name, content):
    global _next_comment_id
    c = Obj(
        id=_next_comment_id,
        article_id=article_id,
        author_name=author_name,
        content=content,
        created_at=datetime.now(),
        like_count=0,
    )
    comments.append(c)
    _next_comment_id += 1
    return c


def like_comment(comment_id):
    for c in comments:
        if c.id == comment_id:
            c.like_count += 1
            return c
    return None


def get_user_by_email(email):
    for u in users:
        if u.email == email:
            return u
    return None


# ─── Init / Reset ─────────────────────────────────────────────

def init_data():
    global categories, authors, tags, articles, comments, competitions, users, _next_comment_id

    random.seed(42)
    categories = _make_categories()
    authors = _make_authors()
    tags = _make_tags()
    articles = _make_articles(categories, authors, tags)
    comments, _next_comment_id = _make_comments(articles)
    competitions = _make_competitions()
    users = _make_users()


def get_state():
    return {
        "article_count": len(articles),
        "comment_count": len(comments),
        "author_count": len(authors),
        "competition_count": len(competitions),
        "user_count": len(users),
        "categories": [c.to_dict() for c in categories],
    }


def seed_data(seed_value=42):
    random.seed(seed_value)
    init_data()
