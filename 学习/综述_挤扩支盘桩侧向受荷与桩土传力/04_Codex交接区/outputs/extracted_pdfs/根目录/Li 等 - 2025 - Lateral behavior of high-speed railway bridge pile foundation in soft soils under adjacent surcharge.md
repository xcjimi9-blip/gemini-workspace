<!-- Page 1 -->

Original article

Lateral behavior of high-speed railway bridge pile foundation in soft soils
under adjacent surcharge loads considering time-dependent characteristics

Shuanglong Li <sup>a</sup>, Zhiping Deng <sup>a,\*</sup>, Limin Wei <sup>b</sup>, Qiaoxiong Chen <sup>c</sup>, Yang Zhang <sup>a</sup>, Feifei He <sup>a</sup>

a School of Hydraulic Engineering, Nanchang Institute of Technology, Nanchang 330099, China
b School of Civil Engineering, Central South University, Changsha 410075, China
c Teacher Development Center, Nanchang Institute of Technology, Nanchang 330099, China

A R T I C L E I N F O

Keywords:
Bridge pile foundation
Soft soil
Passive load
Time-dependent response
Soil-arching stress

A B S T R A C T

The adjacent surcharge caused by improper soil dumping and irregular backfilling poses a huge threat to the safe
service of high-speed railway bridge pile foundations in soft soils. In this study, multiple-case field prototype tests
including different surcharge distances and loading values and a numerical model embedded with a soft soil
material subroutine were carried out to investigate the time-dependent lateral behavior of bridge piles. The time-
dependent mechanism of pile-soil interaction was revealed by characterizing the variations of the additional
lateral load acting on the pile shaft, the soil-arching stress between piles, and the plastic deformation in the soil
around piles. The results show that with increasing load duration, the bending moment and deflection of the pile
increase gradually, and their distribution is closely related to the thickness and location of the soft soil layer.
Furthermore, the horizontal soil-arching between piles underwent the stages of stabilization, local damage, and
plastic flow, in which the passive load acting on the pile side continued to increase until it stabilized, resulting in
time-dependent lateral deflection of the pile foundation. Consolidation parameters and pile-soil stiffness ratios
also have a significant effect on the time-dependent behavior of pile responses. The conclusions obtained can
provide a valuable reference for engineering applications to predict the long-term behavior of bridge piles.

1. Introduction

With the continuous densification of high-speed rail networks, the
safe service of high-speed railway bridge pile foundations is facing
greater challenges. Irregular construction (such as surcharge loads, ex­
cavations, and buildings) near a pile foundation inevitably causes soil
movement and further increases the additional lateral load acting on the
pile shaft. The safety of such piled foundations may be compromised by
the additional lateral load if not designed properly, which may lead to
damage to the bridge superstructure (such as the deviation of railway
lines, the dislocation between rails and base slabs, and damage to pier
supports, as shown in Fig. 1), especially in soft soil areas \[1–4\]. Under
long-term loads, the deformation of soft soil exhibits a significant
time-dependent characteristic (TDC) \[5–8\], which is mixed with the
primary consolidation effect \[9,10\] and secondary consolidation effect
(creep effect) \[5,8,11\]. For pile foundations in soft soils, the
time-dependent deformation of the soft soil causes variations in the pile
foundation behavior over time.

Piles subjected to additional loads caused by lateral soil movement

are called "passive piles" \[12\]. To predict the deflection of passive piles,
classic analytical methods have been proposed, such as the elastic theory
method \[13\], the two-stage method \[14\], the earth pressure method
\[15\], and the strain wedge method \[16\]. However, in these studies, the
determination of soil displacement field, passive load, and strain wedge
lack the consideration of the TDC. In addition, many tests that reflect
different concerns were developed to reveal the mechanism of pile-soil
interactions. For example, Guo and Qin \[17\] conducted a series of
tests to obtain the induced shear force, bending moment, and deflection
of piles under soil movement and proposed a simplified expression to
predict pile responses. Suleiman et al. \[18\] carried out a large number of
model tests using a state-of-the-art facility to obtain refined distributions
of passive pressures induced by soil lateral movement and concluded
that the moving soil applied a linearly increasing pressure along the pile
length above the sliding surface. Al-abboodi and Sabbagh \[19\] con­
ducted tests on the effect of soil movement on the deformation of pile
foundations under axial loading considering the complex interaction
effects of piles, cap, and subsoil. However, these studies only used sand
and did not further use soft soils to carry out tests, especially for the

\* Correspondence to: Nanchang Institute of Technology, Tianxiang Road, Nanchang 330099, China.
E-mail address: dzhiping@126.com (Z. Deng).

Contents lists available at ScienceDirect

Alexandria Engineering Journal

journal homepage: www.elsevier.com/locate/aej

https://doi.org/10.1016/j.aej.2024.10.044
Received 18 May 2024; Received in revised form 2 September 2024; Accepted 10 October 2024

Alexandria Engineering Journal 110 (2025) 451–467

Available online 14 October 2024
1110-0168/© 2024 The Author(s). Published by Elsevier B.V. on behalf of Faculty of Engineering, Alexandria University. This is an open access article under the
CC BY-NC-ND license ( http://creativecommons.org/licenses/by-nc-nd/4.0/ ).

<!-- Page 2 -->

time-dependent deformation tests under long-term loads. Therefore, the
conclusions obtained are not completely applicable to passive piles in
soft soils.

For passive piles in soft soils, especially those related to embankment
constructions, surcharge loads, and piled bridge abutments, several
studies have been carried out by using field observations \[4\], small-scale
model tests \[20\], centrifuge tests \[6,9\], and numerical methods \[10,21,
22\]. Based on these studies, some methods and theories to predict pile
responses under different conditions have been developed. In some of
these studies \[20,23\], the loading process in soft soil was approximated
as an undrained process, ignoring the consolidation effect in the pile-soil
interaction, which is reasonable for a relatively short load duration. For
a longer load duration, the consolidation effect not only increases pile
displacement \[4,10\] but also changes the deflection trend of piles and
soil properties \[9\].

Notably, however, the previous studies mainly considered only the
influence of the primary consolidation effect on the pile responses,
ignoring the influence of the secondary consolidation effect (creep ef­
fect) \[24,25\], and did not reveal in detail the mechanism of pile behavior
variation with time, especially in terms of the additional load acting on
the pile shaft and the soil stress between piles. In addition, field proto­
type tests of passive piles in soft soils that consider the TDC under
different surcharge loads are relatively rare at present, resulting in
scarce test data that can be referenced.

In this study, a series of field prototype tests were carried out to
investigate the time-dependent changes in pile responses under sur­
charge loads with different distances and magnitudes. The Extended
Koppejan model was developed and programmed into a user-defined
material (UMAT) subroutine using the Abaqus program to reproduce
the TDC of soft soil lateral deformation in the field prototype tests. A
simplified 3D FEM model with the UMAT was proposed to reveal the
mechanism of pile-soil interaction variation with time by characterizing
the pile responses, the additional load acting on the pile shaft, and the
soil-arching stress between piles.

2. Field prototype testing

2.1. Description of the tests

The field test site was located in a soft soil area near a high-speed
railway freight station in China as shown in Fig. 2. A field investiga­
tion found that some bridge pile foundations were deflected due to
adjacent long-term surcharge loads, resulting in slight lateral deviation
of the bridge piers. To further explore the mechanism of pile-soil
interaction in soft soil areas and the evolution of pile responses with
time, a series of field prototype tests were carried out.

The field test site consisted mainly of silt and silty clay with a total
thickness of approximately 44.0 m, which was underlain by a medium
sand layer. The soil layer thickness and mechanical properties deduced
from geological surveys and comprehensive laboratory tests (e.g. triaxial

consolidation drainage tests, permeability tests) are shown in Table 1. In
the table, the internal friction angles were the critical state friction an­
gles of the in-situ soil samples. The groundwater level in the field test
site was approximately 1.5 m below the ground surface. Based on the
dimensions of the prototype pile foundation (e.g., pile diameter, pile
spacing), a single-row pile group consisting of three bored piles
embedded with reinforcement cages was adopted. The bored piles
consisted of grade C40 concrete and reinforcement cages. The rein­
forcement cage was embedded with 20 main bars of 16 mm diameter,
type HPB300. The dimensions of the piles and cap are shown in Fig. 3,
and the property parameters of piles are shown in Table 2. According to
the calculation method provided by the specification \[26\], the elastic
modulus of piles was 33.6 GPa, and the contribution of internal rein­
forcement was considered. Based on the formula for the pile-soil stiff­
ness ratio provided by Poulos \[13\] and Meyerhoff \[27\]:

Kr = E<sup>p</sup>I<sup>p</sup>

E<sub>s</sub>L<sub>p</sub>

4
(1)

where E<sub>p </sub>and I<sub>p </sub>are the elastic modulus and moment of inertia of the
pile, respectively, E<sub>s </sub>is the average horizontal soil modulus along the
pile, and L<sub>p </sub>is the pile length. The Kr was calculated to be 1.2E-5. The
pile was thus classified as a flexible pile as Kr &lt; 0.01 \[27\].

To measure the deflection and bending moment of the piles, concrete
strain gauges (SGs) were tied to the symmetrical main steel bars of the
reinforcement cage (see Fig. 3c). The concrete strain gage type is JMZX-
215HAT, manufactured by JinMa Company, Changsha, China, with a
range of ±1500 με and a sensitivity of 0.1 με. In addition, a monitoring
system including a total station (TS) and four prisms arranged on the pile
cap was established to measure the displacement and rotation of the pile
cap and calibrate the pile top displacement, as shown in Fig. 3a and
Fig. 3b. The prism was measured by the total station with an accuracy of
1.5 mm at 30-minute intervals. Six inclinometers (IC1-IC6) with a single
length of 45.0 m were embedded in the foundation to monitor the lateral
horizontal displacement of the soil. The inclinometer type is a MEMS
inclinometer sensor, manufactured by Sinco in the USA, with a range of
±15<sup>◦</sup>and a sensitivity of ±0.05 mm/m.

2.2. Testing procedure

In the test, soil bags were used to simulate the adjacent surcharge
loads with a height of H, a width of B, and a length of 25.0 m (see Fig. 3).
All tests were conducted at the same site, as parallel tests at different
sites require large testing time and testing costs. Tests at the same site
inevitably triggered the superimposed effect of the former case on the
latter. To minimize the influences of the changes in soil properties
caused by the superimposed effect, a scheme to move the soil bag from
far to near was adopted. The surcharge cases with different distances
and different load magnitudes were realized through the superposition
of soil bags (see Fig. 4). The surcharge distance S included 15.0 m,
10.0 m, and 5.0 m, and the surcharge load Q was determined by the

Fig. 1. Damage of bridge superstructure caused by soil lateral movement (a. deviation of railway lines; b. dislocation between rails and base slabs; c. damage to
pier supports).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

452

<!-- Page 3 -->

height H of the superimposed soil bags, and its values were 40.0 kPa,
55.0 kPa, and 70.0 kPa. Each test number was denoted by the letters "S"
and "Q" and their corresponding values, and the last number represents
the surcharge load duration (unit: day). The soil bag was constructed in
one day for each case. To examine the time-dependent behavior of pile
deformation, the duration of each case was set to contain 3 or 7 days.
During the loading duration, the soil deformation and pile deflection
were monitored daily to record their changes over time. After the load
duration of the previous case was completed, the soil bag construction of
the subsequent case would begin.

2.3. Test results and discussion

2.3.1. Soil lateral displacement under surcharge loading
The test results of IC3 were taken as an example to analyze the lateral
deformation characteristics of the soft soil. Fig. 5a shows the lateral
displacement distribution of the soil along the depth. Under different
surcharge cases, the distribution pattern of the soil lateral displacement
along the depth was the same. Overall, the soil lateral displacement
shows an "inverted triangle" shape, which was consistent with the dis­
tribution pattern proposed by Bolton \[28\]. The lateral displacement of
the backfills, silt layer, and muddy-silty clay layer was significantly

higher than that of the silty clay layer. The soil displacement at a depth
of less than 20 m gradually tended to be zero.

Fig. 5b shows the time-dependent development of the soil lateral
displacement under Case S10Q70. The soil displacement gradually
increased with the increase in load duration. The maximum lateral
displacement of the soil increased by about 25 % at t=3 days compared
to t=1 day. In addition, the displacement distribution along the depth
remained unchanged with time.

2.3.2. Pile responses under surcharge loading
The pile bending moment was converted from the measured
compressive strain and tensile strain on pile sides, and the pile deflection
was obtained from the double integral calculation of the bending
moment \[29\]. For some measurement points with abnormal data, the
authors smoothed the pile deflection in the conversion process. To
improve the reliability of the measured data, the pile top displacement
measured by the TS was used to correct the pile deflection. The bending
moment and pile deflection under different cases are shown in Fig. 6.
Positive and negative bending moments denote that the pile bends to­
ward and away from the surcharge load, respectively, and positive pile
deflection denotes that the pile moves away from the surcharge load
(similarly hereinafter). It is worth noting that the pile settled (i.e., pile

Fig. 2. The location of the field test site in this paper.

Table 1
Mechanical parameters of soil layers.

Main soil layers
Thickness
h (m)

Natural water content
ω (%)

Natural density
ρ (kg/m<sup>3</sup>)

Void ratio
e

Permeability coefficient
k (cm/s)

Cohesion
c’ (kPa)

Friction angle
φ’ (<sup>◦</sup>)

Backfill layer
3.6
—
1800
—
—
5
15
Silt layer
9.2
53.1
1642
1.508
6.004E−06
15.6
11.5
Muddy-silty clay layer
12.2
35.2
1733
1.076
1.431E−06
25.6
11.9
Silty clay layer
22.4
33.0
1742
1.024
1.309E−06
26.3
12.3
Medium sand layer
&gt;12.6
—
1892
—
—
—
24

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

453

<!-- Page 4 -->

top settlement) due to negative skin friction in addition to lateral
deformation in the field tests. Such settlement might affected the pile
deflection, but it will not be discussed in this paper.

The distribution of the measured bending moment along the depth is
not smooth, possibly because individual SGs tied to the steel bars were
disturbed during the concrete pouring process, resulting in inaccurate
measurement results (i.e., the measuring point at a depth of 5.0 m).
Nevertheless, the following rules from the distribution profiles of pile
deflection and bending moment can be determined. (1) The pile moved
away from the surcharge load due to a relatively fast construction rate,
which is consistent with the conclusions obtained by Wang et al. \[9\]
through centrifuge tests, and with increasing load duration, the pile
deflection further increased. (2) The bending moment and pile
displacement increased significantly with an increase in the surcharge

load or a decrease in the surcharge distance. (3) In the pile segments
close to the ground (depth range of about 0–7 m), a slight reverse
bending (positive bending moment) was triggered by the soil resistance.
The transition depth between the positive and negative bending moment
was near the interface between the backfill layer and the silt layer, and
the depth of the maximum bending moment was near the interface be­
tween the silt layer and the underlying muddy-silty clay layer.
Furthermore, from the distribution of the pile deflection, the embedded
effect on the pile from the soil below the silt layer was gradually
strengthened, indicating that the additional load acting on the pile shaft
was mainly generated in the silt layer. (4) Under different surcharge
loads, the depth of the maximum bending moment remained unchanged
(see the depth T in Fig. 6). The reason is that due to the influence of the
thickness and depth of the soft soil layer, the lateral movement of the soil
induced by the surcharge load mainly occurred in the soft soil layer,
which results in the passive load suffered by the pile mainly concen­
trating in the soft soil range, and thus the surcharge loading at different
distances and loads did not change the pile force pattern. In this case, the
bending moment distribution of the pile remained unchanged, and the
depth at which the maximum bending moment was located was also
unchanged. (5) From the test results, the distribution of pile response
was significantly affected by the thickness of the soft soil layer and the
depth where it was located. When the soft soil layer is thinner, the range

Fig. 3. Schematic diagram of the field prototype test (a. longitudinal section of the test site; b. schematic plan of the test site; c. layout of the strain gauges).

Table 2
Property parameters of piles.

Property
item
of piles

Diameter
(m)

Length
(m)

Spacing
(m)

Elastic
modulus
(GPa)

Type

Values
1.0
45.0
3.0
33.6
Pile-cap fixed
connection

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

454

<!-- Page 5 -->

of the soil triggered by the surcharge load to move laterally is limited,
resulting in a small range of pile deformation. When the soft soil layer is
thicker, the range of the soil triggered by the surcharge load to move
laterally is large, resulting in a significantly different pile response from
the former. This is verified in the subsequent numerical results.

Fig. 7 shows the variations in the pile responses with time under Case
S5Q70. As the load duration increased, the bending moment and pile
displacement showed a significant nonlinearly increase until they sta­
bilized. Quantitatively, the maximum bending moments and displace­
ments increased by approximately 17.2 % and 21.9 %, respectively,
from day 1 to day 4, and by approximately 8.4 % and 3.2 %, respec­
tively, from day 4 to day 7. In addition, a phenomenon in which the

profile of pile responses along the depth did not change with time but
continued to increase from the original values can be observed, indi­
cating that the additional load acting on the pile side that increased with
time was mainly generated in the silt layer.

Although the significant time-dependent behavior of the pile was
observed through the above field tests, the internal mechanism of the
pile-soil interaction with time has not been fully revealed. Therefore,
numerical simulation was adopted to further study this issue.

Fig. 4. Schematic diagram of different test cases (a. Case S15Q40–1; b. Case S15Q55–1; c. Case S15Q70–3; d. Case S10Q55–1; e. Case S10Q70–3; f. Case S5Q55–1; g.
Case S5Q70–7).

Fig. 5. Soil lateral displacement under different loading conditions (a. lateral displacement distribution of ic3; b. time-dependent effect).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

455

<!-- Page 6 -->

3. Numerical simulation

3.1. FEM model

To better understand changes in pile-soil interaction behavior with
time, a simplified 3D FEM model based on the field prototype test was
developed using the ABAQUS software. Model dimensions of 160 m in
length, 105 m in width, and 60 m in height were determined to mini­
mize the influence of the boundary on the calculation results, as shown
in Fig. 8. The model consisted of a pile-cap structure and five soil layers
(see Table 1). The soils were meshed using the C3D8P type element. The
mesh of the soils near the pile group was refined to obtain a more precise
evaluation of the pile behavior, which consisted of a total of 72,844
nodes and 79,499 elements with a minimum grid length of 0.09 m, and
in particular, the vertical mesh of the silt layer and the muddy-silty clay
layer was refined with a minimum mesh length of 0.21 m.

Considering the large scale of the FEM model, the reinforcement cage
inside the pile was not modeled. However, according to the specification
\[26\], the composite elastic modulus (E<sub>p</sub>) of the pile was calculated to
reflect the improvement effect of the reinforcement cage. The pile

Fig. 6. Pile responses under different loading conditions (a. bending moment; b. pile deflection).

Fig. 7. Time-dependent effect of pile responses under Case S5Q70 (a. bending moment; b. pile deflection).

Fig. 8. The FEM model.

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

456

<!-- Page 7 -->

foundation model was meshed using the C3D8 type element, which
consisted of a total of 2718 nodes and 1924 elements.

To obtain accurate simulation results, the mechanical contacts be­
tween the piles and the surrounding soil should be defined properly \[30,
31\]. Based on the zero-thickness contact element with duplicated nodes
\[32\], three pairs of contact interfaces were defined, namely, pile cap-soil
contact, pile side-soil contact, and pile bottom-soil contact. A "hard
contact" algorithm was applied to reflect the normal behavior of the
contact interface and a "penalty function" was used to evaluate the
tangential behavior. The tangential friction coefficient (f<sub>c</sub>) was deter­
mined with the formula f<sub>c</sub>=tan(0.75φ) (where φ is the effective friction
angle of soil) and the results from the numerical back-analyses of
centrifuge tests \[9,33\]. The f<sub>c </sub>values of three pairs of contact interfaces
were 0.19, 0.25, and 0.30, respectively. The influence of soil bag
deformation on the foundation was ignored in the model, and the sur­
charge load was simplified to surface pressure \[22\].

Changes in pore water pressure in the soil were considered under the
surcharge load. The water table was defined at 1.5 m below the ground
surface. According to the water table, the initial pore water pressure in
each soil layer was defined. During the pore pressure dissipation phase,
the surrounding and bottom boundaries were defined as impermeable
boundaries, and the plane at a depth of 1.5 m below the ground surface
was defined as the zero pore pressure plane, where pore water could be
freely drained.

3.2. Material constitutive model of the soft soil

To adequately reflect the time-dependent lateral deformation of the
soft soil under vertical surcharge loading, the Extended Koppejan model
\[34\] previously proposed by the authors was adopted to describe the soft
soil in the FEM model.

The Koppejan model \[5\] takes into account the deformation char­
acteristics of the primary and secondary consolidation (creep) phases
and is very suitable for describing highly compressible saturated soft
soils with the following strain expressions:

ε<sub>ps</sub> =

\[ 1

C<sub>p</sub>

+ 1

C<sub>s</sub>

lg(t)

\]

ln

( σ

σ<sub>0</sub>

)

(2)

where C<sub>p </sub>is the primary consolidation coefficient, C<sub>s </sub>is the secondary
consolidation coefficient, σ is the additional stress, and σ<sub>0 </sub>is the initial
stress.

However, the Koppejan model is unable to characterize the lateral
deformation of the soft soil under vertical loads and is only applicable to
one-dimensional consolidation-creep conditions. Given this, the authors
extended the Koppejan model through a series of consolidation-creep
tests and verified its reliability using field test data \[31\]. The deriva­
tion process of the Extended Koppejan model can be found in the liter­
ature \[34\]. The brief process is as follows:

First, the one-dimensional strain increment was obtained according
to Eq. (2):

Δε<sub>ps</sub> = 1

C<sub>p</sub>

(

1 + ε<sup>se</sup>
ε<sub>pr</sub>

)Δσ

σ + ε<sup>pr</sup>Δt
C<sub>p</sub>
C<sub>s</sub> ln 10 exp

(

−ε<sub>se</sub>

ε<sub>pr</sub>

C<sub>s</sub>
C<sub>p</sub>

ln 10

)

(3)

where ε<sub>pr </sub>is the primary consolidation strain; ε<sub>se </sub>is the secondary
consolidation strain; Δσ is the additional stress increment; and Δt is the
time increment.

The one-dimensional strain increment was then converted into a
three-dimensional form of the deviatoric strain increment:

Δe<sup>ps</sup>

ij = 1

C<sub>p</sub>

(

1 + ε<sup>se</sup>
ij
ε<sup>pr</sup>

ij

)

Δσ<sub>ij</sub>

σ<sub>ij</sub>

+ ε<sup>pr</sup>

ij Δt
C<sub>p</sub>
C<sub>s</sub> ln 10 exp

(

−ε<sup>se</sup>

ij
ε<sup>pr</sup>

ij

C<sub>s</sub>
C<sub>p</sub>

ln 10

)

(4)

where i，j=1, 2, 3; Δe<sup>ps</sup>

<sub>ij </sub>is the consolidation-creep deviatoric strain

increment tensor; ε<sup>pr</sup>

<sub>ij </sub>and ε<sup>se</sup>

<sub>ij </sub>represent the primary and secondary
consolidation deviatoric strain tensors, respectively; Δσ<sub>ij </sub>is the

deviatoric stress increment tensor; and σ<sub>ij </sub>is the deviatoric stress tensor.

Finally, the strain increment expression for the Extended Koppejan
model was obtained based on the basic principles of elastoplastic me­
chanics:

Δε<sub>ij</sub> = 1

C<sub>p</sub>

(

1 + ε<sup>se</sup>
ij
ε<sup>pr</sup>

ij

)

Δσ<sub>ij</sub>

σ<sub>ij</sub>

+ ε<sup>pr</sup>

ij Δt
C<sub>p</sub>
C<sub>s</sub> ln 10 exp

(

−ε<sup>se</sup>

ij
ε<sup>pr</sup>

ij

C<sub>s</sub>
C<sub>p</sub>

ln 10

)

+ (1 −2μ)Δσ<sub>A</sub>

E
δ<sub>ij</sub>
(5)

where Δσ<sub>A</sub> = <sup>1</sup>

<sub>3</sub>(Δσ<sub>11</sub> +Δσ<sub>22</sub> +Δσ<sub>33</sub>) represents the average stress, E is

the elastic modulus, μ is Poisson’s ratio, δ<sub>ij</sub> =

{

1 , i = j
0 , i ∕= j .

Based on the derived Extended Koppejan model, the corresponding
UMAT was written based on the ABAQUS platform and embedded into
the above FEM model.

3.3. Calculation process and material parameters

Three analysis steps were performed during the calculation process,
as shown in Fig. 9. In step 1, the initial geo-stress field of the pileless
foundation was calculated using the static analysis step. In this step, the
stress release effect of the pile borehole was modeled; in step 2, the pile
elements were activated and the instantaneous stress field of the pile-soil
system under surcharge loads was calculated using the Soils analysis
step; in step 3, the UMAT was called, and the long-term behavior of the
pile-soil system under surcharge loads was calculated using the Soils
analysis step. Time-dependent deformation was realized by the devel­
oped UMAT, and the consolidation-creep strain was characterized by the
consolidation coefficients C<sub>p </sub>and C<sub>s</sub>.

From the results of field prototype tests (see Fig. 6 and Fig. 7), pile
deflection mainly occurred above the silty clay layer, indicating that the
soil lateral deformation caused by the surcharge loads mainly occurred
in the silt layer and the muddy-silty clay layer. Therefore, to improve the
calculation efficiency, only the constitutive model of the silt and muddy-
silty clay was set as the Extended Koppejan model. According to the
consolidation-creep tests, combined with numerical back-analyses, the
values of C<sub>p </sub>and C<sub>s </sub>were reasonably determined, as shown in Table 3.
The other soil layers were modeled as Mohr-Columb (M-C) materials and
the pile group was modeled as an isotropic elastic material.

3.4. Model validation with field measurements

The numerical results were compared with those from field proto­
type tests for validation. As an example, Fig. 10 shows a comparison
between the numerical results and the field measurements under Cases
S15Q70, S10Q70, and S5Q70. From the comparison of bending mo­
ments (see Fig. 10a), there was a certain difference between the calcu­
lated bending moment and the measured results. The main reasons for
the difference are as follows: (i) as mentioned earlier, some SGs may be
disturbed during the construction process, resulting in inaccurate mea­
surement results; and (ii) the uneven distribution of soil parameters
(such as the elastic modulus, friction angle) along the depth in a soil
layer was not reasonably considered in the numerical model. Never­
theless, the numerical analyses captured the distribution characteristics
of the bending moment along the depth, especially at the depths near the
interface between the backfill layer and the silt layer, and the interface
between the silt layer and the muddy-silty clay layer. Quantitatively,
when the loading durations were 1 day and 3 days, the maximum
bending moment from the calculated results differed from the measured
results by 29.1 % and 20.3 % under Case S15Q70, respectively. The
corresponding values are 17.2 % and 10.7 % under Case S10Q70 and
3.4 % and 6.7 % under Case S5Q70.
In addition, the numerical analyses calculated the shape of the pile
profiles along with the location and magnitude of the maximum

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

457

<!-- Page 8 -->

displacement with good accuracy (see Fig. 10b), and the calculated
changes in pile deflection with time were also in good agreement with
the measured results. Quantitatively, when the loading durations were
1 day and 3 days, the maximum displacements of the calculated results
differed from the measured results by 12.9 % and 13.6 % under Case
S15Q70, respectively. The corresponding values were 6.4 % and 5.5 %
under Case S10Q70 and 13.1 % and 7.4 % under Case S5Q70.

As an example, Fig. 10c shows the variation of soil lateral displace­
ment with time under Case S10Q70. The soil lateral displacement shows
significant time-dependent characteristics. In addition, the soil
displacement calculated by the numerical model was close to the field
measurement, further indicating the high reliability of the proposed

numerical model.

4. Time-dependent interaction between soft soil and passive pile

After validating the model, the mechanism of pile-soil interaction
variation with time and the long-term behaviors of the piles were
analyzed.

4.1. Mechanism of pile deflection variation with time

Fig. 11 shows the variations in the soil and pile responses under
different cases. A smaller surcharge distance or a larger surcharge load

Fig. 9. Calculation process of the numerical model.

Table 3
Material properties of soil layers and pile structure \[35\].

Soil layer and pile
structure

Density
ρ (kg/
m<sup>3</sup>)

Void
ratio
e<sub>0</sub>

Permeability
coefficient
k (cm/s)

Young’s
modulus
E (MPa)

Poisson’s
ratio
μ

Cohesion
c’ (kPa)

Friction
angle
φ’ (<sup>◦</sup>)

Yield
criterion

Koppejan
properties

C<sub>p</sub>
C<sub>s</sub>

Backfill layer
1800
1.2
8.00E−04
3
0.33
5
15
M-C
—
—
Silt layer
1642
1.508
6.004E−06
6.5
0.4
15.6
11.5
D-P
5.2
14.4
Muddy-silty clay layer
1733
1.076
1.431E−06
40
0.35
25.6
11.9
D-P
21.7
188.2
Silty clay layer
1742
1.024
1.309E−06
80
0.32
26.3
12.3
M-C
46.9
582.9
Medium sand layer
1892
0.9
8.00E−03
200
0.28
0.5
24
M-C
—
—
Pile
2450
—
—
33600
0.18
—
—
Elastic
—
—
Cap
2450
—
—
35000
0.17
—
—
Elastic
—
—

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

458

<!-- Page 9 -->

corresponds to more time required for the increased rate of pile re­
sponses to reach a stable phase (see Fig. 11a). When the increase rate of
the pile top displacement was less than 0.05 % in 10 days, the lateral
deformation of the soil was assumed to have reached the stable creep
phase. The load durations required to reach the stable creep phase under
Cases S5Q70, S10Q70, S5Q30, and S10Q30 were 201 days, 183 days,
124 days, and 85 days, respectively. This is consistent with the dissi­
pation pattern of pore water pressure induced by surcharge loads (see
Fig. 11b).

In addition, as the surcharge load increased or the distance
decreased, the time-dependent deformation of soft soil had a greater
influence on the pile responses (see Fig. 11c and Fig. 11d). Quantita­
tively, under Case S10Q70, compared with the maximum displacement
and the maximum bending moment after 3 days, the corresponding
values increased by approximately 8.2 mm and 86.4 kN⋅m after 200
days, while under Case S5Q70, the corresponding values increased by
approximately 13.3 mm and 155.7 kN⋅m after 200 days, respectively.
This can be explained by Eq. (2): larger additional stress leads to a larger
increase in strain, which increases more with time. Furthermore, it
should be noted that the "turning depth" (see the depth T in Fig. 11c and
Fig. 11d) remained unchanged under different surcharge loads and did
not change with time, which was consistent with the measured results
(see Fig. 6).

To reveal the mechanism of pile response variation with time, taking
Case S10Q70 as an example, Fig. 12a and Fig. 12b show the normal
earth pressure (i.e., normal contact pressure at the pile-soil interface,

CPRESS) contours on the front side (facing the surcharge loads) of the
pile (FSP) and backside (away from the surcharge loads) of the pile
(BSP). Since the length of the surcharge was larger than the length of the
cap (approximately 3.4 times), the normal earth pressure on the middle
pile was the same as that on the side pile. More importantly, the normal
earth pressure acting on the pile side increased with time, but the range
along the depth did not change, which was the reason why the depth of
the maximum bending moment and the turning depth of the pile
deflection remained unchanged.

The total contact pressure and additional contact pressure acting on
the pile side nodes were extracted, as shown in Fig. 13a and Fig. 13b. For
the additional pressure acting on the FSP, the positive and negative
values physically mean that the soil moves more than the pile and the
pile moves more than the soil, respectively, while on the BSP, the
opposite is true. On the FSP, the additional pressure at depths of 0–1.8 m
was less than 0, indicating that the FSP tended to lose contact with the
soil, and the pile-soil interaction mode was "active" (that was, the active
pile segment with the meaning of pile squeezing soil). At depths of
1.8–12.0 m, the additional pressure on the FSP increased significantly
due to the lateral movement of silt, and the interaction mode was
“passive” \[12\] (that was, the passive pile segment with the meaning of
soil squeezing pile). After 30 days and 300 days, the maximum addi­
tional pressures were approximately 0.59 times and 0.81 times the
surcharge load (70 kPa), respectively, which were close to the test re­
sults (approximately 0.75 times) obtained by Jeong et al. \[6\] through
centrifuge tests under short-term loads. At depths below the silt layer

Fig. 10. Model validation with field measurements (a. comparison of the bending moment; b. comparison of the pile deflection; c. comparison of soil lateral
displacement in IC3 under Case S10Q70).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

459

<!-- Page 10 -->

(approximately 12.0–16.0 m), the lateral movement of the soil was not
significant. However, affected by the lateral deformation of the upper
pile segment, the pile segment at this depth squeezed the soil, resulting
in a significant increase in the additional pressure on the BSP (see
Fig. 13b), and the interaction mode was "active". Below the depth of
16.0 m, the impact of the additional load under Case S10Q70 on the soil
lateral deformation could be neglected, the pile segment at this depth
was embedded by the surrounding soil, which was referred to as the
"embedded segment". In general, the segmented bearing mode of the
flexible pile was similar to that proposed by Ellis et al. \[21\] and repre­
sented the common bearing mode of the flexible pile foundations under
surcharge loads in soft soils.

4.2. Variation of horizontal soil stress between piles with time

When a piled foundation is subjected to an additional load, part of
the load will be transferred to the pile side due to a small pile spacing.
This phenomenon of load transfer is called the "soil arching effect" \[36\].
Affected by the difference in soil properties along the depth, the soil
arching between passive piles is complicated \[15,36\], especially for soft
soils with significant time-dependent deformation, and the evolution
process of soil arching in soft soils over time is still unclear. In this study,
the time-dependent evolution process of the soil arching between pas­
sive piles can be characterized by changes in soil stress. For the conve­
nience of description, three typical horizontal sections (X-Y plane) with

depths of 1.8 m (A-plane), 10.9 m (B-plane), and 13.8 m (C-plane) were
selected for analysis. According to the above analysis, both A-plane and
C-plane were located in the depth range of the active pile segment, and
B-plane was located in the depth range of the passive pile segment.

Fig. 14 shows the rotation of the principal stress direction and the
development of equivalent plastic strain (PEEQ) in the B-plane under
Case S10Q70. In the early stage after loading (i.e., t=3 days), the prin­
cipal stress of the soil between piles rotated, forming a significant soil
arching. Due to the resistance provided by piles, similarly shaped and
connected plastic zones existed around the three piles, which were
mainly distributed in the area near the FSP and the area between piles.
With increasing load duration, the gradually increasing creep defor­
mation of soft soil aggravated the destruction of the soil arching, and the
arch height h (see Fig. 14a) gradually decreased. At the same time, the
plastic zone around the piles gradually expanded. After a long loading
period (i.e., t=300 days), the deformation of soft soil reached a stable
creep state, and the soil arching and plastic zone also tended to be stable.

For comparison, the calculation results under Case S5Q70 were
extracted, as shown in Fig. 15. When t=3 days, the soil arching still
existed, and there was a large range of plastic zones around the piles.
However, when t=300 days, the soil arching was destroyed (see
Fig. 15a), the plastic zone increased significantly, and the soil around
piles was in a state of plastic flow. It can be concluded that the time-
dependent development of soil arching is closely related to the sur­
charge load conditions. When the surcharge load is small, the range of

(c)
(d)

Fig. 11. Time-dependent behaviors of soil and pile responses (a. changes in pile top displacement with time; b. changes in soil pore water pressure with time; c.
changes in pile deflection with time; d. changes in bending moment with time).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

460

<!-- Page 11 -->

plastic zone and soil arching tend to be stable with the increase of load
duration. When the surcharge load is large, the soil arching gradually
destroys with the increase of load duration, resulting in plastic flow
deformation of soil between piles.

In addition, the horizontal stress S11 of the soil in the A-plane, B-
plane, and C-plane was adopted to quantitatively analyze the time-
dependent changes of the soil stress, as shown in Fig. 16. Both A-plane
and C-plane were located in the depth range of the active pile segment,
and the maximum S11 stress was on the BSP. Different from that in the
A-plane, the soil arching in the C-plane had a larger transmission range
in the Y direction due to the higher strength parameters and initial stress
of the soil in the C-plane (see Fig. 16a and Fig. 16c). For the B-plane
which was located in the depth range of the passive pile segments, the
maximum S11 stress was on the FSP (see Fig. 16b), and the stress

between the piles was smaller than the stress on the FSP, indicating that
the piles bear most of the horizontal additional load.

Furthermore, a significant increase in S11 stress with time could be
observed. Quantitatively, from a load duration of 3 days to 300 days, the
maximum S11 stress in the A-plane, B-plane, and C-plane increased by
16.7 %, 9.9 %, and 15.9 %, respectively, indicating that the increase
rate of the maximum S11 stress of the passive pile segment with time
was less than that of the active pile segment with time. This can be
explained by the fact that, as mentioned above, the soil arching of the
passive pile segment in the silt layer is prone to failure and promotes the
silt to flow around the piles due to the lower strength, which further
reduces the maximum S11 stress acting on the FSP.

Fig. 12. Earth pressure contours acting on the pile side under Case S10Q70 (a. earth pressure contours on the FSP, unit: Pa; b. earth pressure contours on the BSP,
unit: Pa).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

461

<!-- Page 12 -->

4.3. Numerical parametric study

Subsequently, a series of numerical parametric studies were carried
out. From the above field tests and numerical results, the lateral time-
dependent behavior of piles under surcharge loads was closely related
to the soil properties, including the thickness and depth of the soft soil

layer, the soil stiffness, and the soil consolidation properties. Therefore,
the three parameters of silt thicknesses, pile-soil stiffness ratio, and
consolidation coefficients of the soft soil were selected for analysis.

4.3.1. Influence of silt thicknesses
Considering the thickness and depth of the soft soil, two cases with

Fig. 13. Distribution of the load acting on the pile side under Case S10Q70 (a. front side of the middle pile; b. back side of the middle pile).

Fig. 14. The evolution process of soil arching under Case S10Q70 (a. rotation of principal stress directions; b. PEEQ distribution on the B-plane).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

462

<!-- Page 13 -->

different silt thicknesses were defined to investigate the influence of
soft-weak layer thickness on the pile response. (see Fig. 17). Case T1
with a thickness of 9.2 m of silt was the field test condition, which had
been discussed in the previous sections. For Case T2, the muddy-silty
clay was replaced with silt (the total thickness of the silt was 21.4 m),
and all the other material parameters and geometric dimensions were
unchanged.

Fig. 17 shows a comparison of pile response under two cases. Under
Case T1, as discussed in the previous sections, the distribution shapes of
pile deflection and bending moment along the depth did not change with
the surcharge distance, surcharge load, and load duration. Different
from that under Case T1, the location of the maximum displacement was
located at the middle depth of the silt layer under Case T2 and moved
downward as the surcharge distance increased (see Fig. 17a). As load
duration increased, the depth of the maximum displacement gradually
moved upwards and was related to the surcharge distance (see Fig. 17b).

For the bending moment, compared with that under Case T1, the
distribution along the depth under Case T2 was significantly different.
The magnitude of the maximum positive bending moment was close to
that of the maximum negative bending moment. The depth of the
maximum positive bending moment moved downward as the surcharge
distance increased (see Fig. 17c), while the depth of the maximum
negative bending moment remained unchanged. In addition, the in­
crease rate of the maximum bending moment with time was lower,
resulting in a smaller maximum bending moment under the same load
duration (see Fig. 17d).

It can be concluded that the influences of surcharge conditions and
load duration on pile behavior are closely related to the thickness of the
soft-weak soil layer. When the soft-weak soil layer is thinner, the range

of the passive load acting on the pile side is more concentrated, and the
underlying soil layer has an obvious embedding effect on the pile,
resulting in a limited influence of the surcharge conditions and load
duration on the pile behavior. When the soft-weak soil layer is thicker,
the range of the passive load acting on the pile side is larger, resulting in
a longer pile section affected by the surcharge load. As a result, the
changes in surcharge conditions and load duration lead to more signif­
icant influences on pile behavior.

4.3.2. Influence of the pile-soil stiffness ratio
The pile-soil stiffness ratio determines the compatible deformation
behavior in the pile-soil interaction. To investigate the effect of pile-soil
stiffness ratio Kr (see Eq. (1)) on the lateral pile responses, three addi­
tional cases were conducted with different Kr values. Based on the
analysis in the previous sections, soil movement was mainly generated
in the silt layer. Therefore, only the elastic modulus of the silt layer was
changed for analysis. Accordingly, both the influence of the silt layer
with different stiffnesses and the influence of the silt layer with different
depths on the pile responses can be investigated (that is, when the
stiffness of the silt layer is greater than those of other layers, the other
layers can be considered the soft-weak layers).

Fig. 18 shows the pile responses with different Kr values under Case
S5Q70. The case with Kr=1.2E-5 was the benchmark case (field proto­
type tests) discussed in the previous sections. As Kr decreased, the
maximum pile displacement and bending moment values decreased, and
the distribution shape gradually changed. However, the distribution
shape did not change as the load duration increased. In this analysis,
reducing Kr caused the piles to tend to be "flexible", and the pile
displacement showed a fluctuating distribution along the depth (i.e.,

Fig. 15. The evolution process of soil arching under Case S5Q70 (a. rotation of principal stress directions; b. PEEQ distribution on the B-plane).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

463

<!-- Page 14 -->

Kr=3.8E-6).

For the bending moment, the distribution shape changed as the Kr
decreased. When the Kr was in the range of 1.3E-5–1.0E-5, the location
of the maximum bending moment was near the interface between the
silt layer and the underlying layer, and when Kr was equal to 3.8E-6, the
location was near the interface between the upper layer and the silt layer
because the upper layer became the soft-weak soil layer compared with
the silt layer, and the surcharge load triggered greater soil movement in
the upper layer. Combined with the analysis in the previous section, the
thickness and depth of the soft-weak soil layer could be concluded to be
more sensitive to the influence of the pile response distribution than the
surcharge loads with different distances and magnitudes.

4.3.3. Influences of consolidation coefficients
The TDC of soft soil deformation was characterized by the consoli­
dation coefficients C<sub>p </sub>and C<sub>s </sub>in the FEM model, which play important
roles in the pile-soil interaction. The C<sub>p </sub>and C<sub>s </sub>of the silt layer with
different values were set to investigate their influence on the pile re­
sponses. Taking C<sub>p</sub>=5.2 and C<sub>s</sub>=14.4 as the benchmark case, the varia­
tion in pile top displacement is shown in Fig. 19.

When C<sub>s </sub>remained unchanged, the pile top displacement decreased
inversely with increasing C<sub>p</sub>, and after the same load duration, the
increment with time was the same. When C<sub>p </sub>remained unchanged, the
pile top displacement also decreased inversely with increasing C<sub>s</sub>.
However, after the same load duration, the increment gradually
decreased with increasing C<sub>s </sub>until the increment no longer changed.
This can be well explained by Eq. (2): C<sub>s </sub>dominates the increase in soft

Fig. 16. Soil-arching stress at different depths under Case S10Q70 (unit: Pa) (a. A-plane with a depth of 1.8 m; b. B-plane with a depth of 10.9 m; c. C-plane with a
depth of 13.8 m).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

464

<!-- Page 15 -->

soil lateral deformation with time. When C<sub>s </sub>is a constant, after the same
load duration, the soft soil lateral strain increments with time are the
same under different C<sub>p </sub>values (considering that the plastic zone around
the pile may change with time, the lateral strain increment of soft soil
may be different); when C<sub>s </sub>gradually increases (C<sub>p </sub>is a constant), the soft
soil lateral strain increment gradually decreases, resulting in a decrease
in the increment of pile top displacement. Notably, with increasing C<sub>s</sub>,
the pile top displacement will tend to be constant due to the presence of
the primary consolidation strain increment.

5. Summary and conclusions

Based on field prototype tests and a FEM model embedded with a
UMAT of the Extended Koppejan model, the time-dependent lateral
behavior of bridge piles and the mechanism of pile-soil interaction in
soft soils were revealed. The results obtained and the mechanical anal­
ysis correspond to the following conclusions:

(1) The time-dependent behavior of the pile response is closely

related to surcharge conditions. A smaller surcharge distance or a

larger surcharge load corresponds to a more significant effect of
time-dependent deformation of soft soil on the pile response and
more time required for the pile response to reach a stable phase.
(2) With increasing load duration, the horizontal soil-arching be­

tween piles undergoes the stages of stabilization, local damage,
and plastic flow, in which the passive load acting on the pile side
continues to increase until it stabilizes, resulting in time-
dependent lateral deflection of the pile.
(3) Soft soil thickness, consolidation parameters, and pile-soil stiff­

ness ratios have a significant effect on the time-dependent
behavior of pile responses in terms of changing the magnitude
and distribution of the pile response along the depth.
(4) For the design of the lateral bearing capacity of bridge piles in soft

soils, it is recommended that the time-dependent behavior of pile-
soil interaction under additional loads should be fully considered.

It is worth noting that although a user material subroutine was
adopted in the FEM model to characterize the time-dependent behavior
of lateral deformation of soft soil, the time-dependent behavior of the
pile-soil interaction interface is not considered. Consideration of the

Fig. 17. Pile responses under different thicknesses of the silt layer (a. pile deflection after 3 days; b. pile deflection after 200 days; c. bending moment after 3 days; d.
bending moment after 200 days).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

465

<!-- Page 16 -->

Fig. 18. Pile responses under Case S5Q70 with different pile-soil stiffness ratios (a. pile deflection after 3 days; b. pile deflection after 200 days; c. bending moment
after 3 days; d. bending moment after 200 days).

Fig. 19. Influences of consolidation coefficients under Case S10Q70 (a. Influence of C<sub>p</sub>, C<sub>s</sub>=14.4; b. Influence of C<sub>s</sub>, C<sub>p</sub>=5.2).

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

466

<!-- Page 17 -->

pile-soil interface viscous behavior will help to refine this study.

CRediT authorship contribution statement

Feifei He: Writing – review &amp; editing, Investigation. Zhiping Deng:
Supervision, Funding acquisition. Shuanglong Li: Writing – original
draft, Software, Methodology, Formal analysis. Qiaoxiong Chen:
Writing – review &amp; editing, Visualization, Data curation. Limin Wei:
Supervision, Funding acquisition, Conceptualization. Yang Zhang:
Visualization, Investigation.

Declaration of Competing Interest

The authors declare that they have no known competing financial
interests or personal relationships that could have appeared to influence
the work reported in this paper.

Acknowledgments

This work was supported by the Natural Science Foundation of
Jiangxi Province (Grant Nos. 20242BAB20230, 20242BAB23045,
20224BAB204076), the Science and Technology Research Project of
Jiangxi Education Department (Grant No. GJJ2201509), the National
Natural Science Foundation of China (Grant Nos. 51878671,
52378344), and the Young Scientific and Technological Talents Spon­
sorship Project in Ganpo Juncai Support Program (2023QT08).

Data Availability

The data used to support the findings of this study are available from
the corresponding author upon request.

References

\[1\] F. Tavenas, C. Mieussens, F. Bourges, Lateral displacements in clay foundations

under embankments, Can. Geotech. J. 16 (1979) 532–550.
\[2\] S.R. Lo, J. Mak, C.T. Gnanendran, R. Zhang, G. Manivannan, Long-term

performance of a wide embankment on soft clay improved with prefabricated
vertical drains, Can. Geotech. J. 45 (2008) 1073–1091.
\[3\] M.K. Kelesoglu, S.F. Cinicioglu, Free-field measurements to disclose lateral reaction

mechanism of piles subjected to soil movements, J. Geotech. Geoenviron. Eng. 136
(2010) 331–343.
\[4\] M.R. Karim, Behaviour of piles subjected to passive subsoil movement due to

embankment construction - a simplified 3D analysis, Comput. Geotech. 53 (2013)
1–8.
\[5\] A.W. Koppejan, A formula combining the Terzaghi load compression relationship

and the Buisman secular time effect, in: Proc. 2nd, 272, ICSMFE, Rotterdam, the
Netherlands, 1948, pp. 32–37.
\[6\] S. Jeong, D. Seo, J. Lee, J. Park, Time-dependent behavior of pile groups by staged

construction of an adjacent embankment on soft clay, Can. Geotech. J. 41 (2004)
644–656.
\[7\] T. Le, D. Airey, J. Surjadinata, Modelling the behaviour of the Ballina test

embankment, Comput. Geotech. 93 (2018) 115–122.
\[8\] V. Sivakumar, M.C. Moorhead, S. Donohue, C.J. Serridge, S. Tripathy, The initial,

primary and secondary consolidation response of soft clay reinforced with a
granular column under isolated loading, G´eotechnique 71 (2021) 467–479.

\[9\] L.Z. Wang, K.X. Chen, Y. Hong, C.W.W. Ng, Effect of consolidation on responses of

a single pile subjected to lateral soil movement, Can. Geotech. J. 52 (2015)
769–782.
\[10\] M. Yang, S. Shangguan, W. Li, B. Zhu, Numerical study of consolidation effect on

the response of passive piles adjacent to surcharge load, Int. J. Geomech. 17 (2017)
04017093.
\[11\] S. Lo, M.R. Karim, Consolidation and creep settlement of embankment on soft clay.

prediction vs. observation, Springer, Netherlands, 2013.
\[12\] E.E. De Beer, The effects of horizontal loads on piles due to surcharge or seismic

effects, Proceeding of 9th International Conference on Soil Mechanics and
Foundation Engineering, Tokyo, 3 (1977) 547–558.
\[13\] H.G. Poulos, Design of reinforcing piles to increase slope stability, Can. Geotech. J.

32 (1995) 808–818.
\[14\] H.G. Poulos, L.T. Chen, Pile response due to excavation-induced lateral soil

movement, in: Journal of Geotechnical and Geoenvironmental Engineering, 123,
ASCE, 1997, pp. 94–99.
\[15\] T. Ito, T. Matsui, Methods to estimate lateral force acting on stabilizing piles, Soils

Found. 15 (1975) 43–59.
\[16\] M. Ashour, H. Ardalan, Analysis of pile stabilized slopes based on soil–pile

interaction, Comput. Geotech. 39 (2012) 85–97.
\[17\] W.D. Guo, H.Y. Qin, Thrust and bending moment of rigid piles subjected to moving

soil, Can. Geotech. J. 47 (2010) 180–196.
\[18\] M.T. Suleiman, L. Ni, J.D. Helm, A. Raich, Soil-pile interaction for a small diameter

pile embedded in granular soil subjected to passive loading, J. Geotech.
Geoenviron. Eng. 140 (2014) 04014002.
\[19\] I. Al-Abboodi, T.T. Sabbagh, Model tests on piled raft subjected to lateral soil

movement, Int. J. Geotech. Eng. 12 (2018) 357–367.
\[20\] J.L. Pan, A.T.C. Goh, K.S. Wong, C.I. Teh, Model tests on single piles in soft clay,

Can. Geotech. J. 37 (2000) 890–897.
\[21\] E.A. Ellis, S.M. Springman, Full-height piled bridge abutments constructed on soft

clay, G´eotechnique 51 (2001) 3–14.
\[22\] X. Bian, Y. Liang, C. Zhao, L. Dong, D. Cai, Centrifuge testing and numerical

modeling of single pile and long-pile groups adjacent to surcharge loads in silt soil,
Transp. Geotech. 25 (2020) 100399.
\[23\] J.L. Pan, A.T.C. Goh, K.S. Wong, C.I. Teh, Ultimate soil pressures for piles subjected

to lateral soil movements, J. Geotech. Geoenviron. Eng. 128 (2002) 530–535.
\[24\] M.R. Karim, C.T. Gnanendran, S.C.R. Lo, J. Mak, Predicting the long-term

performance of a wide embankment on soft soil using an elastic–viscoplastic
model, Can. Geotech. J. 47 (2010) 244–257.
\[25\] M.R. Karim, S.C.R. Lo, C.T. Gnanendran, Behaviour of piles subjected to passive

loading due to embankment construction, Can. Geotech. J. 51 (2014) 303–310.
\[26\] Ministry of Housing and Urban-Rural Development, Code for design of concrete

structures (GB 50010-2010), Architecture &amp; Building Press, Beijing: China, 2010.
\[27\] G.G. Meyerhoff, Soil-structure interaction and foundations, In: 6th Pan-American

conference on soil mechanics, Lima, (1979) 109–140.
\[28\] M.D. Bolton, Foundation displacement mechanisms, Ground Eng. 4 (1991) 26–29.
\[29\] X. Chen, Z. Xu, Deflection measurement of bored pile body with steel bar meters in

the lateral load test, Geotech. Test. J. 39 (2016) 315–323.
\[30\] S. Li, L. Wei, J. Niu, Z. Deng, B. Wu, W. Qian, F. He, Performance evaluation of a

short-distance transition subgrade with pile-plank structures in high-speed railway,
Int. J. Rail Transp. (2023), https://doi.org/10.1080/23248378.2023.2199004.
\[31\] S. Li, L. Wei, J. Niu, Z. Deng, Y. Zhang, F. He, Time-dependent deviation of high-

speed railway bridge pier-cap-pile foundations in deep soft soils under surcharge
loads: a case study, Struct. Infrastruct. Eng. (2023), https://doi.org/10.1080/
15732479.2023.2248105.
\[32\] Dassault Systemes Simulia Corp, Abaqus Analysis User’s Manual, Version 6.16,

Dassault Systemes, Providence, 2016.
\[33\] Y. Hong, C.W.W. Ng, L.Z. Wang, Initiation and failure mechanism of base

instability of excavations in clay triggered by hydraulic uplift, Can. Geotech. J. 52
(2015) 599–608.
\[34\] L.M. Wei, S.Y. Feng, Q. He, Q. Yang, Improved Koppejan creep model and its

application, Rock. Soil Mech. 35 (2014) 1762–1767.
\[35\] C. Jiang, Time-dependency analysis of effection on internal force and displacement

of pile foundation adjacent to excavation, Master thesis, Central South University,
China, 2016.
\[36\] C.Y. Chen, G.R. Martin, Soil-structure interaction for landslide stabilizing piles,

Comput. Geotech. 29 (2002) 363–386.

S. Li et al.
Alexandria Engineering Journal 110 (2025) 451–467

467
