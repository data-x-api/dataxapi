# Which values do PGY's creator filters take for category, feature, persona and location? The full list

148 categories, 53 content features, 118 personas and 428 locations: every value category, feature_tag, persona and location of xiaohongshu.pgy.creators.search take, in PGY's own words. A value outside them is refused with a 400 before any charge; a search is $0.04. DataXAPI reads Xiaohongshu (RedNote) with 40+ endpoints, from $0.015 a call; failed calls are free. Trial credit: $0.10, charged at each endpoint’s price.

## Endpoints and prices

| What you get | Endpoint | Price |
|---|---|---|
| Find Xiaohongshu creators on PGY by search terms, by the filters of PGY's creator square, or both: followers, the price of a sponsored note | [`xiaohongshu.pgy.creators.search`](../apis/xiaohongshu/pgy/creators/search.md) | $0.04 a call |
| Get a Xiaohongshu creator's profile on PGY by creator ID: name, handle, location, content categories, followers | [`xiaohongshu.pgy.creators.get`](../apis/xiaohongshu/pgy/creators/get.md) | $0.04 a call |

Errors and timeouts are not charged. Each ID opens its parameters and fields.

## Why keep to the list?

The endpoint checks each value against PGY's dictionary before the call and refuses one outside it with a 400 naming the parameter. The usual slip is a name of one's own, such as 护肤品 for 护肤, or 数码 for 科技数码 or 移动数码.

Category and content feature take a top or a second level; persona any level; location a province or a city. Each takes one value a call.

## Category (category)

美妆, 整体妆容, 唇妆, 眼妆, 美甲, 底妆, 美妆合集, 香水, 美妆其他, 护肤, 面部保养, 面部清洁, 护肤合集, 护肤其他, 个人护理, 头发产品, 身体护理, 口腔护理, 护理其他, 母婴, 母婴日常, 早教, 婴童用品, 婴童洗护, 婴童食品, 婴童时尚, 孕期穿搭, 孕产经验, 产后恢复, 育儿经验, 宝宝才艺, 宝宝写真, 母婴其他, 时尚, 穿搭, 配饰, 发型, 箱包, 鞋靴, 时尚其他, 美食, 美食教程, 美食探店, 美食展示, 美食测评, 吃播, 美食其他, 家居家装, 装修, 家居用品, 花艺园艺, 家居装饰, 家具, 家电, 室内设计, 居家经验, 家居家装其他, 影视综资讯, 动漫, 娱乐资讯, 影视, 民生资讯, 综艺, 影视综其他, 运动健身, 减脂塑形, 滑雪, 滑板, 水上活动, 运动其他, 足球, 篮球, 跑步, 游泳, 宠物, 猫, 狗, 动物其他, 文化艺术, 社科, 文化, 艺术, 文化艺术其他, 兴趣爱好, 绘画, 手工, 阅读, 文具手账, 舞蹈, 兴趣爱好其他, 玩具周边, 生活记录, 接地气生活, 日常片段, 中外生活, 品质生活, 校园生活, 教育, 大学教育, k12教育, 家庭教育, 学习日常, 留学教育, 教育其他, 语言教育, 职场, 职场干货, 职场行业, 职业考试, 职场其他, 情感, 情感知识, 情感日常, 情感其他, 摄影, 人文风光摄影, 摄影技巧, 胶片摄影, 人像摄影, 摄影其他, 游戏, 手机游戏, 主机游戏, 游戏其他, 线下游戏, 科技数码, 移动数码, 玩机攻略, 数码科技其他, 出行旅游, 城市出行, 户外, 旅行, 音乐, 搞笑, 健康养生, 汽车, 用车攻略, 汽车评测, 汽车其他, 婚嫁, 婚礼造型, 婚礼记录, 婚礼经验, 婚礼用品, 商业财经, 素材, 其他

## Content feature (feature_tag)

形式, vlog, 探店, 测评, ootd, 合集, plog, 开箱, 教程, 成分解析, 彩妆试色, 仿妆, 沉浸式, 风格, 韩系, 日系, 欧美风, 氛围感, 纯欲, 甜酷, 复古, 高级感, 校园风, 中性风, 生活方式, 职场生活, 自律生活, 露营徒步, 极简主义, 低脂低卡, 肤质肤色, 油皮, 干皮, 混合肌, 敏感肌, 痘痘肌, 瑕疵皮, 白皮, 黄皮, 皮肤养护, 保湿补水, 美白, 淡斑, 祛黄, 抗氧化, 抗老, 祛皱, 抗炎, 修复, 祛痘祛闭口, 隔离防晒, 控油, 眼部护理

## Persona (persona)

家庭身份, 家庭角色, 妈妈, 萌娃, 爸爸, 奶奶, 出镜人关系, 情侣, 夫妻, 家庭, 闺蜜, 兄弟, 母婴阶段, 备孕中, 孕期中, 0-6个月, 6-12个月, 1-3岁, 3-6岁, 6-12岁, 12岁以上, 职业身份, 传统行业, 工程师, 销售, HR, 互联网, 主播, 运营, 产品经理, 程序员, 教育科研, 学生, 金融法律, 金融从业者, 企业创业, 创业者, 品牌创始人, 公益人, 时尚美妆, 模特, 化妆师, 造型师, 服装设计师, 珠宝设计师, 发型设计师, 食品饮料, 甜点师, 厨师, 咖啡师, 调酒师, 文化传媒, 编辑, 记者, 翻译, 作家, 娱评人, 影评人, 乐评人, 医疗健康, 营养师, 医生, 康复师, 艺术设计, 摄影师, 插画师, 室内设计师, 画家, 平面设计师, 建筑设计师, 非遗传承人, 涂鸦艺术家, 数字艺术家, 影视娱乐, 主持人, 导演, 制片人, 编剧, 经纪人, 真人秀嘉宾, 虚拟偶像, rapper, 运动健身, 教练, 运动员, 舞蹈老师, 专业服务, 空乘, 花艺师, 整理师, 民宿主, 育婴师, 特色背景, 生活背景, 留学背景, 海外华人, 铲屎官, 孕妈, 独居人群, 外国人, 混血儿, 备考经验, 考公过来人, 考研过来人, 法考过来人, 注会过来人, 兴趣爱好, 户外爱好者, 数码爱好者, 手账爱好者, 二次元人群, 汉服爱好者, 手办爱好者, 模型爱好者, 街舞爱好者, 骑行爱好者, 飞盘爱好者, 书法爱好者

## Location (location)

北京, 东城区, 西城区, 朝阳区, 丰台区, 石景山区, 海淀区, 门头沟区, 房山区, 通州区, 顺义区, 昌平区, 大兴区, 怀柔区, 平谷区, 密云区, 延庆区, 天津, 和平区, 河东区, 河西区, 南开区, 河北区, 红桥区, 东丽区, 西青区, 津南区, 北辰区, 武清区, 宝坻区, 滨海新区, 宁河区, 静海区, 蓟州区, 河北, 石家庄, 唐山, 秦皇岛, 邯郸, 邢台, 保定, 张家口, 承德, 沧州, 廊坊, 衡水, 山西, 太原, 大同, 阳泉, 长治, 晋城, 朔州, 晋中, 运城, 忻州, 临汾, 吕梁, 内蒙古, 呼和浩特, 包头, 乌海, 赤峰, 通辽, 鄂尔多斯, 呼伦贝尔, 巴彦淖尔, 乌兰察布, 兴安盟, 锡林郭勒盟, 阿拉善盟, 辽宁, 沈阳, 大连, 鞍山, 抚顺, 本溪, 丹东, 锦州, 营口, 阜新, 辽阳, 盘锦, 铁岭, 朝阳, 葫芦岛, 吉林, 长春, 四平, 辽源, 通化, 白山, 松原, 白城, 延边朝鲜族自治州, 黑龙江, 哈尔滨, 齐齐哈尔, 鸡西, 鹤岗, 双鸭山, 大庆, 伊春, 佳木斯, 七台河, 牡丹江, 黑河, 绥化, 大兴安岭地区, 上海, 黄浦区, 徐汇区, 长宁区, 静安区, 普陀区, 虹口区, 杨浦区, 闵行区, 宝山区, 嘉定区, 浦东新区, 金山区, 松江区, 青浦区, 奉贤区, 崇明区, 江苏, 南京, 无锡, 徐州, 常州, 苏州, 南通, 连云港, 淮安, 盐城, 扬州, 镇江, 泰州, 宿迁, 浙江, 杭州, 宁波, 温州, 嘉兴, 湖州, 绍兴, 金华, 衢州, 舟山, 台州, 丽水, 安徽, 合肥, 芜湖, 蚌埠, 淮南, 马鞍山, 淮北, 铜陵, 安庆, 黄山, 滁州, 阜阳, 宿州, 六安, 亳州, 池州, 宣城, 福建, 福州, 厦门, 莆田, 三明, 泉州, 漳州, 南平, 龙岩, 宁德, 江西, 南昌, 景德镇, 萍乡, 九江, 新余, 鹰潭, 赣州, 吉安, 宜春, 抚州, 上饶, 山东, 济南, 青岛, 淄博, 枣庄, 东营, 烟台, 潍坊, 济宁, 泰安, 威海, 日照, 临沂, 德州, 聊城, 滨州, 菏泽, 河南, 郑州, 开封, 洛阳, 平顶山, 安阳, 鹤壁, 新乡, 焦作, 濮阳, 许昌, 漯河, 三门峡, 南阳, 商丘, 信阳, 周口, 驻马店, 直辖县级行政区划, 湖北, 武汉, 黄石, 十堰, 宜昌, 襄阳, 鄂州, 荆门, 孝感, 荆州, 黄冈, 咸宁, 随州, 恩施土家族苗族自治州, 湖南, 长沙, 株洲, 湘潭, 衡阳, 邵阳, 岳阳, 常德, 张家界, 益阳, 郴州, 永州, 怀化, 娄底, 湘西土家族苗族自治州, 广东, 广州, 韶关, 深圳, 珠海, 汕头, 佛山, 江门, 湛江, 茂名, 肇庆, 惠州, 梅州, 汕尾, 河源, 阳江, 清远, 东莞, 中山, 潮州, 揭阳, 云浮, 广西, 南宁, 柳州, 桂林, 梧州, 北海, 防城港, 钦州, 贵港, 玉林, 百色, 贺州, 河池, 来宾, 崇左, 海南, 海口, 三亚, 三沙, 儋州, 重庆, 市辖区, 县, 四川, 成都, 自贡, 攀枝花, 泸州, 德阳, 绵阳, 广元, 遂宁, 内江, 乐山, 南充, 眉山, 宜宾, 广安, 达州, 雅安, 巴中, 资阳, 阿坝藏族羌族自治州, 甘孜藏族自治州, 凉山彝族自治州, 贵州, 贵阳, 六盘水, 遵义, 安顺, 毕节, 铜仁, 黔西南布依族苗族自治州, 黔东南苗族侗族自治州, 黔南布依族苗族自治州, 云南, 昆明, 曲靖, 玉溪, 保山, 昭通, 丽江, 普洱, 临沧, 楚雄彝族自治州, 红河哈尼族彝族自治州, 文山壮族苗族自治州, 西双版纳傣族自治州, 大理白族自治州, 德宏傣族景颇族自治州, 怒江傈僳族自治州, 迪庆藏族自治州, 西藏, 拉萨, 日喀则, 昌都, 林芝, 山南, 那曲, 阿里地区, 陕西, 西安, 铜川, 宝鸡, 咸阳, 渭南, 延安, 汉中, 榆林, 安康, 商洛, 甘肃, 兰州, 嘉峪关, 金昌, 白银, 天水, 武威, 张掖, 平凉, 酒泉, 庆阳, 定西, 陇南, 临夏回族自治州, 甘南藏族自治州, 青海, 西宁, 海东, 海北藏族自治州, 黄南藏族自治州, 海南藏族自治州, 果洛藏族自治州, 玉树藏族自治州, 海西蒙古族藏族自治州, 宁夏, 银川, 石嘴山, 吴忠, 固原, 中卫, 新疆, 乌鲁木齐, 克拉玛依, 吐鲁番, 哈密, 昌吉回族自治州, 博尔塔拉蒙古自治州, 巴音郭楞蒙古自治州, 阿克苏地区, 克孜勒苏柯尔克孜自治州, 喀什地区, 和田地区, 伊犁哈萨克自治州, 塔城地区, 阿勒泰地区, 自治区直辖县级行政区划, 澳门, 中国台湾, 高雄, 嘉义, 基隆, 南投县, 台北, 台南, 台中, 桃园, 新北, 新竹, 中国香港

In the order of PGY's dictionary, with the districts of the municipalities. Other districts and counties are not offered.

## The other filters' values

The 18 orders of `sort` are on the answer about PGY's creator filters.

| Parameter | Values |
| --- | --- |
| `industry`, industry worked with lately | `beauty`, `food_drink`, `mother_baby`, `electronics`, `household`, `fashion`, `internet`, `local_services`, `home_building`, `auto` |
| `type` | `image`, `video` |
| `gender`, `audience_gender` | `female`, `male` |
| `audience_age`, followers' main age band | `under_18`, `18_24`, `25_34`, `35_44`, `over_44` |
| `exclude` | `low_active`, `follower_drop`, `both` |
| Ranges | `followers_min/max`, `rate_min/max` (yuan), `cpm_min/max` (yuan), `median_reads_min`, `median_engagements_min`, `sponsored_median_reads_min` |

## Run it

Sign in once with `npx dataxapi login` and agree in the browser; there is no key to copy. The parameters are examples: put in your own.

```bash
# Xiaohongshu PGY creator search, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.search

# Xiaohongshu PGY creator detail, $0.04 a call
npx dataxapi call xiaohongshu.pgy.creators.get 'id=5c0017ef6b58b740c92463fb'

# Xiaohongshu PGY creator search: five pages, stopping at the most they can cost, saved to a file
npx dataxapi call xiaohongshu.pgy.creators.search --pages 5 --max-spend 0.2 --out result.json
```

## Have your AI do it

Connect DataXAPI to your assistant once. Claude Code, Codex, Cursor and WorkBuddy take one command: [sign up free](https://dataxapi.com/signin/?button=gh-answers), install Node.js 20 or later, open the client once and quit it, run `npx -y dataxapi@latest connect` in a terminal and approve it in your browser. There is no key to copy. [What to fill in for ChatGPT, Claude on the web, Dify, n8n and others](../integrations/README.md).

Then send it the link of this page with what you want, and add “tell me the total price first, and call nothing until I agree”. Looking up endpoints and prices is free; only the data is charged.

For example:

> find PGY creators in the category 面部保养, located in 杭州, with 10,000 to 50,000 followers who worked with beauty brands lately, and list 50 by rate, lowest first

## Read next

- [Shortlisting Xiaohongshu beauty and skincare creators in bulk by category, followers, rate and CPM](xiaohongshu-beauty-skincare-creators.md)
- [Is a Xiaohongshu creator easy to reach and active? How to check](xiaohongshu-creator-easy-to-reach-active.md)
- [How to find Xiaohongshu creators similar to one you like](find-similar-xiaohongshu-creators.md)
- [Xiaohongshu creator CPM, cost per engagement and cost per read: how to look them up](xiaohongshu-creator-cpm-cost.md)
- [Xiaohongshu creator follower growth: followers day by day](xiaohongshu-creator-follower-growth.md)
- Every platform in one table: [Creator rate and audience APIs: Douyin Xingtu and Xiaohongshu PGY](../data-types/creators.md)

---

Prices as of 2026-12-30. The same page on the site: https://dataxapi.com/answers/xiaohongshu-pgy-filter-values/
