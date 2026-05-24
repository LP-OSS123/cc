"""预装 90 道网红家常菜数据"""

DISHES = [
    # ═══════════════════ 1. 经典荤菜 (12 道) ═══════════════════
    {
        "name": "红烧肉", "category": "classic_meat", "flavor": "咸甜",
        "ingredients": ["五花肉", "冰糖", "生抽", "老抽", "八角", "桂皮", "姜", "葱", "料酒"],
        "difficulty": "medium", "description": "色泽红亮、肥而不腻的国民硬菜，配米饭一绝"
    },
    {
        "name": "糖醋排骨", "category": "classic_meat", "flavor": "酸甜",
        "ingredients": ["猪小排", "白糖", "醋", "生抽", "料酒", "姜", "淀粉"],
        "difficulty": "medium", "description": "酸甜可口、骨香肉嫩，小孩最爱"
    },
    {
        "name": "鱼香肉丝", "category": "classic_meat", "flavor": "酸甜微辣",
        "ingredients": ["猪里脊", "木耳", "胡萝卜", "青椒", "郫县豆瓣酱", "醋", "糖", "葱", "姜", "蒜"],
        "difficulty": "medium", "description": "川菜经典，酸甜微辣复合味型，超级下饭"
    },
    {
        "name": "宫保鸡丁", "category": "classic_meat", "flavor": "麻辣",
        "ingredients": ["鸡胸肉", "花生米", "花椒", "干辣椒", "葱", "姜", "蒜", "生抽", "醋", "糖"],
        "difficulty": "easy", "description": "麻辣鲜香、鸡肉滑嫩配脆花生，国际知名度最高的中国菜之一"
    },
    {
        "name": "回锅肉", "category": "classic_meat", "flavor": "香辣",
        "ingredients": ["五花肉", "蒜苗", "豆瓣酱", "豆豉", "青椒", "姜", "料酒"],
        "difficulty": "easy", "description": "肥而不腻、酱香浓郁，川菜之首"
    },
    {
        "name": "东坡肉", "category": "classic_meat", "flavor": "咸甜",
        "ingredients": ["五花肉", "黄酒", "生抽", "老抽", "冰糖", "葱", "姜"],
        "difficulty": "hard", "description": "慢火细炖的杭帮名菜，色泽红亮入口即化"
    },
    {
        "name": "梅菜扣肉", "category": "classic_meat", "flavor": "咸香",
        "ingredients": ["五花肉", "梅干菜", "生抽", "老抽", "糖", "姜", "料酒"],
        "difficulty": "hard", "description": "客家名菜，梅干菜吸收肉汁后比肉还好吃"
    },
    {
        "name": "粉蒸排骨", "category": "classic_meat", "flavor": "咸香",
        "ingredients": ["排骨", "蒸肉米粉", "豆瓣酱", "生抽", "料酒", "姜", "蒜"],
        "difficulty": "easy", "description": "肉烂粉糯，蒸出来的健康美味"
    },
    {
        "name": "红烧排骨", "category": "classic_meat", "flavor": "咸甜",
        "ingredients": ["排骨", "生抽", "老抽", "冰糖", "八角", "姜", "葱", "料酒"],
        "difficulty": "easy", "description": "零失败的家常硬菜，连汤汁都能拌饭"
    },
    {
        "name": "土豆烧牛肉", "category": "classic_meat", "flavor": "咸香",
        "ingredients": ["牛肉", "土豆", "胡萝卜", "生抽", "老抽", "八角", "桂皮", "姜", "葱"],
        "difficulty": "medium", "description": "荤素搭配的营养大菜，土豆软糯吸足肉汁"
    },
    {
        "name": "啤酒鸭", "category": "classic_meat", "flavor": "香辣",
        "ingredients": ["鸭肉", "啤酒", "干辣椒", "豆瓣酱", "蒜", "姜", "八角", "桂皮"],
        "difficulty": "medium", "description": "啤酒去腥增香，鸭肉鲜嫩入味"
    },
    {
        "name": "红烧鸡块", "category": "classic_meat", "flavor": "咸香",
        "ingredients": ["鸡腿", "青椒", "生抽", "老抽", "冰糖", "姜", "蒜", "料酒"],
        "difficulty": "easy", "description": "简单快手的家常鸡块，新手也能做大菜"
    },

    # ═══════════════════ 2. 快手小炒 (12 道) ═══════════════════
    {
        "name": "小炒黄牛肉", "category": "quick_stir", "flavor": "香辣",
        "ingredients": ["黄牛肉", "小米辣", "泡椒", "芹菜", "姜", "蒜", "生抽"],
        "difficulty": "medium", "description": "火爆全网的下饭菜，鲜香嫩滑"
    },
    {
        "name": "尖椒炒肉", "category": "quick_stir", "flavor": "香辣",
        "ingredients": ["五花肉", "尖椒", "豆豉", "蒜", "生抽", "老抽", "料酒"],
        "difficulty": "easy", "description": "湖南人最爱的家常菜，辣椒比肉还香"
    },
    {
        "name": "葱爆羊肉", "category": "quick_stir", "flavor": "咸香",
        "ingredients": ["羊肉片", "大葱", "姜", "生抽", "孜然粉", "料酒"],
        "difficulty": "easy", "description": "葱香四溢、羊肉嫩滑，立冬必吃"
    },
    {
        "name": "孜然羊肉", "category": "quick_stir", "flavor": "孜然香",
        "ingredients": ["羊肉", "孜然粉", "辣椒粉", "洋葱", "香菜", "生抽", "姜"],
        "difficulty": "easy", "description": "烧烤风味羊肉，比夜市摊还香"
    },
    {
        "name": "京酱肉丝", "category": "quick_stir", "flavor": "咸甜",
        "ingredients": ["猪里脊", "甜面酱", "大葱", "黄瓜", "豆皮", "生抽", "料酒"],
        "difficulty": "medium", "description": "酱香浓郁，用豆皮卷着吃，精致又有仪式感"
    },
    {
        "name": "木须肉", "category": "quick_stir", "flavor": "清淡",
        "ingredients": ["猪肉", "木耳", "黄花菜", "鸡蛋", "黄瓜", "生抽", "葱", "姜"],
        "difficulty": "easy", "description": "荤素蛋搭配均衡，营养又下饭"
    },
    {
        "name": "腰果西芹炒虾仁", "category": "quick_stir", "flavor": "清淡",
        "ingredients": ["虾仁", "西芹", "腰果", "胡萝卜", "盐", "料酒", "淀粉", "姜"],
        "difficulty": "easy", "description": "网红清爽小炒，口感丰富颜值高"
    },
    {
        "name": "蒜苔炒肉", "category": "quick_stir", "flavor": "咸香",
        "ingredients": ["蒜苔", "猪肉", "生抽", "老抽", "姜", "蒜", "料酒"],
        "difficulty": "easy", "description": "蒜苔爽脆肉丝滑嫩，冰箱常备菜"
    },
    {
        "name": "芹菜香干炒肉", "category": "quick_stir", "flavor": "咸香",
        "ingredients": ["芹菜", "香干", "猪肉", "生抽", "蒜", "干辣椒"],
        "difficulty": "easy", "description": "十分钟搞定的下饭小炒"
    },
    {
        "name": "洋葱炒肉", "category": "quick_stir", "flavor": "咸香",
        "ingredients": ["洋葱", "猪肉", "青椒", "生抽", "老抽", "姜", "料酒"],
        "difficulty": "easy", "description": "快手家常菜，洋葱炒软后甜嫩多汁"
    },
    {
        "name": "豆角焖肉", "category": "quick_stir", "flavor": "咸香",
        "ingredients": ["豆角", "五花肉", "生抽", "老抽", "蒜", "姜", "八角"],
        "difficulty": "easy", "description": "北方经典家常菜，豆角比肉还好吃"
    },
    {
        "name": "双椒鸡丁", "category": "quick_stir", "flavor": "麻辣",
        "ingredients": ["鸡胸肉", "青椒", "红椒", "花椒", "干辣椒", "生抽", "姜", "蒜"],
        "difficulty": "easy", "description": "鲜辣香嫩，三碗饭起步的下饭神菜"
    },

    # ═══════════════════ 3. 素菜时蔬 (12 道) ═══════════════════
    {
        "name": "地三鲜", "category": "vegetable", "flavor": "咸香",
        "ingredients": ["土豆", "茄子", "青椒", "生抽", "老抽", "糖", "葱", "蒜"],
        "difficulty": "medium", "description": "东北神菜，三样最普通的蔬菜做出不普通的味道"
    },
    {
        "name": "干煸四季豆", "category": "vegetable", "flavor": "香辣",
        "ingredients": ["四季豆", "猪肉末", "干辣椒", "花椒", "芽菜", "生抽", "蒜"],
        "difficulty": "medium", "description": "外皮微焦内里软嫩，配米饭绝了"
    },
    {
        "name": "番茄炒蛋", "category": "vegetable", "flavor": "酸甜",
        "ingredients": ["番茄", "鸡蛋", "糖", "盐", "葱"],
        "difficulty": "easy", "description": "国民家常第一菜，红的黄的拌饭最香甜"
    },
    {
        "name": "家常豆腐", "category": "vegetable", "flavor": "微辣",
        "ingredients": ["老豆腐", "猪肉片", "豆瓣酱", "青椒", "木耳", "生抽", "蒜"],
        "difficulty": "easy", "description": "外焦里嫩，比肉还香的豆腐做法"
    },
    {
        "name": "手撕包菜", "category": "vegetable", "flavor": "香辣",
        "ingredients": ["包菜", "干辣椒", "花椒", "五花肉", "生抽", "醋", "蒜"],
        "difficulty": "easy", "description": "酸辣爽脆，快手又下饭"
    },
    {
        "name": "酸辣土豆丝", "category": "vegetable", "flavor": "酸辣",
        "ingredients": ["土豆", "干辣椒", "花椒", "醋", "盐", "葱", "蒜"],
        "difficulty": "easy", "description": "3 元成本的国民菜，清脆酸辣百吃不厌"
    },
    {
        "name": "麻婆豆腐", "category": "vegetable", "flavor": "麻辣",
        "ingredients": ["嫩豆腐", "猪肉末", "郫县豆瓣酱", "花椒粉", "豆豉", "蒜", "葱"],
        "difficulty": "easy", "description": "麻辣烫香酥嫩鲜，川菜走向世界的名片"
    },
    {
        "name": "蒜蓉西兰花", "category": "vegetable", "flavor": "清淡",
        "ingredients": ["西兰花", "蒜", "蚝油", "盐"],
        "difficulty": "easy", "description": "简单调味就能激发蔬菜本味，健康低卡"
    },
    {
        "name": "蚝油生菜", "category": "vegetable", "flavor": "咸鲜",
        "ingredients": ["生菜", "蚝油", "蒜", "生抽"],
        "difficulty": "easy", "description": "焯一下淋上蚝油汁，3 分钟端上桌"
    },
    {
        "name": "醋溜白菜", "category": "vegetable", "flavor": "酸辣",
        "ingredients": ["大白菜", "干辣椒", "花椒", "醋", "生抽", "蒜"],
        "difficulty": "easy", "description": "醋香扑鼻脆嫩爽口，北方冬天最常吃的菜"
    },
    {
        "name": "虎皮青椒", "category": "vegetable", "flavor": "香辣",
        "ingredients": ["青椒", "蒜", "豆豉", "生抽", "醋", "糖"],
        "difficulty": "easy", "description": "青椒煎出虎皮纹，加上酱汁比肉还香"
    },
    {
        "name": "香菇油菜", "category": "vegetable", "flavor": "咸鲜",
        "ingredients": ["油菜", "香菇", "蚝油", "蒜", "淀粉"],
        "difficulty": "easy", "description": "嫩绿的油菜配上滑溜香菇，清爽好吃"
    },

    # ═══════════════════ 4. 凉菜开胃 (10 道) ═══════════════════
    {
        "name": "拍黄瓜", "category": "cold_dish", "flavor": "蒜香酸辣",
        "ingredients": ["黄瓜", "蒜", "醋", "生抽", "辣椒油", "香油", "盐"],
        "difficulty": "easy", "description": "最简单的凉菜，脆嫩爽口解腻神器"
    },
    {
        "name": "凉拌木耳", "category": "cold_dish", "flavor": "酸辣",
        "ingredients": ["黑木耳", "蒜", "醋", "生抽", "辣椒油", "香油", "香菜"],
        "difficulty": "easy", "description": "有嚼劲的黑木耳配上酸辣汁，清肠刮油"
    },
    {
        "name": "口水鸡", "category": "cold_dish", "flavor": "麻辣",
        "ingredients": ["鸡腿", "花椒", "辣椒油", "芝麻酱", "花生碎", "蒜", "生抽", "醋", "糖"],
        "difficulty": "medium", "description": "麻辣鲜香嫩，看着就让人流口水"
    },
    {
        "name": "蒜泥白肉", "category": "cold_dish", "flavor": "蒜香",
        "ingredients": ["五花肉", "蒜", "生抽", "醋", "辣椒油", "黄瓜", "白糖"],
        "difficulty": "medium", "description": "薄得透光的肉片裹上蒜泥，肥而不腻"
    },
    {
        "name": "皮蛋豆腐", "category": "cold_dish", "flavor": "咸鲜",
        "ingredients": ["内酯豆腐", "皮蛋", "生抽", "醋", "香油", "葱", "蒜", "辣椒油"],
        "difficulty": "easy", "description": "嫩豆腐配 Q 弹皮蛋，凉菜中的绝配"
    },
    {
        "name": "凉拌三丝", "category": "cold_dish", "flavor": "酸辣",
        "ingredients": ["土豆", "胡萝卜", "青椒", "醋", "辣椒油", "蒜", "生抽", "香油"],
        "difficulty": "easy", "description": "三色三丝，清爽脆口，颜值与口味并存"
    },
    {
        "name": "老醋花生", "category": "cold_dish", "flavor": "酸甜",
        "ingredients": ["花生米", "醋", "糖", "生抽", "洋葱", "青椒"],
        "difficulty": "easy", "description": "酸甜酥脆，下酒神菜，越吃越香"
    },
    {
        "name": "红油耳丝", "category": "cold_dish", "flavor": "麻辣",
        "ingredients": ["猪耳朵", "红油", "花椒粉", "生抽", "醋", "蒜", "香菜"],
        "difficulty": "medium", "description": "脆骨与软糯的完美组合，红油浇上香麻过瘾"
    },
    {
        "name": "凉拌海带丝", "category": "cold_dish", "flavor": "酸辣",
        "ingredients": ["海带丝", "蒜", "醋", "生抽", "辣椒油", "香油", "芝麻"],
        "difficulty": "easy", "description": "一煮一拌，清爽低卡的小凉菜"
    },
    {
        "name": "香菜拌牛肉", "category": "cold_dish", "flavor": "香辣",
        "ingredients": ["卤牛肉", "香菜", "蒜", "醋", "生抽", "辣椒油", "香油"],
        "difficulty": "easy", "description": "卤牛肉切薄片拌香菜，一筷子停不下"
    },

    # ═══════════════════ 5. 汤羹煲类 (12 道) ═══════════════════
    {
        "name": "酸辣汤", "category": "soup", "flavor": "酸辣",
        "ingredients": ["豆腐", "木耳", "香菇", "鸡蛋", "醋", "白胡椒粉", "淀粉", "火腿丝"],
        "difficulty": "easy", "description": "开胃暖身的经典酸辣汤，冬天来一碗全身热乎"
    },
    {
        "name": "番茄蛋花汤", "category": "soup", "flavor": "酸甜",
        "ingredients": ["番茄", "鸡蛋", "盐", "葱花", "香油"],
        "difficulty": "easy", "description": "3 分钟搞定的基础汤品，每家都有自己的味道"
    },
    {
        "name": "冬瓜排骨汤", "category": "soup", "flavor": "清淡",
        "ingredients": ["排骨", "冬瓜", "姜", "盐", "枸杞", "葱"],
        "difficulty": "medium", "description": "清甜不油腻，夏天消暑神器"
    },
    {
        "name": "紫菜蛋花汤", "category": "soup", "flavor": "咸鲜",
        "ingredients": ["紫菜", "鸡蛋", "虾皮", "盐", "葱", "香油"],
        "difficulty": "easy", "description": "最朴素的汤，却最暖人心"
    },
    {
        "name": "玉米排骨汤", "category": "soup", "flavor": "清甜",
        "ingredients": ["排骨", "玉米", "胡萝卜", "姜", "盐", "葱"],
        "difficulty": "easy", "description": "玉米的甜加上排骨的鲜，汤白肉香"
    },
    {
        "name": "菌菇鸡汤", "category": "soup", "flavor": "鲜美",
        "ingredients": ["鸡", "香菇", "松茸", "红枣", "枸杞", "姜", "盐"],
        "difficulty": "medium", "description": "多种菌菇炖出浓郁鲜汤，营养滋补"
    },
    {
        "name": "萝卜排骨汤", "category": "soup", "flavor": "清甜",
        "ingredients": ["排骨", "白萝卜", "姜", "盐", "枸杞"],
        "difficulty": "easy", "description": "萝卜吸了肉汁比排骨还好吃，老少皆宜"
    },
    {
        "name": "山药排骨汤", "category": "soup", "flavor": "清淡",
        "ingredients": ["排骨", "山药", "胡萝卜", "姜", "盐", "红枣"],
        "difficulty": "easy", "description": "健脾养胃的温润好汤"
    },
    {
        "name": "酸菜鱼汤", "category": "soup", "flavor": "酸辣",
        "ingredients": ["鱼片", "酸菜", "花椒", "干辣椒", "姜", "蒜", "金针菇"],
        "difficulty": "medium", "description": "酸辣鲜美的鱼汤，酸菜比鱼还好吃"
    },
    {
        "name": "豆腐鲫鱼汤", "category": "soup", "flavor": "鲜美",
        "ingredients": ["鲫鱼", "嫩豆腐", "姜", "葱", "盐", "料酒"],
        "difficulty": "medium", "description": "汤白如奶，蛋白质满满的滋补汤"
    },
    {
        "name": "番茄牛腩煲", "category": "soup", "flavor": "酸甜",
        "ingredients": ["牛腩", "番茄", "洋葱", "番茄酱", "姜", "八角"],
        "difficulty": "medium", "description": "酸甜浓郁，牛腩软烂入味，米饭最佳搭档"
    },
    {
        "name": "莲藕排骨汤", "category": "soup", "flavor": "清甜",
        "ingredients": ["排骨", "莲藕", "姜", "花生", "盐"],
        "difficulty": "medium", "description": "湖北人的乡愁，粉糯藕配鲜香排骨"
    },

    # ═══════════════════ 6. 海鲜河鲜 (10 道) ═══════════════════
    {
        "name": "清蒸鲈鱼", "category": "seafood", "flavor": "清淡",
        "ingredients": ["鲈鱼", "姜", "葱", "蒸鱼豉油", "料酒"],
        "difficulty": "medium", "description": "最简单的烹饪方式保留了鱼最鲜美的味道"
    },
    {
        "name": "蒜蓉粉丝虾", "category": "seafood", "flavor": "蒜香",
        "ingredients": ["大虾", "粉丝", "蒜", "生抽", "料酒", "蚝油", "葱"],
        "difficulty": "medium", "description": "蒜香浓郁、虾鲜粉滑，餐桌上的颜值担当"
    },
    {
        "name": "辣炒花蛤", "category": "seafood", "flavor": "香辣",
        "ingredients": ["花蛤", "干辣椒", "姜", "蒜", "豆瓣酱", "生抽", "葱"],
        "difficulty": "easy", "description": "夜市爆款，香辣过瘾，配冰啤酒绝了"
    },
    {
        "name": "红烧带鱼", "category": "seafood", "flavor": "咸香",
        "ingredients": ["带鱼", "生抽", "老抽", "醋", "糖", "姜", "蒜", "葱"],
        "difficulty": "easy", "description": "家的味道，煎过的带鱼外酥里嫩"
    },
    {
        "name": "葱姜炒蟹", "category": "seafood", "flavor": "咸鲜",
        "ingredients": ["螃蟹", "葱", "姜", "料酒", "生抽", "淀粉"],
        "difficulty": "medium", "description": "简单调味就能吊出蟹肉的极致鲜美"
    },
    {
        "name": "油焖大虾", "category": "seafood", "flavor": "咸甜",
        "ingredients": ["大虾", "番茄酱", "生抽", "糖", "料酒", "姜", "葱"],
        "difficulty": "easy", "description": "红亮油润、酸甜可口，年菜必备"
    },
    {
        "name": "剁椒鱼头", "category": "seafood", "flavor": "鲜辣",
        "ingredients": ["胖头鱼头", "剁椒", "姜", "蒜", "蒸鱼豉油", "葱", "料酒"],
        "difficulty": "medium", "description": "湖南名菜，鲜辣开胃，鱼头嫩滑入口即化"
    },
    {
        "name": "水煮鱼片", "category": "seafood", "flavor": "麻辣",
        "ingredients": ["鱼片", "豆芽", "花椒", "干辣椒", "郫县豆瓣酱", "姜", "蒜"],
        "difficulty": "medium", "description": "滚烫红油浇在滑嫩鱼片上，视觉味觉双重震撼"
    },
    {
        "name": "蒜蓉蒸扇贝", "category": "seafood", "flavor": "蒜香",
        "ingredients": ["扇贝", "蒜", "粉丝", "生抽", "蚝油", "葱", "料酒"],
        "difficulty": "medium", "description": "宴客级大菜，蒜蓉是海鲜的灵魂搭档"
    },
    {
        "name": "香煎带鱼", "category": "seafood", "flavor": "咸香",
        "ingredients": ["带鱼", "盐", "姜", "料酒", "面粉"],
        "difficulty": "easy", "description": "外酥里嫩，最简单的做法最朴素的好吃"
    },

    # ═══════════════════ 7. 主食面饭 (10 道) ═══════════════════
    {
        "name": "蛋炒饭", "category": "staple", "flavor": "咸香",
        "ingredients": ["米饭", "鸡蛋", "火腿", "葱", "盐", "生抽"],
        "difficulty": "easy", "description": "检验厨师水平的基本功，粒粒分明锅气十足"
    },
    {
        "name": "葱油拌面", "category": "staple", "flavor": "葱香",
        "ingredients": ["面条", "小葱", "生抽", "老抽", "糖", "油"],
        "difficulty": "easy", "description": "熬一罐葱油，一周都能吃到的快手美味"
    },
    {
        "name": "炸酱面", "category": "staple", "flavor": "咸香",
        "ingredients": ["面条", "五花肉丁", "黄酱", "甜面酱", "黄瓜", "豆芽", "葱", "姜"],
        "difficulty": "medium", "description": "老北京人的灵魂食物，酱香浓郁配菜丰富"
    },
    {
        "name": "扬州炒饭", "category": "staple", "flavor": "咸鲜",
        "ingredients": ["米饭", "虾仁", "火腿", "鸡蛋", "青豆", "胡萝卜", "葱", "盐"],
        "difficulty": "medium", "description": "豪华版炒饭，食材丰富粒粒精彩"
    },
    {
        "name": "阳春面", "category": "staple", "flavor": "清淡",
        "ingredients": ["细面", "猪油", "生抽", "葱", "盐"],
        "difficulty": "easy", "description": "大道至简，一碗清汤面暖到心坎里"
    },
    {
        "name": "炒河粉", "category": "staple", "flavor": "咸香",
        "ingredients": ["河粉", "牛肉", "豆芽", "韭菜", "生抽", "老抽", "蒜"],
        "difficulty": "medium", "description": "广式经典，干香的河粉配上嫩滑牛肉"
    },
    {
        "name": "扁豆焖面", "category": "staple", "flavor": "咸香",
        "ingredients": ["面条", "扁豆", "五花肉", "生抽", "老抽", "蒜", "八角"],
        "difficulty": "medium", "description": "一锅出的北方传统面食，面条吸满汤汁"
    },
    {
        "name": "煎饺", "category": "staple", "flavor": "咸鲜",
        "ingredients": ["饺子", "油", "水", "芝麻", "葱花"],
        "difficulty": "easy", "description": "底部金黄酥脆，内馅鲜美多汁"
    },
    {
        "name": "腊味煲仔饭", "category": "staple", "flavor": "咸香",
        "ingredients": ["大米", "腊肠", "腊肉", "青菜", "生抽", "蚝油", "糖"],
        "difficulty": "medium", "description": "锅巴是灵魂！腊味的油脂浸润每一粒米"
    },
    {
        "name": "黄焖鸡米饭", "category": "staple", "flavor": "咸鲜",
        "ingredients": ["鸡腿", "香菇", "青椒", "生抽", "老抽", "冰糖", "姜", "蒜"],
        "difficulty": "easy", "description": "火遍全国的国民快餐，自己做的更香"
    },

    # ═══════════════════ 8. 网红新品 (12 道) ═══════════════════
    {
        "name": "公瑾爆蛋", "category": "trending", "flavor": "酸甜麻辣",
        "ingredients": ["鸡蛋", "番茄酱", "糖", "醋", "生抽", "小米辣", "豆豉", "老干妈"],
        "difficulty": "easy", "description": "2026 年全网最火家常快手菜！5 分钟复刻，酸甜麻辣下饭极致"
    },
    {
        "name": "可乐鸡翅", "category": "trending", "flavor": "咸甜",
        "ingredients": ["鸡翅", "可乐", "生抽", "老抽", "料酒", "姜"],
        "difficulty": "easy", "description": "小朋友的最爱，零失手零基础硬菜"
    },
    {
        "name": "空气炸锅脆皮鸡翅", "category": "trending", "flavor": "咸香",
        "ingredients": ["鸡翅", "生抽", "蚝油", "奥尔良粉", "面粉", "料酒"],
        "difficulty": "easy", "description": "不用油炸也能做出酥脆外皮，懒人福音"
    },
    {
        "name": "蒜蓉大虾", "category": "trending", "flavor": "蒜香",
        "ingredients": ["大虾", "蒜", "黄油", "生抽", "蚝油", "柠檬"],
        "difficulty": "easy", "description": "剩下的酱汁能征服两碗白米饭"
    },
    {
        "name": "蜜汁鸡腿卷", "category": "trending", "flavor": "咸甜",
        "ingredients": ["鸡腿", "蜂蜜", "生抽", "老抽", "蚝油", "料酒", "蒜"],
        "difficulty": "medium", "description": "颜值与实力并存的家常轻奢菜"
    },
    {
        "name": "蟹柳虾滑卷", "category": "trending", "flavor": "鲜美",
        "ingredients": ["蟹柳", "虾滑", "蛋皮", "紫菜", "沙拉酱"],
        "difficulty": "medium", "description": "童年零食升级版，冷链食材打造的网红款"
    },
    {
        "name": "外婆菜炒蛋", "category": "trending", "flavor": "香辣",
        "ingredients": ["外婆菜", "鸡蛋", "蒜", "干辣椒", "生抽"],
        "difficulty": "easy", "description": "一瓶外婆菜加鸡蛋，3 分钟复刻大厨味道"
    },
    {
        "name": "金汤肥牛", "category": "trending", "flavor": "酸辣",
        "ingredients": ["肥牛", "金针菇", "黄灯笼椒酱", "白醋", "糖", "姜", "蒜"],
        "difficulty": "easy", "description": "酸辣金汤配上滑嫩肥牛，汤都能喝光"
    },
    {
        "name": "黄焖鸡", "category": "trending", "flavor": "咸鲜",
        "ingredients": ["鸡腿", "香菇", "土豆", "生抽", "老抽", "冰糖", "姜", "黄豆酱"],
        "difficulty": "easy", "description": "国民快餐第一名的黄焖鸡，在家复刻更香"
    },
    {
        "name": "酸汤肥牛", "category": "trending", "flavor": "酸辣",
        "ingredients": ["肥牛", "金针菇", "酸汤料", "小米辣", "蒜", "葱"],
        "difficulty": "easy", "description": "川黔风味的酸辣锅物，一筷子暖全身"
    },
    {
        "name": "照烧鸡腿", "category": "trending", "flavor": "咸甜",
        "ingredients": ["鸡腿", "照烧汁", "蜂蜜", "生抽", "料酒", "姜"],
        "difficulty": "easy", "description": "日式经典的完美复刻，鸡皮煎到焦香"
    },
    {
        "name": "孜然土豆火腿丁", "category": "trending", "flavor": "孜然香",
        "ingredients": ["土豆", "火腿肠", "孜然粉", "辣椒粉", "盐", "葱"],
        "difficulty": "easy", "description": "土豆外焦里糯火腿焦香，比烧烤摊还过瘾"
    },
]

# 分类中文名映射
CATEGORY_NAMES = {
    "classic_meat": "经典荤菜",
    "quick_stir": "快手小炒",
    "vegetable": "素菜时蔬",
    "cold_dish": "凉菜开胃",
    "soup": "汤羹煲类",
    "seafood": "海鲜河鲜",
    "staple": "主食面饭",
    "trending": "网红新品",
}


def seed_dishes(conn):
    """将预装菜谱插入数据库"""
    import json
    cursor = conn.cursor()
    for d in DISHES:
        cursor.execute(
            """INSERT INTO dishes (name, category, image_url, flavor, ingredients, difficulty, description)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (
                d["name"],
                d["category"],
                f"/static/images/placeholder.svg",
                d["flavor"],
                json.dumps(d["ingredients"], ensure_ascii=False),
                d["difficulty"],
                d["description"],
            ),
        )
    conn.commit()
    print(f"已导入 {len(DISHES)} 道菜谱")
