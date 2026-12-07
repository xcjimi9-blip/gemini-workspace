<!-- Page 1 -->

Citation: Ye, J.; Wang, K.; Qiu, Z.;

Wang, X. Assessing the Settlement

and Deformation of Pile-Supported

Embankments Undergoing

Groundwater-Level Fluctuations: An

Experimental and Simulation Study.

Buildings 2024, 14, 2661. https://

doi.org/10.3390/buildings14092661

Academic Editor: Bingxiang Yuan

Received: 3 August 2024

Revised: 23 August 2024

Accepted: 26 August 2024

Published: 27 August 2024

Copyright: © 2024 by the authors.

Licensee MDPI, Basel, Switzerland.

This article is an open access article

distributed
under
the
terms
and

conditions of the Creative Commons

Attribution (CC BY) license (https://

creativecommons.org/licenses/by/

4.0/).

buildings

Article
Assessing the Settlement and Deformation of Pile-Supported

Embankments Undergoing Groundwater-Level Fluctuations:
An Experimental and Simulation Study

Jiahuan Ye <sup>1</sup>
, Kangyu Wang <sup>1,2,</sup>\*
, Ziliang Qiu <sup>1</sup> and Xinquan Wang <sup>3,4,5</sup>

1
School of Civil Engineering, Zhejiang University of Technology, Hangzhou 310014, China;
211122060039@zjut.edu.cn (J.Y.); 211122060013@zjut.edu.cn (Z.Q.)
2
Zhejiang Key Laboratory of Civil Engineering Structures &amp; Disaster Prevention and Mitigation Technology,
Hangzhou 310014, China
3
Department of Civil Engineering, Hangzhou City University, Hangzhou 310015, China; wangxq@hzcu.edu.cn
4
Key Laboratory of Safe Construction and Intelligent Maintenance for Urban Shield Tunnels of Zhejiang
Province, Hangzhou 310015, China
5
Zhejiang Engineering Research Center of Intelligent Urban Infrastructure, Hangzhou 310015, China
\*
Correspondence: kangyuwang@zjut.edu.cn

Abstract: The intensification of extreme weather phenomena, ranging from torrential downpours to
protracted dry spells, which trigger fluctuations at the groundwater level, poses a grave threat to
the stability of embankments, giving rise to an array of concerns including cracking and differential
settlement. Consequently, it is crucial to embark on research targeted at uncovering the settlement and
deformation behaviors of pile-supported embankments amidst changes in water levels. In tackling
this dilemma, a series of direct shear tests were carried out across a range of wet–dry cyclic conditions.
The results confirmed that the occurrence of wet–dry cycles significantly impacted the resilience of
silty clay. Additionally, it was observed that the erosion of cohesion and the angle of internal friction
initially diminished sharply, subsequently leveling off, with the first wet–dry cycle exerting the most
substantial influence on soil strength. Employing a holistic pile-supported embankment model, simu-
lations revealed that variations in the groundwater level, fluctuations therein, varying descent rates,
and periodic shifts in the groundwater level could all prompt alterations in soil settlement between
embankment piles and could augment the peak tensile stress applied to geogrids. In summary, the
orthogonal experimental method was utilized, indicating that, in terms of impacting embankment
settlement under periodic water-level changes, the factors ranked in descending order were the
following: pile spacing, pile length, embankment height, and the height of the groundwater table.

Keywords: pile-supported embankment; direct shear test; dry–wet cycle; groundwater level; settlement

1. Introduction

Embankments serve as a vital component of transportation infrastructure, and their
stability and integrity are paramount to engineering design and construction. Nonetheless,
the inherent low strength and high compressibility of soils frequently constrain embank-
ment construction, potentially leading to catastrophic events such as embankment collapse
and landslides. The geogrid-reinforced and pile-supported (GRPS) embankment system
has been employed extensively, due to its abbreviated construction duration and economies
of scale, encompassing piles, sand-gravel cushions, reinforcements, and embankment fill
materials \[1–3\]. Within this system, a portion of the soil load between piles is transferred
to adjacent piles via shear resistance within the soil matrix, a phenomenon known as the
soil arching effect \[4–6\]. Moreover, the tensile force provided by the reinforcement offers
lateral support, constraining the embankment’s lateral spreading and facilitating the trans-
fer of higher loads to the pile cap, a mechanism referred to as the membrane effect \[7,8\].
Both the soil arching effect and the membrane effect enhance the distribution of soil loads

Buildings 2024, 14, 2661. https://doi.org/10.3390/buildings14092661
https://www.mdpi.com/journal/buildings

<!-- Page 2 -->

Buildings 2024, 14, 2661
2 of 21

from between piles to the pile caps, thereby reducing differential settlement across the
embankment \[9–11\].

In recent years, the frequency of extreme precipitation events has risen, causing a
subsequent increase in groundwater levels \[12,13\]. The elevated groundwater levels not
only diminish the shear strength of the soil \[14–16\], but also induce soil creep, leading to
soil deformation \[17–19\], which in turn compromises embankment stability and triggers
landslides. Additionally, the soil arching effect is mitigated as the soil’s strength (cohesion,
friction, and Young’s modulus) wanes due to increased groundwater levels \[20–23\], reduc-
ing the load transfer between the subsoil and piles. Consequently, both total and differential
settlements are exacerbated, posing threats to the stability and safety of road embankments.
There is also an interplay between the underlying soil and the geosynthetic reinforce-
ment; the higher compressibility of the soil, influenced by its saturation level, restricts the
movement of the embankment soil, thereby reducing the displacement of the geosynthetic
reinforcement, which can impact the integrity of the geosynthetic reinforcement.

To examine the impact of soil saturation levels on soil behavior, indoor laboratory ex-
periments have been employed \[24\]. These studies have highlighted a correlation between
soil strength and its saturation degree \[25\]. It is observed that soil strength diminishes with
increasing saturation, which is influenced by the rise in groundwater levels. Additionally,
subjected to multiple wet–dry cycles, soil strength is further compromised, although the
rate of decay slows with the increment in wet–dry cycles, ultimately trending to stabil-
ity \[26,27\]. Moreover, matric suction within unsaturated soil augments the effective internal
friction angle and cohesive forces, thereby enhancing shear strength and embankment
stability \[17,28–30\].

To delve deeper into the effects of groundwater-level fluctuations on embankments,
full-section embankment models \[31,32\] and trap door models \[33\] have been utilized in
simulation tests. The findings indicate that changes in the groundwater level, whether an
increase or decrease, alter soil characteristics and modulate the soil arching effect, thereby
affecting total and differential settlements within the embankment \[27\]. Particularly, under
the combined influence of groundwater level fluctuations and cyclic loads, additional
settlement of the embankment is incremented, and in severe cases, phenomena such as
slurry boiling and mud leakage may arise \[34,35\].

Previous research has predominantly focused on the effects of isolated drops or rises
in water level on embankment settlement through numerical simulation and model ex-
periments, without fully considering the practical implications of periodic changes in
groundwater level on embankment settlement in engineering practice. Consequently, there
is a pressing need to investigate the deformation characteristics of pile-supported em-
bankments subjected to periodic fluctuations in water level, building upon the foundation
of existing research. The objectives of this study were to scrutinize the settlement and
deformation dynamics of pile-supported embankments under varying groundwater levels.
Direct shear tests were conducted to elucidate the impact of wet–dry cycles on the strength
of silty clay. Subsequently, a simulation model was developed to examine the repercussions
of various factors, including the depth of the groundwater level and the magnitude and
rate of change of the groundwater level, on the overall and differential settlement within
the embankment. Lastly, the study aimed to elucidate the settlement variation patterns of
pile-supported embankments under cyclic groundwater-level variations, thereby informing
the design and maintenance of roadbed engineering practices.

2. Influence of Wet–Dry Cycles on the Shear Strength of Silty Clay
2.1. Experimental Protocol and Soil Material

During the construction and long-term operation of pile-supported embankments,
the subgrade soil, as the bearing layer of the embankment, will be exposed to a cycle of
drying and wetting due to the periodic fluctuation of the groundwater level. Its strength
will gradually change with the variation in soil saturation, leading to excessive settlement
of the embankment, which affects the safety of embankment construction and operation.

<!-- Page 3 -->

Buildings 2024, 14, 2661
3 of 21

Furthermore, with the increase in the number of dry–wet cycles, the soil strength will also
gradually decline, ultimately reaching a stable value. To investigate the impact of dry–wet
cycles on soil strength, it is necessary to understand the intrinsic relationship between
the shear strength of fine-grained clay and the number of dry–wet cycles, the lower-limit
moisture content, and the amplitude of dry–wet cycling. Laboratory experiments were
conducted to simulate the dry–wet cycling conditions of soil samples and to analyze the
evolution of shear strength through direct shear tests.

The soil used in this study was sourced from Keqiao District, Shaoxing City, Zhejiang
Province, China. The soil was extracted from a depth of 3 m to 3.5 m and exhibited a gray–
yellow color. Through indoor natural moisture content tests, consistency limit tests, and
compaction tests, the natural moisture content, plasticity index, maximum dry density, and
optimum moisture content of the soil were determined to be 33.45%, 12.97%, 1.68 g/cm<sup>3</sup>,
and 21.39%, respectively.

During the fluctuation in groundwater levels, the range of moisture content variation
at different depths of the fine-grained clay differs significantly from the lowest moisture
content, resulting in different dry-wet cycling paths experienced by the soil. Based on the
results of natural-moisture-content tests, consistency limit tests, and compaction tests, this
experiment selected soil with the same lower-limit moisture content (20%) and employed
two sets of dry–wet cycling amplitudes (10% and 20%) to conduct dry–wet cycling tests.
The number of dry–wet cycles for the soil was set at 5, as depicted in Figure 1 and Table 1.

Figure 1. Schematic diagram of dry–wet cycles.

Table 1. Dry–Wet Cycle Test Protocol.

Test No.
Cycle Path
Compactness
Number of Dry–Wet Cycles

A
20% →30% →20%
0.93
5
B
20% →40% →20%

The dry–wet cycling test is primarily divided into two stages: wetting and drying.
Wetting is achieved by the migration of a water film, where a predetermined amount of
water is evenly dripped onto the surface of the sample (corresponding to the maximum
moisture content in the dry–wet cycle). The sample is then sealed and maintained for
24 h under a moisture-retaining film to ensure uniform distribution of water both inside
and outside the sample, thus simulating the wet phase during dry–wet cycling. Drying
is conducted using a low-temperature drying method, where the sample is placed in an
oven set at 45 <sup>◦</sup>C to air-dry. The moisture content is controlled to reach the target moisture
content (corresponding to the minimum moisture content in the dry–wet cycle) by periodic
weighing, and the sample is sealed and maintained for an additional 24 h to achieve
uniform moisture distribution, simulating the dry phase in the dry–wet cycling process.
The duration of the drying process is determined through repeated measurements of the
moisture content changes. By repeating the wetting–drying process, various numbers of
dry–wet cycles can be simulated.

<!-- Page 4 -->

Buildings 2024, 14, 2661
4 of 21

Figure 2 illustrates the process of curing the soil samples. During this stage, the soil
samples are restored to their initial state under certain moisture conditions in preparation
for the next round of dry–wet cycling tests. The curing process allows the moisture content
of the samples to reach equilibrium and for their mechanical properties to be gradually
restored. This stage is crucial for ensuring the accuracy and repeatability of the test results.

Figure 2. Curing the soil samples.

Finally, direct shear tests were conducted to measure the shear strength of the soil
samples. During the tests, the vertical pressure was applied at 100 kPa, 200 kPa, 300 kPa,
and 400 kPa. The shear rate within the shear box was set at 0.8 mm/min, and the shear
displacement was fixed at 6 mm. This test protocol ensures consistent conditions for all
samples and provides a standard frame of reference for comparing the shear strength
properties of the soil under different dry–wet cycle conditions.

2.2. Discussion of the Experimental Results

As depicted in Figure 3, the cohesion of silty clay exhibits a decaying trend under
various drying–wetting cycles. The “attenuation rate” is defined as the ratio of the reduction
in soil cohesion following each wet–dry cycle to the soil’s initial cohesion. This measure
provides a quantitative assessment of the impact of cyclic moisture changes on soil stability.
In the initial phase of drying–wetting cycling, the cohesion of the soil diminishes rapidly,
with the cohesion attenuation rates of paths A and B witnessing a decay percentage of
49.68% and 60.79% of the total attenuation rate, respectively, in the first cycle. Continuing
with the drying–wetting cycles, the negative impact on soil cohesion gradually lessens,
with the cohesion attenuation rate falling below 2% by the fifth cycle. This suggests that
the soil’s capacity to withstand stress through cohesion stabilizes after repeated cycles,
indicating an adaptation or saturation point in the soil’s response to moisture fluctuations.

0
1
2
3
4
5

16

18

20

22

24

26

28
Path A (Cohesion)
Path B (Cohesion)
Path A (Attenuation rate)
Path B (Attenuation rate)

Number of cycles (times)

Cohesion (kPa)

-3

0

3

6

9

12

15

18

21

Attenuation rate (%)

Figure 3. Variation curves of cohesion under different cyclic paths.

<!-- Page 5 -->

Buildings 2024, 14, 2661
5 of 21

After enduring five drying–wetting cycles, paths A and B experience a reduction in
cohesion of 7.75 kPa and 7.65 kPa, respectively. In summary, the number of drying–wetting
cycles exerts a significant influence on soil cohesion, with the decaying effect tapering off
and eventually stabilizing as the cycle count increases. In the design and construction of
embankments, it is imperative to consider the decrement in soil cohesion due to drying–
wetting cycles, to mitigate settlement. Notably, due to the initial particle gradation of
the soil specimen and variations in the soil collection location, discrepancies in initial soil
cohesion exist along different paths, albeit these do not alter the regularity of soil strength
decrement under drying–wetting cycles.

As illustrated in Figure 4, the drying–wetting cycles also exhibits a pronounced
decaying effect on the internal friction angle of the soil, with decrements of 2.36 and 2.18
for paths A and B, corresponding to attenuation rates of 11.16% and 11.21%. Here, the
term “attenuation rate” refers to the proportion by which the internal friction angle of
the soil declines after each wet–dry cycle, in relation to its original value. Similar to the
cohesion decay curve, the internal friction angle of the silty clay also gradually diminishes
with an increasing number of drying–wetting cycles, manifesting an initial rapid decay,
a subsequent slowing-down, and an eventual stabilization trend. For paths A and B, the
internal-friction-angle decay values at the first drying–wetting cycle account for 36.02%
and 56.30% of the total decay, respectively. Additionally, an examination of Figures 3 and 4
discloses that, following five cycles of drying and wetting, the cumulative attenuation
rates for soil cohesion along the distinct pathways are 28.18% and 31.88%, respectively. In
contrast, the cumulative attenuation rates for the internal friction angle are significantly
lower, at merely 11.16% and 11.21%, respectively. These results corroborate the stronger
decaying effect of drying–wetting cycles on soil cohesion.

0
1
2
3
4
5
17.0

17.5

18.0

18.5

19.0

19.5

20.0

20.5

21.0

21.5
Path A (Internal friction angle)
Path B (Internal friction angle)
Path A (Attenuation rate)
Path B (Attenuation rate)

Number of cycles (times)

Internal friction angle (°)

0

1

2

3

4

5

6

Attenuation rate (%)

Figure 4. Variation curves of internal friction angle under different cyclic paths.

However, there is a discrepancy in the decay cycle of soil cohesion and internal friction
angle under drying–wetting cycles. After the soil undergoes three drying–wetting cycles,
the cohesion tends to stabilize at a certain value, with minimal or even negligible decay
values with further cycles. In contrast, the internal friction angle continues to decay after
three drying–wetting cycles and only stabilizes after four cycles. Consequently, in the
design, construction, and settlement prediction of embankments, it is crucial to consider
the differing stable cycles of soil cohesion and internal friction angle.

3. Numerical Simulations
3.1. Finite Element Model and Boundary Conditions

This study constructs a numerical model based on a pile-supported embankment
project in the northern suburbs of Shanghai \[36\], to investigate the settlement and deforma-
tion characteristics of the embankment under conditions of groundwater-level fluctuations,
as depicted in Figure 5. The foundation soil layer consists of a 25 m thick soft-soil founda-

<!-- Page 6 -->

Buildings 2024, 14, 2661
6 of 21

tion. The piles are represented by pipe piles with a diameter of 1.0 m and a wall thickness
of 0.12 m, extending to a length of 16 m with a pile spacing of 3 m. The embankment height
is 5.6 m, with a top width of 17.5 m and a 1:1.5 slope. At the bottom of the embankment, a
0.5 m thick crushed-stone cushion is laid, which includes one layer of isotropic geotextile
to form a reinforced crushed-stone cushion.

Coarse fill soil
Silty clay

Soft silty clay

Medium silty clay

Sandy sily
77.7m

Geogrid Crushed stone Pile

1V:1.5H

5.6m
1.5m
2.3m
10.2m
2m
9m

Figure 5. Cross-section of the test embankment.

Due to the symmetry of the cross section and the uniformity of the pile spacing along
the longitudinal direction, only half of the embankment width is simulated. To eliminate
the influence of boundary effects, the total model width is set to three times the length of
the embankment bottom (77.7 m). Furthermore, to better validate the rationality of the
numerical model, a double-row pile-supported embankment is modeled, which involves a
2-time pile spacing along the embankment longitudinal direction, as shown in Figure 6.

(a) Top View.

(b) Front View.

Figure 6. Schematic diagram of the finite element model.

The embankment and coarse-grained fill are modeled using the Mohr–Coulomb
model, while the base soil layer is represented by a soft-soil model, as shown in Table 2. The
geotextile is simulated using a linear elastic model, and the pipe piles are modeled using
an embedded pile element. The geotextile is made of an isotropic linear-elastic material,
which withstands tension but not compression, with a tensile stiffness of 1180 kN/m.

<!-- Page 7 -->

Buildings 2024, 14, 2661
7 of 21

Table 2. Soil Material Parameters.

Material
γ (kN/m<sup>3</sup>)
E (MPa)
λ
κ
v
c (kPa)
φ (<sup>◦</sup>)
kw × 10<sup>−4</sup> (m/day)

Embankment
18.5
20
-
-
0.3
10
30
-
Gravel
18.5
20
-
-
0.3
10
40
-
Coarse-grained fill
18.5
7
-
-
0.3
15
28
-
Silty clay
20
-
0.06
0.012
0.35
18
21.7
8.64
Soft silty clay
17
-
0.15
0.03
0.4
20
15.34
4.32
Medium silty clay
20.5
-
0.05
0.01
0.35
28
18.9
4.32
Sandy silt
220
-
0.03
0.005
0.35
40
22.75
43.2

In PLAXIS 3D CONNECT Edition V22 Update 1 launched by Bentley Systems in USA,
interface elements are commonly utilized to simulate the mutual contact between soil and
structures. The parameter R<sub>inter</sub>, which defines the degree of interaction between the soil
and structure, is multiplied by the soil strength to determine the strength parameters of the
soil–structure interface. When the deformation between the structure and the contacting
soil is identical, i.e., there is no relative sliding between the two, R<sub>inter</sub> is taken to be 1.0.

In this paper, the strength reduction factor R<sub>inter</sub> for the gravel cushion layer is 0.8,
for the coarse-grained fill and sandy silt it is 0.7, and for the silty clay, soft silty clay, and
medium silty clay it is 0.6. The interaction between the pile and the soil is represented
by the pile side friction, which is defined in relation to the soil layer when employing
embedded pile simulations to model the pile body.

Upon completion of the geometric model and assignment of material parameters to
the corresponding soil and structural elements, the model is meshed. For this study, a
fine-density meshing approach is selected, with the structural elements and embankment
appropriately refined. The model consists of a total of 17,067 units and 31,002 nodes, as
illustrated in Figure 7.

Figure 7. Schematic diagram of the element meshes.

For displacement boundary conditions, the bottom of the model (Z<sub>min</sub>) is fully fixed,
while the top (Z<sub>max</sub>) is free. The lateral boundaries (X<sub>min</sub>, X<sub>max</sub>, Y<sub>min</sub>, Y<sub>max</sub>) are set to normal
fixed. Regarding the drainage boundary conditions, it is assumed that the groundwater
level is located 1.5 m below the foundation surface. The surface of the foundation soil
(Z<sub>max</sub>) is set to allow free drainage, while the remaining faces (Z<sub>min</sub>, X<sub>min</sub>, X<sub>max</sub>, Y<sub>min</sub>, Y<sub>max</sub>)
are impermeable. By adjusting the depth of the groundwater level, the periodic changes in
water level within the subgrade soil can be simulated.

3.2. Construction Step Simulation

In the Phased Construction module of PLAXIS 3D, multiple construction stages are
added to simulate the process of embankment filling. Initially, only the foundation soil is
selected, with the calculation type set to the K<sub>0</sub> process, which directly creates the initial

<!-- Page 8 -->

Buildings 2024, 14, 2661
8 of 21

effective stress, pore water pressure, and state parameters. Subsequently, the pile driving
stage is added, where all the embedded pile elements are activated and assigned a plastic
calculation type. Then, the embankment construction stage is introduced, activating the
embankment layers one by one according to Figure 8, selecting a consolidation calculation
type for all the embankment layers. During the construction of the cushion, the geotextile
elements and their interface units must also be activated. Finally, a consolidation stage is
added, with a duration of 125 days, and the calculation type set to consolidation.

Figure 8. Schematic diagram of embankment construction.

3.3. Model Validation

As depicted in Figure 9, the settlement rate during the embankment filling process
is relatively high, slowing down gradually by the end of 55 days of construction, and
stabilizing at around 150 days. At the conclusion of the filling period, the vertical settlement
at the pile top and between the piles is 10.80 mm and 58.38 mm, with differences of 21.79%
and 12.9% compared to the measured values. By the end of the consolidation period, the
vertical settlement at the pile top and between the piles reaches 20.95 mm and 76.21 mm,
with measurement differences of 13.22% and 8.62%. Throughout the entire process of
embankment construction and consolidation, both numerical-simulation and engineering-
field tests reveal a consistent trend in soil behavior, thus indicating that the numerical model
in this study can effectively simulate the settlement variation trends during embankment
construction and consolidation.

0
20
40
60
80
100
120
140
160
180
200
0

20

40

60

80

100

Consolidation period

Settlement (mm)

Time (day)

Settlement at the pile top (measure)
Settlement between the piles (measure)
Settlement at the pile top (simulation)
Settlement between the piles (simulation)

Filling period

Figure 9. Variation curves of settlement for pile top and inter-pile soil with time.

<!-- Page 9 -->

Buildings 2024, 14, 2661
9 of 21

To further validate the accuracy of the numerical model in simulating the stress
changes in the embankment, a comparison between the numerical simulation results and
the field measurement results is conducted, as shown in Figure 10. Upon the conclusion of
soil consolidation, the stress at the pile top and between the piles is 673.9 kPa and 58.69 kPa,
with errors of 18.64% and 12.27% compared to the measurements. Among these, influenced
by the soil arching effect, as construction progresses, the stress of the soil between the
piles is transmitted to the pile top, with the stress between the piles being less than the
embankment load, and a stress concentration phenomenon occurs at the pile top, with the
pile-top stress being significantly greater than the embankment load. Throughout the entire
process of embankment construction and consolidation, both numerical simulation and
engineering field tests exhibit the same changing trend. In conclusion, there is consistency
between the numerical model results and the field measurements, which validates the
reasonableness of the model.

0
20
40
60
80
100
120
140
160
180
200
0

200

400

600

800
Consolidation period

Vertical stress (kPa)

Time (day)

Stress at the pile top (measure)
Stress at the pile top (simulation)
Stress between the piles (measure)
Stress between the piles (simulation)
Embankment load

Filling period

Figure 10. Variation curves of pile top and inter-pile soil stress with time.

4. Influence of Groundwater Level on Pile-Supported Embankments
4.1. Influence of Groundwater Level on Soil Arching Effect

Subject to varying groundwater levels, the distribution of soil moisture content is
altered, which in turn modifies the soil’s strength characteristics, potentially triggering de-
formation in embankments. To uncover the impact of groundwater level on the settlement
and deformation of pile-supported embankments, simulations of the embankment-filling
and -consolidation processes were conducted for three scenarios with different groundwa-
ter table heights: h = 0 m, −1.5 m, and −3 m. As shown in Figure 11, the groundwater level
has a significant influence on the soil between piles, while its effect on end-bearing piles is
relatively minor. This is because end-bearing piles primarily carry the load through the
resistance at their ends, with settlement being related only to the mechanically robust strata
and less affected by the soft-soil layers and groundwater level. For the soil between piles,
however, a higher groundwater level increases soil saturation, leading to a reduction in soil
strength (cohesion, internal friction angle, and compressibility modulus), and potentially
causing creep in the soil, thereby increasing deformation. Additionally, during embank-
ment filling, the saturated soil beneath the groundwater level generates excess pore water
pressure, which, upon completion of embankment filling, dissipates, causing some degree
of settlement. However, the above process does not occur for soil above the groundwater
level. Therefore, the settlement of the soil between piles and the embankment soil in
pile-supported embankments will gradually decrease as the groundwater level descends.
The reduction in settlement, however, will exhibit a trend of gradual attenuation with the
lowering of the normal groundwater level, and when the groundwater level reaches a

<!-- Page 10 -->

Buildings 2024, 14, 2661
10 of 21

certain height, further changes in the groundwater level will no longer affect the settlement
of pile-supported embankments.

0
20
40
60
80
100
120
0

1

2

3

4

5

6

7

h = 0m

h = -1.5m

Embankment height (m)

Settlement (mm)

h = 0.0m (pile top)
h = 0.0m (soil between piles)
h = -1.5m (pile top)
h = -1.5m (soil between piles)
h = -3.0m (pile top)
h = -3.0m (soil between piles)
Equal settlement plane

h = -3.0 m

Figure 11. Settlement distribution of embankment under different groundwater levels.

Furthermore, the height of the normal groundwater table will have a significant impact
on the equal settlement surface of pile-supported embankments. As shown in Figure 11, as
the height of the normal groundwater table decreases, the height of the equal settlement
surface will gradually decrease. This is because as the height of the normal groundwater
table decreases, the soil arch effect strengthens progressively, leading to an increase in the
load transferred from the soil between piles to the pile tops, thereby reducing settlement
between the piles.

As depicted in Figure 12, the tensile force of the geotextile increases with the increase
in the normal groundwater table. This is because as the groundwater level rises, the soil
arching effect in the pile-supported embankment weakens, resulting in greater non-uniform
settlement between the pile tops and the soil between piles, and consequently causing the
maximum tensile force of the soil-arching geotextile to increase. In engineering design, the
variation in the maximum tensile force of the geotextile under different groundwater levels
should be considered, to prevent embankment collapse accidents due to geotextile failure.

-3
-2
-1
0

6.5

7.0

7.5

8.0

8.5

9.0

Tensile force of geogrid (kN/m)

Groundwater levels (m)

Figure 12. Tensile force of geotextile under different groundwater levels.

<!-- Page 11 -->

Buildings 2024, 14, 2661
11 of 21

4.2. Influence of Water Level Changes on Pile-Supported Embankments

Upon the completion of pile-supported embankment construction, changes in the
groundwater table can alter the soil’s mechanical properties, thereby triggering settlement
in the embankment \[37\]. To investigate the influence of groundwater-level fluctuations
on embankment settlement, a full-section model of the pile-supported embankment was
established to simulate the settlement process during variations in the groundwater level,
with a specified decrease rate of 1 m per month. As illustrated in Figure 13, the settlement
of the soil between the piles progressively increases with the lowering of the groundwater
table, and as the groundwater level continues to decline, the average settlement rate of
the soil between the piles accelerates. This is attributed to the fact that with the sustained
decrease in the water level, the effective stress within the soil gradually increases, leading
to continuous compression of the soil layers and subsequent settlement deformation of
the ground surface. Nevertheless, once the groundwater level recedes to a certain depth,
its influence on the soil settlement between piles diminishes or may become negligible.
Consequently, as time progresses, the rate of increase in the average soil settlement is
expected to decelerate or potentially reverse.

0
20
40
60
80
100
0

5

10

15

20

Settlement
Average settlement rate

Time (day)

Settlement (m)

0.12

0.14

0.16

0.18

0.20

0.22

Average settlement rate (mm/day)

Figure 13. Variation in soil settlement between piles over time.

Figure 14 demonstrates that upon the consolidation completion of the pile-supported
embankment, under the same decrease rate as that of the groundwater table, the maximum
tensile force in the geotextile initially shows a decreasing trend with the increase in the
depth of the groundwater table. However, with further increase in the depth of the
groundwater table, the tensile value in the geotextile gradually rises. This is because on
one hand, the decrease in the groundwater level reduces the soil saturation, enhances the
soil strength and the soil arching effect, mitigating the non-uniform settlement between the
piles and the soil, thereby decreasing the maximum tensile force in the geotextile. On the
other hand, the decrease in the groundwater level increases the effective stress within the
soil, leading to continuous compression of the soil layers and increasing the non-uniform
settlement between the piles and the soil, consequently increasing the maximum tensile
force in the geotextile. In the initial stage of the groundwater-level decrease, the change in
non-uniform settlement between the piles and the soil is significantly influenced by the soil
arching effect, hence reducing the maximum tensile force in the geotextile. With further
decrease in the groundwater level, the change in non-uniform settlement between the piles
and the soil is primarily affected by the increased effective stress within the soil, leading
to an increase in the maximum tensile force in the geotextile. Furthermore, the tensile-
force–attenuation ratio is defined as the proportion by which the maximum tensile force
diminishes in response to groundwater-level fluctuations, relative to its initial maximum
value. Figure 14 reveals that at any given depth of the groundwater table, the attenuation

<!-- Page 12 -->

Buildings 2024, 14, 2661
12 of 21

rate of the maximum tensile stress in the geotextile is consistently below 0.5%, indicating
that although the groundwater level does have an impact on the geotextile, this impact is
relatively minor.

0.0
-0.5
-1.0
-1.5
-2.0
-2.5
-3.0

6.690

6.695

6.700

6.705

6.710

6.715

6.720
Maximum tensile force
Attenuation ratio of tensile force

Groundwater levels (m)

Maximum tensile force (kN/m)

0.0

0.1

0.2

0.3

0.4

Attenuation ratio of tensile force (%)

Figure 14. Variation in maximum tensile force in geotextile over time.

Figure 15 illustrates that under identical conditions of groundwater-level reduction, the
settlement of soil between piles is 4.7 mm, 3.85 mm, and 3.7 mm for groundwater decrease
rates of 1 m/month, 2 m/month, and 3 m/month, respectively. This phenomenon suggests
that as the rate of groundwater-level decline increases, the settlement of the soil between
piles correspondingly decreases. This may be due to the fact that during rapid decreases in
the groundwater level, the soil matrix still contains a certain amount of moisture, which
helps to share part of the load, thereby slowing down the settlement. Concurrently, as the
rate of groundwater decrease increases, its mitigating effect on soil settlement diminishes,
and when the rate of groundwater decrease reaches a certain value, the soil settlement no
longer decreases with the further increase in the rate of groundwater decrease.

0.0
-0.2
-0.4
-0.6
-0.8
-1.0
0

1

2

3

4

5

Settlement (mm)

Groundwater levels (m)

1 m/month
2 m/month
3 m/month

Figure 15. Settlement of soil between piles at different descending rates.

Figure 16 demonstrates that, with a constant reduction in groundwater level, the
maximum tensile stress experienced by the geotextile lessens as the rate of groundwater-
level decline accelerates. Specifically, for groundwater decrease rates of 1 m/month,
2 m/month, and 3 m/month, the respective attenuation ratios of tensile force are 0.4%,

<!-- Page 13 -->

Buildings 2024, 14, 2661
13 of 21

0.88%, and 1.46%. This indicates a direct relationship between the rate of groundwater
withdrawal and the reduction in tensile stress within the geotextile. Furthermore, as the rate
of groundwater decrease increases, its weakening effect on the tensile stress in the geotextile
becomes more pronounced. Upon comparing the attenuation rates of the maximum tensile
stress in the geotextile as depicted in Figures 14 and 16, it is observed that the attenuation
rate in Figure 14 remains consistently below 0.5%, whereas in Figure 16 it exceeds 1.4%.
This contrast highlights the fact that the rate at which the groundwater level decreases has
a significantly more pronounced impact on the tensile stress within the geotextile than the
mere reduction in groundwater level itself. Therefore, during the long-term operation of
the pile-supported embankment, it is crucial to enhance the monitoring of the impact of
the rate of groundwater-level decrease on the tensile stress in the geotextile.

0.0
0.5
1.0
1.5
2.0
2.5
3.0

6.62

6.64

6.66

6.68

6.70

6.72

Maximum tensile force
Attenuation ratio of tensile force

Rate of groundwater level decrease (m/month)

Maximum tensile force (kN/m)

0.4

0.6

0.8

1.0

1.2

1.4

1.6

Attenuation ratio of tensile force (%)

Figure 16. Maximum tensile force in geotextile at different descending rates.

4.3. Influence of Periodic Water-Level Changes on Pile-Supported Embankments

The Maintenance Period for Road Engineering specified in the “Methods for Comple-
tion and Acceptance of Highway Engineering” is generally 5 years. Therefore, this study
investigates the impact of dry–wet cycles on settlement of pile-supported embankments
after consolidation completion, based on the periodic changes in groundwater levels over
a period of 5 years. The research utilizes data from the Monthly Report on Groundwater
Dynamics (from January to December 2022) released by the Ministry of Water Resources of
the People’s Republic of China to create a variation curve of the groundwater level in the
Zhedong coastal plain region, as shown in Figure 17.

As illustrated in Figure 18, the settlement during the first year of water-level variation
accounts for 73.95% of the total settlement after 5 years. Additionally, with the increase in
the number of water-level cyclical variations, settlement continues to accumulate, although
its development rate gradually becomes more stable. This suggests that after the first
water-level change, the embankment will experience significant irreversible settlement (i.e.,
residual settlement) with an instance-dependent nature, meaning that as the number of
water-level variations increases, so does the residual settlement. Combined with the results
of indoor dry-wet cycle tests, it can be deduced that the variations in water levels result in
a decrease in soil strength, leading to settlement of pile-supported embankments, and the
settlement pattern is akin to the decaying trend of soil strength.

<!-- Page 14 -->

Buildings 2024, 14, 2661
14 of 21

Figure 17. Variation in groundwater level in Zhedong coastal plain in 2022.

0
365
730
1095
1460
1825
0

2

4

6

8

10

12

Fifth year
Fourth year
Third year
Second year

Settlement (mm)

Time (day)

First year

Figure 18. Settlement of embankment over time under periodic groundwater-level changes.

As shown in Figure 19, along with the periodic changes in water levels, the tensile
force in the geotextile gradually increases. Simultaneously, with the increase in the number
of water-level cyclical variations, its enhancing effect on the tensile stress in the geotextile
becomes more pronounced. This is because the strength of the soil diminishes after dry–wet
cycles, causing increased settlement, while the impact of water-level cyclical variations on
the piles is relatively minor, leading to progressive increases in settlement between the piles
and the soil, further manifested as an increase in the tensile-force value in the geotextile.
Moreover, with the extension of the water-level variation cycle, the increase ratio of the
maximum tensile stress in the geotextile becomes significantly greater. Therefore, in the
design and monitoring of pile-supported embankments, the impact of water-level cyclical
variations on the maximum tensile force in the geotextile should be considered to prevent
embankment collapse due to geotextile failure.

<!-- Page 15 -->

Buildings 2024, 14, 2661
15 of 21

0
1
2
3
4
5

6.7

6.8

6.9

7.0

7.1
Maximum tensile force
Increase ratio of tensile force

Time (year)

Maximum tensile force (kN/m)

1

2

3

4

5

6

Increase ratio of tensile force (%)

Figure 19. Maximum tensile stress in geotextile under periodic groundwater-level changes.

5. Parametric Study on Settlement and Deformation of Pile-Supported Embankments
under Water-Level Cyclic Variations
5.1. Orthogonal Test Method

Orthogonal experimental design is a widely utilized method in scientific research, par-
ticularly for the planning of multi-variable experimental designs. This approach involves
the strategic selection and combination of representative factors within the experiment,
utilizing orthogonal tables for the arrangement of trials, and employing statistical meth-
ods for comprehensive data analysis to assess the impact of each factor. For instance, in
the context of four factors with three levels each, a traditional comparative experimental
approach would necessitate 3<sup>4</sup> = 81 test combinations. However, by employing an L9
orthogonal array, it is possible to achieve similar results with only nine test combinations,
thereby significantly reducing the number of trials and enhancing efficiency. In this study,
the orthogonal experimental design considers four factors at three levels each, and the
experiment is arranged according to the L9 (3<sup>4</sup>) orthogonal array.

The method of range analysis is a commonly employed and efficient technique for
analyzing the results of orthogonal experiments, offering a straightforward and convenient
means to interpret the computed outcomes and accurately establish the relative importance
of various factors affecting the results. In the application of this method, Kij is defined as
the result for the j-th level of the i-th factor, while the average value K<sub>ij</sub> serves as a basis for
determining the optimal level and combination for the i-th factor. R<sub>i</sub>, the range of the i-th
factor, reflects the magnitude of the evaluation indicator’s variation when the levels of the
i-th factor change. By comparing the Ri values of different factors, one can clearly assess
the extent of their influence on the results; a higher R<sub>i</sub> value indicates a greater impact. The
calculation formula for R<sub>i</sub> is as follows:

Ri = max\[Ki1, Ki2, · · ·\] −min\[Ki1, Ki2, · · ·\]
(1)

While the method of range analysis exhibits advantages such as intuitiveness, rapid-
ity, and simplicity in orthogonal experiments, it does have limitations in distinguishing
between the effects of factor-level changes and experimental errors on the variability of
test results. To address these limitations, the method of analysis of variance (ANOVA)
is an indispensable supplement to orthogonal experimental analysis, due to its powerful
analytical capabilities. Variance is a key metric for assessing the level of data scatter and is
fundamental to determining the stability of experimental conditions. When conducting
orthogonal design experiments, variance analysis is performed based on the additivity
principle of Fisher’s sum of squares, utilizing the F-test to delve into the effectiveness of

<!-- Page 16 -->

Buildings 2024, 14, 2661
16 of 21

various influencing factors and their interactions. This method not only identifies and
calculates the variances from different sources, but also reveals the interrelationships be-
tween these variances and the underlying statistical principles, thereby providing a solid
foundation for in-depth analysis of experimental results.

ANOVA is commonly used to test for interactions between factors, and the calculation
formula for the F-value is as shown in Equation (2):

FA = S<sup>A</sup>/ f<sup>A</sup>

S<sub>e</sub>/ f<sub>e</sub>

(2)

where F<sub>A</sub> represents the F ratio for factor A, S<sub>A</sub> is the sum of squares for factor A, S<sub>e</sub> is the
sum of squares for the error of factor A, f<sub>A</sub> is the degrees of freedom for factor A, and f<sub>e</sub>
is the degrees of freedom for the error of factor A. The calculation formula for the sum of
squares for the i-th factor, S<sub>i</sub>, is as shown in Equation (3):

Si = a

b

b
∑
k=1

Kij −K

<sub>2</sub>
(3)

where a represents the number of trials, b is the number of levels for each factor, K<sub>ij</sub> is the
average result for the j-th level of the i-th factor, and K is the overall average of the results.

5.2. Orthogonal Experimental Design Scheme

To investigate the influence of different factors on the settlement and deformation of
pile-supported embankments under the condition of water-level cyclic changes, orthogonal
experimental design was employed, focusing on four critical factors: pile length, pile
spacing, embankment height, and the height of the permanent groundwater level. The
relevant factors and their corresponding different levels are presented in Table 3. By filling
the levels of each influencing factor in a random sequence into the orthogonal table, the
orthogonal experimental scheme, as shown in Table 4, was constructed.

Table 3. Experimental Factors and Their Levels.

Level
A (Pile Length)
B (Pile Spacing)
C (Embankment Height)
D (Groundwater Level)

1
16
3
4
0
2
20
4
5.6
−1.5
3
25
5
7
−3

Table 4. Numerical Orthogonal Experimental Scheme.

Test No.
A (Pile Length)
B (Pile Spacing)
C (Embankment Height)
D (Groundwater Level)

1
16
3
5.6
−1.5
2
16
4
7
0
3
16
5
5.6
0
4
20
4
4
−1.5
5
20
3
7
−3
6
20
4
5.6
−3
7
25
5
7
−1.5
8
25
5
4
−3
9
25
3
4
0

5.3. Analysis of Orthogonal Results

As illustrated in Figure 20, the settlement of the embankment varies with the cyclic
changes in groundwater level, and the settlement caused by the first year’s water level
changes accounts for more than 50% of the total settlement. This is attributed to the

<!-- Page 17 -->

Buildings 2024, 14, 2661
17 of 21

significant strength degradation of the soil after the first dry–wet cycle, as observed from
indoor dry–wet cycling test results.

0
365
730
1095
1460
1825
0

5

10

15

20

25

30

35

40

Settlement (mm)

Time (day)

Test 1
Test 2
Test 3
Test 4
Test 5
Test 6
Test 7
Test 8
Test 9

First year
Second year
Third year
Fourth year
Fifth year

Figure 20. Variation curves of embankment settlement over time in orthogonal tests.

Through the analysis of nine orthogonal experiments, the increase in embankment
settlement after 5 years of cyclic groundwater-level changes is obtained and listed in the
orthogonal table for range analysis. Table 5 reveals that as the pile spacing increases, the
corresponding value of K<sub>ij</sub> also increases, leading to greater embankment settlement under
water-level changes. When the pile spacing is 3 m, 4 m, and 5 m, the values of K<sub>ij</sub> are
6.350, 10.727, and 10.087, respectively, with range (R<sub>i</sub>) values of 11.737. This indicates that
in practical engineering, reducing the pile spacing can mitigate embankment settlement.
Conversely, the lower the constant groundwater level, the smaller the value of K<sub>ij</sub> and
the lesser the embankment settlement under water-level changes. For example, when the
constant groundwater level is 0 m, −1.5 m, and −3 m, the K<sub>ij</sub> values are 15.560, 10.050,
and 9.553, respectively, with a range of 6.007. It is apparent that in regions with lower
groundwater levels, such as in the north, the embankment settlement caused by cyclic
water-level changes is significantly less than that in southern regions. Upon examining
Tables 5 and 6, it is evident that the factors influencing the settlement of pile-supported
embankments under conditions of water-level change are ranked, in descending order of
influence, as pile spacing, pile length, embankment height, and groundwater-level height.

Table 5. Orthogonal Analysis Table for Settlement Increase Caused by Periodic Groundwater
Level Changes.

Test No.
A
(Pile Length/m)

B
(Pile Spacing/m)

C
(Embankment Height/m)

D
(Groundwater Level/m)

Settlement Increment

(mm)

1
1 (16)
1 (3)
2 (5.6)
2 (−1.5)
9.60
2
1 (16)
2 (4)
3 (7)
1 (0)
20.30
3
1 (16)
3 (5)
2 (5.6)
1 (0)
23.69
4
2 (20)
2 (4)
1 (4)
2 (−1.5)
3.80
5
2 (20)
1 (3)
3 (7)
3 (−3)
6.76
6
2 (20)
2 (4)
2 (5.6)
3 (−3)
8.08
7
3 (25)
3 (5)
3 (7)
2 (−1.5)
16.75
8
3 (25)
3 (5)
1 (4)
3 (−3)
13.82
9
3 (25)
1 (3)
1 (4)
1 (0)
2.69

<!-- Page 18 -->

Buildings 2024, 14, 2661
18 of 21

Table 5. Cont.

Test No.
A
(Pile Length/m)

B
(Pile Spacing/m)

C
(Embankment Height/m)

D
(Groundwater Level/m)

Settlement Increment

(mm)

K<sub>ij</sub>

53.59
19.05
20.31
46.68
18.64
32.18
41.37
30.15
33.26
54.26
43.81
28.66

K<sub>ij</sub>

17.863
6.350
6.770
15.560
6.213
10.727
13.790
10.050
11.087
18.087
14.603
9.553
R<sub>i</sub>
11.650
11.737
7.833
6.007

Table 6.
Variance Analysis Table for Settlement Increment Caused by Periodic Groundwater
Level Changes.

Factors
Sum of Squares of Deviations
Sum of Squares of Errors
F Value

A (pile length)
205.393
227.826
0.902
B (pile spacing)
211.085
222.147
0.950
C (embankment height)
111.297
321.918
0.346
D (groundwater level)
66.691
366.534
0.182

Additionally, through the analysis of nine orthogonal experiments, the increase in
tensile force of geotextiles after 5 years of cyclic groundwater level changes is obtained
and analyzed using range analysis. As shown in Table 7, the greater the pile spacing, the
higher the corresponding value of K<sub>ij</sub>, indicating increased tensile force in the geotextiles
and greater differential settlement between piles and soil. When the pile spacing is 3 m,
4 m, and 5 m, the K<sub>ij</sub> values are 0.497, 0.902, and 1.384, respectively, with range (R<sub>i</sub>) values
of 0.887. Hence, in regions with significant groundwater-level changes, the impact of pile
spacing on differential settlement should be thoroughly considered in practical engineering.
Table 7, along with Table 8, reveals that the factors influencing the tensile force of geotextiles
in pile-supported embankments under conditions of water-level change are ranked, in
descending order of influence, as pile spacing, pile length, groundwater-level height, and
embankment height.

Table 7. Orthogonal Analysis Table for Tensile Force Increment Caused by Periodic Groundwater
Level Changes.

Test No.
A
(Pile Length/m)

B
(Pile Spacing/m)

C
(Embankment Height/m)

D
(Groundwater Level/m)

Tensile Force Increment

(kN/m)

1
1 (16)
1 (3)
2 (5.6)
2 (−1.5)
0.388
2
1 (16)
2 (4)
3 (7)
1 (0)
0.840
3
1 (16)
3 (5)
2 (5.6)
1 (0)
1.360
4
2 (20)
2 (4)
1 (4)
2 (−1.5)
0.930
5
2 (20)
1 (3)
3 (7)
3 (−3)
0.747
6
2 (20)
2 (4)
2 (5.6)
3 (−3)
0.936
7
3 (25)
3 (5)
3 (7)
2 (−1.5)
1.370
8
3 (25)
3 (5)
1 (4)
3 (−3)
1.421
9
3 (25)
1 (3)
1 (4)
1 (0)
0.355

K<sub>ij</sub>

2.588
1.490
2.706
2.555
2.613
2.706
2.684
2.688
3.146
4.151
2.957
3.104

K<sub>ij</sub>

0.863
0.497
0.902
0.852
0.871
0.902
0.895
0.896
1.049
1.384
0.986
1.035
R<sub>i</sub>
0.186
0.887
0.091
0.183

<!-- Page 19 -->

Buildings 2024, 14, 2661
19 of 21

Table 8. Variance Analysis Table for Tensile Force Increment Caused by Periodic Groundwater
Level Changes.

Factors
Sum of Squares of Deviations
Sum of Squares of Errors
F Value

A (pile length)
0.066
1.219
0.054
B (pile spacing)
1.183
0.595
1.987
C (embankment height)
0.015
1.272
0.012
D (groundwater level)
0.055
1.231
0.044

6. Summary and Conclusions

The present study delves into the attenuation characteristics of silty clay under alter-
nating dry–wet cycles through direct shear tests. A comprehensive numerical simulation
model of a pile-supported embankment in full section under variable water levels has been
developed, and its validity has been corroborated with engineering field data. Utilizing
this model, the study elucidates the regulatory patterns of groundwater-level fluctuations
on pile-supported embankments, analyzing the impact of constant groundwater-level
height, rate of groundwater-level variation, and periodic groundwater-level changes on
embankment settlement. Finally, based on orthogonal tests, the relative influence of vari-
ous factors on embankment settlement deformation under cyclic water-level changes has
been determined.

Direct shear tests conducted under different dry–wet cycles indicate that both the
cohesion and internal friction angle of the silty clay decrease incrementally with increasing
cycles of dry–wet alternation. The strength of the soil mass exhibits a rapid decline in the
initial stages, which gradually slows and stabilizes, with the first dry–wet cycle exerting
the most significant impact.

Results from the full-section numerical simulation model of the pile-supported em-
bankment reveal that a higher constant groundwater head results in greater settlement of
the soil between piles, though this effect on pile settlement is negligible. Concurrently, as
the groundwater head decreases, the soil arching effect intensifies, transferring more load
from the soil to the pile heads, which in turn reduces soil settlement between piles, lowers
the uniform settlement surface of the embankment, and correspondingly diminishes the
maximum tensile stress on the geogrids. The simulation further suggests that as the water
level continues to drop, the effective stress within the soil gradually increases, leading to
continuous compaction of the soil layers and settlement deformation of the ground surface.
However, the maximum tensile stress in the geogrids follows a pattern of initial decrease
followed by increase. This is due to the fact that in the initial stages of declining groundwa-
ter levels, the uneven settlement of the pile-soil system is significantly affected by the soil
arching effect, thereby reducing the peak tensile force in the geogrids. As the groundwater
level falls further, the uneven settlement of the pile-soil system is more greatly influenced
by the increased effective stress in the soil, leading to an increase in the maximum tensile
stress in the geogrids. Furthermore, the settlement values of the soil between piles exhibit a
trend of initially rapid reduction followed by stability under conditions of increased rate of
groundwater-level decline and longer cyclic periods of water-level changes. Moreover, the
maximum tensile stress in the geogrids continues to increase with the intensification of the
rate of groundwater-level decline and the cyclicity of water-level changes. These findings
confirm that both the rate of groundwater-level decline and the cyclic variation in water
levels significantly influence soil settlement and the maximum tensile stress in geogrids.
Such factors should be taken into account in engineering design, construction, and monitor-
ing to enhance the safety and long-term stability of pile-supported embankments during
construction and throughout their service life.

Finally, through orthogonal tests of pile-supported embankments under cyclic groundwater-
level changes, it has been identified that the influencing factors on the central settlement of
the embankment, from significant to minor, under cyclic water-level changes are pile spacing,
pile length, embankment height, and constant groundwater-level height, in that order. The

<!-- Page 20 -->

Buildings 2024, 14, 2661
20 of 21

factors affecting the tensile stress in the geogrids are ranked as pile spacing, pile length, constant
groundwater-level height, and embankment height. Future research will further examine the
impact of traffic loads on pile-supported embankments and elucidate the settlement deforma-
tion patterns of pile-supported embankments under the coupled action of groundwater levels
and traffic loads.

Author Contributions: Conceptualization, methodology, writing—original draft preparation, J.Y.; data
curation, supervision, validation, K.W.; visualization, investigation, Z.Q.; software, writing—reviewing
and editing, X.W. All authors have read and agreed to the published version of the manuscript.

Funding: This work was supported by the Natural Science Foundation of China \[grant numbers
52378467, 52109139, 52278373\].

Data Availability Statement: The data presented in this study are available on request from the
corresponding author.

Acknowledgments: This project was supported by the Engineering Research Center of Ministry of
Education for Renewable Energy Infrastructure Construction Technology. The authors would also
like to thank all the reviewers who participated in the review of this manuscript.

Conflicts of Interest: The authors declare that they have no known competing financial interests or
personal relationships that could have appeared to influence the work reported in this paper.

References

1.
Chen, R.P.; Liu, Q.W.; Wang, H.L.; Liu, Y.; Ma, Q.L. Performance of Geosynthetic-Reinforced Pile-Supported Embankment on Soft
Marine Deposit. Proc. Inst. Civ. Eng.-Geotech. Eng. 2020, 174, 627–644. \[CrossRef\]
2.
Pan, G.; Liu, X.; Yuan, S.; Wang, Y.; Sun, D.; Feng, Y.; Jiang, G. A Field Study on the Arching Behavior of a Geogrid-Reinforced
Floating Pile-Supported Embankment. Transp. Geotech. 2022, 37, 100795. \[CrossRef\]
3.
Tuan, A.P. Design and Analysis of Geosynthetic-Reinforced and Floating Column-Supported Embankments. Int. J. Geotech. Eng.
2021, 16, 1276–1292. \[CrossRef\]
4.
Wu, G.Q.; Zhao, M.H.; Zhang, C.F. Experimental Investigation on the Evolution of Soil Arching in Cohesive Soils Using a Dic
Technique. Int. J. Geomech. 2024, 24, 04023270. \[CrossRef\]
5.
Tao, F.J.; Xu, Y.; Zhang, Z.; Ye, G.B.; Han, J.; Cheng, B.N.; Liu, L.; Yang, T.L. Progressive Development of Soil Arching Based on
Multiple-Trapdoor Tests. Acta Geotech. 2023, 18, 3061–3076. \[CrossRef\]
6.
Smith, E.J.; Bouazza, A.; King, L.E.; Rowe, R.K. New Insights into Soil Arching Behaviour in Column-Supported Embankments.
Can. Geotech. J. 2022, 59, 901–921. \[CrossRef\]
7.
Zhuang, Y.; Wang, K.; Hu, S.; Zhang, X.; Cui, X. Finite-Element Analysis on the Tensile Membrane Effect in Geogrid Reinforced
Piled Embankment under Dynamic Loading. Geofluids 2022, 2022, 1620624. \[CrossRef\]
8.
Zhang, H.R.; Dong, X.Q.; Zhang, X.D.; Xie, M.X. Analytical Method for Evaluating the Tensioned Membrane Effect in the
Geosynthetic-Reinforced Unsaturated Embankment Soil Subjected to Localized Sinkholes. Eur. J. Environ. Civ. Eng. 2023, 28,
1658–1677. \[CrossRef\]
9.
Pham, T.A. Analysis of Geosynthetic-Reinforced Pile-Supported Embankment with Soil-Structure Interaction Models. Comput.
Geotech. 2020, 121, 103438. \[CrossRef\]
10.
Pham, T.A.; Dias, D. 3D Numerical Study of the Performance of Geosynthetic-Reinforced and Pile-Supported Embankments.
Soils Found. 2021, 61, 1319–1342. \[CrossRef\]
11.
Guo, W.; Huang, Y.; Ren, Y. A Simplified Analysis of a Configuration of Geosynthetic Reinforcement in GRPS Embankments.
Geotext. Geomembr. 2023, 51, 2–16. \[CrossRef\]
12.
Liu, X.; Wang, Y.; Leung, A.K. Numerical Investigation of Rainfall Intensity and Duration Control of Rainfall-Induced Landslide
at a Specific Slope Using Slope Case Histories and Actual Rainfall Records. Bull. Eng. Geol. Environ. 2023, 82, 333. \[CrossRef\]
13.
Li, Y.; Shi, W.; Aydin, A.; Beroya-Eitner, M.A.; Gao, G. Loess Genesis and Worldwide Distribution. Earth-Sci. Rev. 2020, 201,
102947. \[CrossRef\]
14.
Li, S.; Wu, N.; Liu, G. Stability Analysis of Slopes Subjected to Transient Unsaturated Seepage Effect Considering Hydromechanical
Coupling Effect. Int. J. Geomech. 2022, 22, 04022078. \[CrossRef\]
15.
Wang, H.; Zou, J.; Wu, W.; Ni, W. Assessing Unsaturated Permeability of Loess under Multiple Rainfalls. Eng. Geol. 2023, 324,
107280. \[CrossRef\]
16.
Yuan, B.X.; Chen, W.J.; Li, Z.H.; Zhao, J.; Luo, Q.Z.; Chen, W.W.; Chen, T.Y. Sustainability of the polymer SH reinforced recycled
Granite Residual Soil: Properties, physicochemical mechanism and applications. J. Soils Sediments 2023, 23, 246–262. \[CrossRef\]
17.
Xiao, Y.; Liu, S.; Wu, H.; Shi, J.; Liu, H. Strengths and Infinite Slope Stability of Unsaturated Soils. Int. J. Geomech. 2023, 23,
04023237. \[CrossRef\]

<!-- Page 21 -->

Buildings 2024, 14, 2661
21 of 21

18.
Duan, G.; Song, F.; Wang, H.; Rodriguez-Dono, A.; Wang, L.; Chen, J. Stability Analysis of Unsaturated Loess Slopes Subjected to
Extreme Rainfall Incorporating Creep Effects. Comput. Geotech. 2024, 169, 106231. \[CrossRef\]
19.
Yuan, B.X.; Liang, J.K.; Lin, H.Z.; Wang, W.Y.; Xiao, Y. Experimental Study on Influencing Factors Associated with a New Tunnel
Waterproofing for Improved Impermeability. J. Test. Eval. 2024, 52, 344–363. \[CrossRef\]
20.
Vo, D.N.; Pham, M.T.; Le, V.A.; To, V.N. Load Transfer Acting in Basal Reinforced Piled Embankments: A Numerical Approach.
Transp. Infrastruct. Geotechnol. 2022, 11, 1–21. \[CrossRef\]
21.
Wang, T.; Ma, H.; Liu, K.; Luo, Q.; Xiao, S. Load Transfer and Performance Evaluation of Piled Beam-Supported Embankments.
Acta Geotech. 2022, 17, 4145–4171. \[CrossRef\]
22.
Zhang, X.; Zhuang, Y.; Hu, S.; Dong, X. A Simplified Method for Assessing the Serviceability Performance of Geosynthetic
Reinforced and Pile-Supported Embankment. Geotext. Geomembr. 2022, 50, 1214–1229. \[CrossRef\]
23.
Palmeira, E.; Melchior Filho, J.; Fonseca, E. An Evaluation of Reinforcement Mechanical Damages in Geosynthetic Reinforced
Piled Embankments. Soils Rocks 2022, 45, e2022000522. \[CrossRef\]
24.
Zhang, J.; Jiang, T.; Wang, X.; Liu, C.; Huang, Z. Influences of Drying and Wetting Cycles and Compaction Degree on Strength of
Yudong Silt for Subgrade and Its Prediction. Adv. Civ. Eng. 2018, 2018, 1364186. \[CrossRef\]
25.
Chiu, C.F.; Ni, X.W.; Zhang, L.S. Effect of Hydraulic Hysteresis on Shear Strength of Unsaturated Clay and Its Prediction Using a
Water Retention Surface. Eng. Geol. 2014, 173, 66–73. \[CrossRef\]
26.
Tang, C.S.; Cheng, Q.; Leng, T.; Shi, B.; Zeng, H.; Inyang, H.I. Effects of Wetting-Drying Cycles and Desiccation Cracks on
Mechanical Behavior of an Unsaturated Soil. CATENA 2020, 194, 104721. \[CrossRef\]
27.
Xu, C.; Liang, L.; Chen, Q.; Luo, W.; Chen, Y.F. Experimental Study of Soil Arching Effect under Seepage Condition. Acta Geotech.
2019, 14, 2031–2044. \[CrossRef\]
28.
Deng, X.; Zhu, Z. Effect of Matrix Suction on the Shear Strength Characteristics of Reinforced Granite Residual Soil. Front. Mater.
2023, 10, 1–13. \[CrossRef\]
29.
Ramanathan, A.; Versini, P.A.; Schertzer, D.; Perrin, R.; Sindt, L.; Tchiguirinskaia, I. Stochastic Simulation of Reference Rainfall
Scenarios for Hydrological Applications Using a Universal Multi-Fractal Approach. Hydrol. Earth Syst. Sci. 2022, 26, 6477–6491.
\[CrossRef\]
30.
Magrì, S.; Solimano, M.; Delogu, F.; Del Giudice, T.; Quagliati, M.; Cicoria, M.; Silvestro, F. Modelling Rainfall-Induced Landslides
at a Regional Scale, a Machine Learning Based Approach. Landslides 2024, 21, 573–582. \[CrossRef\]
31.
Mohammed, H.A.; Hassan, H.A.; Masood, G.G. Behaviour of Unsaturated Subgrade Soil under Highway Load. Diyala J. Eng. Sci.
2018, 12, 23–33. \[CrossRef\]
32.
Dong, L.; Niu, B.; Hu, S.; Su, Y. Research on the Influence Law of Bridge Foundation Settlement with Seasonal Underground
Water Level Change on High Speed Railway. Jpn. Geotech. Soc. Spec. Publ. 2016, 2, 1407–1411. \[CrossRef\]
33.
Morsy, A.M.; Helm, P.R.; El-Hamalawi, A.; Smith, A.; Hughes, P.N.; Stirling, R.A.; Dijkstra, T.A.; Dixon, N.; Glendinning, S.
Development of a Multiphase Numerical Modeling Approach for Hydromechanical Behavior of Clay Embankments Subject to
Weather-Driven Deterioration. J. Geotech. Geoenviron. Eng. 2023, 149, 04023062. \[CrossRef\]
34.
Jiang, H.; Bian, X.; Chen, Y.; Han, J. Impact of Water Level Rise on the Behaviors of Railway Track Structure and Substructure:
Full-Scale Experimental Investigation. Transp. Res. Rec. J. Transp. Res. Board 2015, 2476, 15–22. \[CrossRef\]
35.
Wang, H.L.; Chen, R.P.; Cheng, W.; Qi, S.; Cui, Y.J. Full-Scale Model Study on Variations of Soil Stress in Geosynthetic-Reinforced
Pile-Supported Track Bed with Water Level Change and Cyclic Loading. Can. Geotech. J. 2019, 56, 60–68. \[CrossRef\]
36.
Liu, H.L.; Charles, W.W.N.; Fei, K. Performance of a Geogrid-Reinforced and Pile-Supported Highway Embankment over Soft
Clay: Case Study. J. Geotech. Geoenviron. Eng. 2007, 133, 1483–1493. \[CrossRef\]
37.
Lei, H.Y.; Wan, Y.F.; Feng, S.X. Study on Long-Term Settlement Law and Prediction of Deep Beach Soft Soil Subgrade under
Different Tidal Levels. J. Tianjin Univ. 2022, 55, 584–595.

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
