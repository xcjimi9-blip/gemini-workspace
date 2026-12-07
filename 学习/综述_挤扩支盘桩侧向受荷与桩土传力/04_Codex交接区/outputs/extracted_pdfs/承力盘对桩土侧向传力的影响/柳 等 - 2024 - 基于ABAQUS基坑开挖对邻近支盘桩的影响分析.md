<!-- Page 1 -->

DOI: 10．13719 /j．cnki．1009 －6825．2024．11．021

基于ABAQUS 基坑开挖对邻近支盘桩的影响分析

收稿日期: 2023 －11 －28
作者简介: 柳威振(1993 －)，男，工程硕士，工程师，从事结构与检测鉴定工作
引文格式: 柳威振，冯亚伟，侯晋杰．基于ABAQUS 基坑开挖对邻近支盘桩的影响分析［J］．山西建筑，2024，50(11):90 －92，159．

柳威振，冯亚伟，侯晋杰

(山西省建筑科学研究院集团有限公司，山西太原
030001)

摘
要: 利用ABAQUS 对基坑开挖与邻近支盘桩进行有限元模拟。改变基坑开挖深度和桩距离基坑的间距，研究在竖向荷载

下基坑开挖对邻近支盘桩桩身轴力、弯矩和水平位移的影响，并与同直径等截面普通桩进行对比分析。结果表明:支盘桩桩

身轴力在每个承力盘的上端至下端急剧下降，弯矩分布均匀，出现多个极值;随着开挖深度的增加，支盘桩的轴力和弯矩不断

增大，和同直径等截面普通桩相比，桩顶轴力和最大弯矩基本相同，但桩底轴力相差较大，水平位移在趋势和数值上无明显区

别;随着支盘桩距离基坑间距的增加，桩身轴力不断减小，和同直径等截面普通桩相比，间距越大轴力变化幅度越小。

关键词: 基坑开挖;支盘桩;三维数值分析

中图分类号: TU753
文献标识码: A
文章编号: 1009 －6825( 2024) 11 －0090 －04

0
引言

支盘桩也可以称为“多支盘钻孔灌注桩”“多级扩盘

桩”“DX”桩等，属于扩径变截面桩的一种新桩型，支盘桩

的设计是非常合理和科学的，支盘和承力盘分别设置在

主桩桩身的不同位置，增大了桩与桩周土的接触面积和

桩体的受力范围，能充分发挥支和盘的端承作用和桩－

土共同作用，进而提高桩侧阻力和桩端阻力，桩的承载能

力和稳定性也会随之增加，沉降量减小

<sup>［1］</sup>。

目前，在基坑工程中，研究比较多的是基坑开挖对邻

近建筑物和普通混凝土圆形桩基础的影响，徐代宏等采

用有限元数值方法，计算了基坑开挖至坑底和桩基础加

载情况下，基坑围护结构的水平位移，桩基础的水平位

移、桩身弯矩，得到了基坑开挖与邻近桩基相互作用的基

本规律

<sup>［2 －3］</sup>; 施有志等研究了多层建筑物的不同基础形

式在距离基坑不同条件下，对比分析条形、箱型及桩基础

的总沉降量、差异沉降量及角变量的变化规律

<sup>［4］</sup>; 鲍亮亮

应用有限元软件对西安某基坑工程进行数值模拟，研究

了基坑开挖深度、开挖距离和开挖边坡对相邻桩基的力

学效应和变形特性的影响

<sup>［5］</sup>。

随着支盘桩理论和施工技术的不断发展，支盘桩在

工程实例应用中取得了良好的经济和社会效益，被广泛

应用在建筑工程和市政工程等领域，例如: 中国人民银行
191 工程、海南欣安花园某写字楼工程、宁波绕城高速工

程等，然而基坑开挖对邻近支盘桩的影响研究的很少，因

此研究基坑开挖对邻近既有建筑物支盘桩基础的影响十

分必要，本文以有限元数值模拟的方法，对基坑开挖与邻

近支盘桩的受力和变形进行模拟分析。

1
模型简介
1．1
模型尺寸

利用ABAQUS 有限元软件建立三维模型，基坑开挖

深度和宽度均为10 m，基坑采用地下连续墙加钢支撑的

支护结构，地下连续墙厚度为1．0 m，入土深度15 m，钢

支撑为φ 609 mm × 16 mm，分四次开挖完成，第一步开挖

至地面以下2 m，设置第一道钢支撑，第二步开挖至地面以

下4 m，设置第二道钢支撑，第三步开挖至地面以下7 m，设

置第三道钢支撑，第四步开挖至地面以下10 m。为了消

除边界条件的影响，模型尺寸为70 m × 30 m，为3 倍的开

挖深度，支盘桩设置两个直径相等的承力盘，桩身长度
10 m，主桩身直径0．6 m，盘径1．2 m，盘高为0．6 m，第一

个承力盘距桩底2．4 m，盘间净距为2．4 m，基坑开挖之

前，在桩顶施加竖向荷载。模型立面简图如图1 所示。

图1
模型立面简图

S

钢支撑

地下连续墙

支盘桩

70

30

15

10

单位：m

1．2
模型基本假定

1) 不考虑土层变化对支盘桩的影响。2) 支盘桩、地

下连续墙、钢支撑的存在对土体特性无影响。3) 不考虑

地下水和土体固结对土体的影响。

1．3
模型参数

在模型中支盘桩、地下连续墙采用实体弹性本构模

型

<sup>［6］</sup>，钢支撑采用梁单元进行模拟，土体采用摩尔－库仑

弹塑性本构模型，为了便于计算，将土体统一为黏土，具

体参数见表1。

1．4
模型相互作用

本文通过相互作用中的单元生死功能( 移除和重新

激活) 来模拟基坑分布开挖过程。支盘桩和地下连续墙

·
0
9
·
第50 卷第11 期
2 0 2 4 年6 月
山
西
建
筑
SHANXI
AＲCHITECTUＲE

Vol．50 No．11
Jun．
2024

<!-- Page 2 -->

与土体之间均采用面与面接触，其中法向接触为硬接触，

切向为罚函数，摩擦系数为0．577; 钢支撑与地下连续墙

之间采用绑定约束，将两个部件绑定起来不发生位移。

表1
材料参数

部件名称
密度/
(kg·m <sup>－3</sup>)

弹性
模量/MPa
泊松比
黏聚力/

Pa

内摩擦
角/(°)

支盘桩
2 500
30 000
0．2
—
—

钢支撑
7 800
210 000
0．25
—
—

地下连续墙
2 500
30 000
0．2
—
—

土体
1 800
30
0．32
30 000
30

1．5
边界与网格划分

模型的约束边界条件，分别约束模型各侧面法线方

向的位移，底部为固定边界，约束X，Y，Z 方向上的自由

度，在预留的桩孔位置约束孔位X，Y 方向上的自由度，为

精确模拟承力盘部位应力、应变的大幅度变化，对承力盘

部位适当细化加密，网格划分如图2，图3 所示。

图2
支盘桩网格划分图
图3
土体网格划分图

1．6
模拟工况

在支盘桩距离基坑边缘5．0 m 条件下，研究基坑开

挖至地面以下2 m，4 m，7 m，10 m 处，支盘桩和同直径等

截面普通桩的桩身轴力、弯矩、水平位移的变化，比较分

析二者之间的区别。在基坑开挖至地面以下10 m 处，改

变支盘桩距离基坑的间距，研究间距分别为2．5 m，

5．0 m，7．5 m，10 m 时，支盘桩和同直径等截面普通桩的

桩身轴力、弯矩的变化，比较分析二者之间的区别。

2
计算结果及分析

2．1
基坑开挖深度影响
2．1．1
基坑开挖对支盘桩内力的影响

为了研究基坑开挖深度对支盘桩受力的影响，现取

支盘桩距离基坑间距为5．0 m，基坑开挖深度分别为
2 m，4 m，7 m，10 m 时，分析开挖过程对支盘桩的影响。

桩身轴力变化情况如图4，图5 所示。

图4
支盘桩轴力沿深度变化

0

2

4

6

8

10

50
100
150
200
250
300
桩身轴力/kN

深度/m

0

2

4

6

8

10

100 120 140 160 180 200 220 240 260
桩身轴力/kN

深度/m

图5
直桩轴力沿深度变化

H=2 m；
加载；
H=4 m；
H=7 m；
H=10 m。

H=2 m；
加载；
H=4 m；
H=7 m；
H=10 m。

从图4，图5 可以看出基坑未开挖之前，竖向荷载下

支盘桩桩身轴力的分布规律，与文献［7］挤扩支盘桩的

荷载传递规律是相似的，从而说明了模型的合理性和可

靠性。

随着开挖的进行桩身轴力随深度的变化趋势基本一

致，轴力在每个承力盘的上端至下端急剧下降，并且离桩

底越近，承力盘上下端减小的幅度越大，其减少的轴力完

全由承力盘承担，然后传递到盘底的土层中，使得桩端的

荷载显著减少，承力盘可以对盘周土体进行挤密加固，提

高地基土的承载力，进而提高支盘桩的承载力。随着开

挖深度的增加，在桩身同一位置处，桩身轴力均不断增

大，这是由于随着开挖深度的增加，坑边土体的侧移和沉

降会增大，使得桩土相对位移和侧向压力改变，支盘桩桩

身向桩侧土体传递。基坑开挖完成后，挤扩桩和同直径

等截面普通桩的桩顶轴力数值基本相同，但桩底的轴力

相差较大，分别为50．1 kN 和156．3 kN，后者桩底轴力是

前者的3．1 倍，桩底轴力明显减小。

从图6，图7 可以看出，随着开挖深度的增加，在桩身

同一位置处，弯矩不断增大，这与坑后土体的变形有关，

在基坑开挖过程中，坑后土体发生侧移，使得桩周土体密

实度不同，支盘桩在第二个盘位置，距离桩顶7 m 处，弯

矩出现突变，出现极小值，支盘桩和同直径等截面普通桩

的最大弯矩基本在桩中心附近，桩顶和桩底的弯矩值最

小，支盘桩的最大弯矩略小于普通直桩的最大弯矩，后者

是前者的1．1 倍。

图6
支盘桩弯矩沿深度变化
图7
直桩弯矩沿深度变化

0

2

4

6

8

10

!!!!!!!!!2
4
6
8
10 11
桩身弯矩/（kN·m）

深度/m

H=2 m；
H=4 m；
H=7 m；
H=10 m。

0

2

4

6

8

10

2
4
6
8
10
12

桩身弯矩/（kN·m）

深度/m

H=2 m；
H=4 m；
H=7 m；
H=10 m。
▲

▲

▲

▲

2．1．2
基坑开挖对支盘桩变形的影响

从图8，图9 可以看出，在基坑开挖深度较浅时，支盘

桩沿桩身的水平位移较小，桩顶到桩底的变化也较小，随

着开挖深度的不断增加，支盘桩的顶部位移变得更小，但

是桩身的位移却迅速的增大，开挖深度越大，水平位移增

加的越快，这是由于基坑开挖是土体卸荷的过程，坑外土

体会向基坑内移动，开挖深度越大，土体卸荷的范围和侧

移也越大。在基坑开挖完成后( 地面以下10 m 处) ，水平

位移沿桩身不断增大，支盘桩和同直径等截面普通桩水

平位移最大值均在桩底，且二者的水平位移在趋势和数

值上差别不大。
2．1．3
基坑开挖对地下连续墙水平位移的影响

从图10 可以看出，在基坑开挖深度较浅时，地下连续

墙的水平位移很小，随着开挖深度的不断增加，虽然地下

·
1
9
·
第50 卷第11 期

2 0 2 4 年6 月
柳威振，等:基于ABAQUS 基坑开挖对邻近支盘桩的影响分析

<!-- Page 3 -->

图8
支盘桩水平位移沿深度变化
图9
直桩水平位移沿深度变化

0

2

4

6

8

10

-5
-4
-3
-2
-1
0
水平位移/mm

深度/m

H=2 m；
H=4 m；
H=7 m；
H=10 m。

0

2

4

6

8

10

-5
-4
-3
-2
-1
0
水平位移/mm

深度/m

H=2 m；
H=4 m；
H=7 m；
H=10 m。
▲

▲

▲

▲

连续墙顶部水平位移略有减小，但是墙身的水平位移却迅

速增大，墙身最大水平位移的位置不断下移。在基坑开挖

完成后( 地面以下10 m 处) ，地下连续墙的最大水平位移

在基坑底面以下2．0 m 处，最大水平位移为6．61 mm。

2．2
基坑开挖间距影响
2．2．1
间距对支盘桩内力的影响

为了研究支盘桩距离基坑不同间距的影响，现在基

坑开挖完成后( 地面以下10 m 处) ，支盘桩距离基坑边缘

分别为2．5 m，5．0 m，7．5 m，10．0 m 时，分析开挖对支盘

桩的影响。

从图11，图12 可以看出，在基坑开挖完成后( 地面

以下10 m 处) ，在桩身同一位置处，随着桩距离基坑边缘

的增大，桩身轴力均不断减小，相比较间距从5．0 m 变成
7．5 m，7．5 m 变成10．0 m，在2．5 m 变成5．0 m 时，支盘

桩桩身轴力减小的幅度最大，在间距大于7．5 m 后，支盘

桩桩身轴力虽有所减小，但减小幅度很小，间距对桩身轴

力基本无明显影响，同直径等截面普通桩的桩身轴力随

间距的变化幅度较均匀。

图10
地下连续
墙水平位移沿深度变化

0

2

4

6

8

10

12

14
15

-7
-6
-5
-4
-3
-2
-1

水平位移/mm

深度/m

0

2

4

6

8

10

50
100
150
200
250
300
桩身轴力/kPa

深度/m

图11
支盘桩
轴力沿间距变化

S=10.0 m。
S=7.5 m；
▲

▲

S=2.5 m；
S=5.0 m；

S=10.0 m。
S=7.5 m；
▲

▲

S=2.5 m；
S=5.0 m；

从图13，图14 可以看出，在基坑开挖完成后( 地面

以下10 m 处) ，在桩身同一位置处，支盘桩距离基坑边缘

较小时，支盘桩桩身上半部分弯矩随间距的增加而增大，

在桩身6 m ～7 m 位置发生转折，支盘桩桩身下半部分弯

矩随间距的增加而减小，间距大于5 m 以后，支盘桩桩身

弯矩变化趋势基本一致，距离越远弯矩越小，和直径等截

面普通桩相比，支盘桩桩身中点以下的弯矩，出现极值

点，符合支盘桩弯矩分布规律，发挥弯矩分布的优点。

2．2．2
间距对地下连续墙水平位移的影响

从图15 可以看出，在基坑开挖完成后( 地面以下
10 m 处) ，在墙身0 m ～10 m( 基坑开挖的深度) 范围内，

0

2

4

6

8

10

120
140 160 180 200 220 240 260 280
桩身轴力/kPa

深度/m

S=5.0 m；
S=2.5 m；

0

2

4

6

8

10

2
4
6
8
10
桩身弯矩/（kN·m）

深度/m

S=5.0 m；
S=2.5 m；

图12
直桩轴力沿间距变化
图13
支盘桩弯矩沿间距变化

S=10.0 m。
S=7.5 m；
▲

▲

S=10.0 m。
S=7.5 m；
▲

▲

墙身同一位置处，随着桩距离基坑边缘的增大，墙身水平

位移不断增大，水平位移之间的差值沿墙身不断减小，在

墙身11 m 处( 基坑底面以下1．0 m) ，不同间距之间的墙

身水平位移基本相同，说明距离对此处的水平位移影响

最小，在墙身10 m ～15 m 范围内，墙身水平位移随间距

无明显变化，说明基坑开挖对地下连续墙水平位移的影

响主要从开挖至设计标高范围内。

图14
直桩
弯矩沿间距变化

图15
地下连续墙
水平位移沿间距变化

0

2

4

6

8

10

!2
4
6
8
10
12
桩身弯矩/（kN·m）

深度/m

S=2.5 m；
S=5.0 m；

-8
-7
-6
-5
-4
-3
-2
-1
水平位移/mm

深度/m

0

2

4

6

8

10

12

14
15

S=2.5 m；
S=5.0 m；
S=10.0 m。
S=7.5 m；
▲

▲

S=10.0 m。
S=7.5 m；
▲

▲

3
结论

1) 支盘桩桩身轴力在每个承力盘的上端至下端急剧

下降，并且离桩底越近，承力盘上下端减小的幅度越大，

桩身弯矩出现极值，弯矩分布均匀。

2) 当支盘桩距离基坑间距不变时，随着开挖深度的

增加，桩身轴力不断增大，和同直径等截面普通桩相比，

桩顶轴力基本相同，但桩底的轴力相差较大，后者是前者

的3．1 倍，最大弯矩数值也差别不大。

3) 当支盘桩距离基坑间距不变时，随着开挖深度的

增加，支盘桩和地连墙的顶部水平位移变小，但是墙身的

位移却迅速的增大，和同直径等截面普通桩相比，水平位

移在趋势和数值上无明显区别。

4) 当基坑开挖完成后，随着支盘桩距离基坑间距的

增加，桩身轴力不断减小，和同直径等截面普通桩相比，

间距越大轴力变化幅度越小，在基坑底面以下1．0 m 处，

地下连续墙水平位移基本相等。

参考文献:

［1］高笑娟，朱向荣．支盘桩理论研究及工程应用［M］．

北京: 科学出版社，2010．

［2］徐代宏，张哲凌，刘成禹．基坑开挖与临近横向推

力桩基础的相互影响研究［J］．施工技术，2018，47

( 增刊1) : 96 －100．
( 下转第159 页)

·
2
9
·
第50 卷第11 期

2 0 2 4 年6 月
山
西
建
筑

<!-- Page 4 -->

2014，28( 4) : 183 －187．

［13］方
俊．越江隧道工程盾构进洞施工风险控制
［J］．地下空间与工程学报，2013，9 ( 1) : 211 －

215，222．

［14］张书丰，朱玉权，沈晓伟．长江漫滩地区深基坑施

工对盾构隧道影响及应急保护研究［J］．隧道建

设，2017，37( 10) : 1246 －1254．

［15］凌宇峰，郭
昊，李慕涵．上海长江隧道工程盾构

水中进洞施工技术［J］．地下工程与隧道，2010( 2) :

33 －37，69．

［16］付文光．从几次突发险情谈基坑工程应急抢险管

理机制［J］．岩土工程学报，2014，36( 增刊1) : 165

－174．

［17］
王
瑞．地铁隧道盾构法施工质量控制要点分析
［J］．四川水泥，2023( 10) : 269 －271．

［18］王
伟．城市地铁施工安全风险评估与

控制策略［J］．中华建设，2024( 3) : 26 －

28．
Comparative analysis of different
shield reception techniques in subway construction<sup>★</sup>

Wang Yong

( Shanghai Tunnel Engineering Co．，Ltd．，Shanghai 200032，China)

Abstract: Shield tunneling reception is a critical risk element in the shield construction process，and the choice of technology

significantly impacts the safety and economic benefits of the project．This study，based on the shield tunneling reception cases

of three Nanjing subway stations，compares and analyzes the traditional“cast-in-place concrete diaphragm wall”method，the

“steel sleeve”method，and the emerging“prefabricated steel plate box”method．Through a comprehensive assessment from

four dimensions: applicable conditions，safety performance，construction efficiency，and construction cost，the study finds that

the “prefabricated steel plate box”technology shows significant advantages in the shield tunneling reception process，especially

in emergency rescue scenarios．This paper aims to provide a theoretical basis and practical guidance for the selection of shield

tunneling reception technology under similar engineering conditions．

Key words: shield tunneling reception; applicable conditions; safety performance; construction efficiency; construction cost;

prefabricated steel plate box; cast-in-place concrete diaphragm wall;

■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■

steel sleeve

( 上接第92 页)

［3］陈家康．基坑开挖和堆载对邻近建筑物基础的影

响模拟［J］．山西建筑，2020，46( 21) : 57 －60．

［4］施有志，赵花丽，李秀芳，等．深基坑开挖对邻近不

同基础型式建筑物影响的数值分析［J］．科学技术

与工程，2018，18( 22) : 256 －265．

［5］鲍亮亮．基坑开挖对邻近桩基础的影响研究［J］．

河南科学，2016，34( 8) : 1257 －1264．

［6］王树仁，李启民，武崇福，等．荷载作用下挤扩支盘

桩支护特性数值模拟分析［J］．岩土力学，2007，28

( 增刊1) : 658 －662．

［7］
王东坡，钱德玲．挤扩支盘桩的荷载传递

规律及研究现状［J］．岩石力学与工程学

报，2004( 增刊1) : 4645 －4648．
Numerical analysis of the influence of
foundation pit excavation on adjacent branch single pile based on ABAQUS

Liu Weizhen，Feng Yawei，Hou Jinjie
( Shanxi Academy of Building Sciences Group Co．，Ltd．，Taiyuan Shanxi 030001，China)

Abstract: In this paper，the finite element simulation of foundation pit excavation and adjacent branch piles is carried out by

Abaqus．By changing the depth of foundation pit excavation and the distance between piles and foundation pit，the influence of

foundation pit excavation on the axial force，bending moment and horizontal displacement of adjacent branch piles under verti-

cal load is studied and compared with ordinary piles with the same diameter and equal cross-section．The results show that the

axial force of branch pile decreases sharply from the upper end to the lower end of each bearing plate，the bending moment is

uniformly distributed，and several extreme values appear，and the axial force and bending moment of branch pile increase with

the increase of excavation depth．Compared with ordinary piles with the same diameter and equal cross-section，the axial force

at the top of the pile and the maximum bending moment are basically the same，but the axial force at the bottom of the pile is

quite different，and there is no obvious difference in trend and value of horizontal displacement．With the increase of the dis-

tance between the branch pile and the foundation pit，the axial force of the pile decreases continuously．Compared with the or-

dinary pile with the same diameter，the larger the distance is，the smaller the variation of the axial force is．

Key words: foundation pit excavation; branch pile; three-dimensional numerical analysis

·
9
5
1
·
第50 卷第11 期

2 0 2 4 年6 月
王
勇:不同盾构接收技术在地铁施工中的应用分析
