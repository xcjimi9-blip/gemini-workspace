<!-- Page 1 -->

Citation: Li, T.; Yang, M.; Chen, X.

Lateral Deformation Response of an

Adjacent Passive Pile under the

Combined Action of Surcharge

Loading and Foundation Excavation.

Sustainability 2023, 15, 13619.

https://doi.org/10.3390/

su151813619

Academic Editor: Stefano Galassi

Received: 27 June 2023

Revised: 15 August 2023

Accepted: 11 September 2023

Published: 12 September 2023

Copyright:
© 2023 by the authors.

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

sustainability

Article
Lateral Deformation Response of an Adjacent Passive Pile
under the Combined Action of Surcharge Loading and
Foundation Excavation

Tingting Li <sup>1,</sup>\*, Min Yang <sup>1</sup> and Xiaocen Chen <sup>2</sup>

1
College of Civil Engineering, Tongji University, Shanghai 200092, China
2
Shanghai Urban Construction Municipal Engineering (Group) Co., Ltd., Shanghai 200065, China
\*
Correspondence: litingting@tongji.edu.cn

Abstract: With the increasing development of civil engineering in large cities, more and more
excavations and surcharge loadings are being constructed or planned adjacent to existing building
piles in crowded urban areas. Previous study on pile deformation has primarily focused on surcharge
loading or foundation excavation and given little concern to the combined action of surcharge loading
and foundation excavation. The article develops a two-stage process to assess the lateral displacement
of nearby pile foundations induced by the combined action of surcharge loading and excavation.
Firstly, the local plastic deformation theory and Boussinesq solution are used to accurately predict
the passive loading of adjacent pile foundations caused by surcharge loading; Mindlin formulas
are adopted to predict the passive pile’s additional lateral stress applied by excavation. Secondly,
Pasternak models are adopted and the finite difference method is used to establish the deflection
differential formula of the single passive pile. Last but not least, a parametric study is conducted
to investigate the influence of the loading dimensions, loading magnitudes, and three-dimensional
excavation dimensions. The findings of the calculations reveal that the loading magnitudes have a
more significant impact on the lateral displacement of the pile compared to the loading dimensions.
Therefore, a concentrated surcharge loading should be avoided. Additionally, the excavation depth
has a greater influence on the lateral displacement of the pile compared to the excavation area. In
order to mitigate this situation, a step excavation should be implemented for each layer of soil, with
the soil excavated away from the pile foundation first.

Keywords: passive loading; additional lateral stress; combined action of surcharge loading and
excavation; Pasternak model; finite difference method

1. Introduction

The rise of city transport hubs has led to an increase in engineering constructions
built on soft soil, including pile foundations, tunnels, and pipelines, which are increasingly
affecting each other. As the density of excavation engineering increases, the overlapping
factors affecting existing underground buildings gradually increase as a result. The lateral
movement of the surrounding soil caused by excavation exerts a lateral thrust on the pile
foundations of adjacent buildings, thereby affecting the pile foundations within the scope of
influence. The loading on the surrounding pile foundations results in lateral pressure on the
pile foundations and leads to pile deformation. Previous research on the analysis approach
for the response of passive piles has primarily focused on single factors such as surcharge
loading or excavation \[1–8\]. However, insufficient attention has been given to the combined
effects of surcharge loading and foundation pit excavation, which may prove harmful for
the adjacent buildings. For example, in the case of the collapse of the Lotus Riverside
Residential Building in Shanghai \[9–13\], the second rapid surcharge loading caused the
foundation soil to reach its limit state, resulting in significant lateral deformation of the
soil and excessive lateral displacement of the pile, leading to pile eccentric compression

Sustainability 2023, 15, 13619. https://doi.org/10.3390/su151813619
https://www.mdpi.com/journal/sustainability

<!-- Page 2 -->

Sustainability 2023, 15, 13619
2 of 13

failure. Meanwhile, the unfavorable combination of heavy rainfall and over-excavation of
the foundation pit on the west end of the south side of Building 7 resulted in soil sliding,
leading to the destruction of the southwest pile foundation of Building 7 and then causing
a chain reaction to the south pile foundation. As a result, Building 7 eventually tilted to
the south under the combined action of surcharge loading and foundation excavation.
Consequently, research on the deformation of nearby pile foundations under the combined
action of surcharge loading and foundation excavation has become significant and crucial
in geotechnical engineering \[14\].

Numerous experts and scholars in geotechnical engineering have conducted extensive
research on the impact of surcharge loading or foundation pit excavation on adjacent pile
foundations \[15–22\]. Li et al. (2007) \[15\] and Zhu et al. (2016) \[16\] derived the flexural
differential equation of a passive pile by changing the initial conditions of the local plastic
deformation theory under the surcharge loading. Deng et al. (2021) \[17\] proposed a method
of analyzing the effects of surcharge loading on passive pile loading by taking into account
the time factor, based on the Boussinesq plastic deformation theory combined with the
elastic foundation beam model. Poulos et al. (1997) \[18\] attempted to understand the
factors that influence the force deformation of adjacent pile foundations during foundation
pit excavation and produced diagrams to estimate the lateral deformation and bending
moment of pile foundations, using a combination of two-dimensional finite element and
boundary element methods. Taking into account the Winkler elastic foundation model and
coordinated deformation conditions of pile–soil interaction, Liang et al. (2010, 2013) \[19,20\]
derived a simple formula of single pile and pile group due to excavation using a process
in two stages. Using a process in two stages, Zhang et al. (2013) \[21\] deduced an analyt-
ical solution for the pile response based on the image source method due to excavation.
Qiu et al. (2020) \[22\] solved the lateral displacement of the pile using the stress release
method and the Pasternak elastic foundation model.

The present study utilizes the two-stage passive pile analysis approach to investigate
the deformation behavior of adjacent piles subjected to a combination of surcharge loading
and excavation. First of all, a method to identify the time-dependent passive pile loading is
proposed based on the balance point position of the thrust generated by the local plastic
deformation theory and the Boussinesq additional stress plastic deformation theory in
the plastic zone of the soil arching. Moreover, Mindlin formulas are adopted to predict
the passive pile’s additional lateral stress applied by excavation. Furthermore, Pasternak
foundation models are adopted to establish the deflection differential formula of the
single pile. Finally, the method in this paper is validated by analyzing two published
measurements and a 3D numerical simulation. Furthermore, a sensitivity analysis of the
loading dimensions, loading magnitudes, and excavation three-dimensional dimensions is
carried out.

2. Analysis Method

In this analysis, a two-step analysis approach is selected and applied to the excavation–
pile–loading interaction, commonly adopted for structure–ground interaction issues. The
analysis method is divided into two stages but interconnected. In the first stage, the sur-
charge loading triggers lateral passive loading acting on the pile, which is calculated using
the local plastic deformation theory and Boussinesq solution. The excavation resulting
from the additional total lateral stress applied to the single pile is analyzed using the
double Gauss–Legendre formula, based on the Mindlin solution. In the second stage, the
Pasternak model and finite difference method are adopted to solve the pile response to the
corresponding lateral passive loading and additional lateral stress.

<!-- Page 3 -->

Sustainability 2023, 15, 13619
3 of 13

2.1. The Lateral Passive Loading Cause by the Adjacent Surcharge Loading

Soft soil creep can be characterized by exponential variation in the critical earth
pressure with time. It is expressed as:

σh,t = σh0 + e<sup>−at</sup>(σha −σh0)
(1)

where t denotes the start loading time; σ<sub>h,t</sub> represents the critical earth pressure at any time;

σha and σh0 denote the active and static earth pressure, respectively; a represents the time
factor, which can be determined by back-analysis based on the maximum pile displacement
or earth pressure test results.

Based on the local plastic deformation theory (Figure 1) \[23\], the formula of lateral
stress on the AA<sup>′</sup> plane per unit area is provided below:

σ<sub>hAA</sub>′ = σ<sub>x,z=0</sub> =








σha = γzKa −2c√Ka
Active earth pressure state

σh,t = σh0 + e<sup>−at</sup>(σha −σh0)
Critical earth pressure at any moment

σh0 = γzK0
Static earth pressure state

(2)

where γ denotes soil weight; K<sub>a</sub> represents the active earth pressure coefficient,
K<sub>a</sub> = tan2(π/4 −ϕ/2); K<sub>0</sub> represents the static earth pressure coefficient.

Figure 1. Local plastic deformation theory diagram.

Similarly, according to the Boussinesq formulas, the formula of lateral stress on the
BEE<sup>′</sup>B<sup>′</sup> plane per unit area is expressed as follows:

σ<sub>x,BEE</sub>‘<sub>B</sub>‘ =
1

N<sub>ϕ</sub>+N<sup>1/2</sup>

ϕ
tan ϕ−1








( <sup>D</sup>

<sup>D</sup>1 )

Nϕ+N1/2
ϕ
tan ϕ−1h

p<sub>sd</sub>

N<sub>ϕ</sub>+N<sup>1/2</sup>

ϕ
<sub>tan ϕ−1</sub>

+ c

2 tan ϕ + 2N<sup>1/2</sup>
ϕ
+ N<sup>−1/2</sup>

ϕ

i

−c

2 tan ϕ + 2N<sup>1/2</sup>
ϕ
+ N<sup>−1/2</sup>

ϕ








(3)

where p<sub>sd</sub> denotes the formula of lateral stress on the BB<sup>′</sup> plane per unit area,
p<sub>sd</sub> = p<sub>s</sub> + σ<sub>hAA</sub>′, p<sub>s</sub> represents the additional lateral stress caused by surcharge loading,
calculated by using a modified solution of the Boussinesq theory of elasticity;
N<sub>ϕ</sub> = tan<sup>2</sup>(π/4 + ϕ/2).

The formula of lateral stress on the AEE<sup>′</sup>A<sup>′</sup> plane per unit area is provided below:

σ<sub>x,AEE</sub>‘<sub>A</sub>‘ = {
N<sub>ϕ</sub> tan ϕ
(Nϕ+N<sup>1/2</sup>

ϕ
tan ϕ−1) exp

N<sub>ϕ</sub> tan ϕ <sup>D1−D2</sup>

D2
tan( <sup>π</sup>

8 +<sup> ϕ</sup>
4 )
















D
D<sub>1</sub>

<sup>Nϕ+N1/2</sup>
ϕ
tan ϕ−1





p<sub>sd</sub>

Nϕ + N<sup>1/2</sup>

ϕ
tan ϕ −1

+c

2 tan ϕ + 2

N<sup>1/2</sup>

ϕ
+ N<sup>−1/2</sup>

ϕ



−

c

2 tan ϕ + 2N<sup>1/2</sup>
ϕ
+ N<sup>−1/2</sup>

ϕ
















+

c(1+2N<sup>1/2</sup>

ϕ
tan ϕ)

exp

N<sub>ϕ</sub> tan ϕ <sup>D1−D2</sup>

D2
tan( <sup>π</sup>

8 +<sup> ϕ</sup>
4 )
<sup></sup>}

exp

2<sub>Nϕ tan ϕ</sub>

D2
x

N<sub>ϕ</sub> tan ϕ
−

c(1+2N<sup>1/2</sup>

ϕ
tan ϕ)
N<sub>ϕ</sub> tan ϕ

(4)

where c and ϕ are taking into account the degree of consolidation at any given time.

<!-- Page 4 -->

Sustainability 2023, 15, 13619
4 of 13

To obtain the passive loading of pile foundations, it is crucial to establish the division
of the critical earth pressure state. Assuming that the AA<sup>′</sup> side is the starting point of the
x-axis, denoted as x<sub>0</sub>; the BB<sup>′</sup> side is the end point of the x-axis, denoted as x<sub>2</sub>; and the EE<sup>′</sup>

side is x<sub>1</sub>, which can be expressed as follows:










x0 = 0

x1 =<sup> D1−D2</sup>

2
tan

π

8 +<sup> ϕ</sup>
4

x2 =<sup> D1−D2</sup>

2

tan

π

8 +<sup> ϕ</sup>
4
+ tan

π

4 −<sup>ϕ</sup>
2

(5)

The vertical length D(x) of the BEE<sup>′</sup>B<sup>′</sup> area at x∈\[x1, x2\],

D(x) = D<sub>2</sub> + 2(x −x<sub>1</sub>) tan

π

4 + ϕ
2

(x ∈\[x<sub>1</sub>, x<sub>2</sub>\])
(6)

To determine the passive loading on the pile, the following steps need to be taken:

(1)
Utilize Equation (4) to calculate the lateral stress σ<sub>1x</sub> and the corresponding lateral
pushing force p<sub>1x</sub> = σ<sub>1x</sub>D<sub>2</sub> in the area AEE<sup>′</sup>A<sup>′</sup>;
(2)
Employ Equation (2) to determine the lateral stress σ<sub>10</sub> = σ<sub>hAA</sub>′ and the corresponding
lateral pushing force p<sub>10</sub> = σ<sub>10</sub>D<sub>2</sub> = σ<sub>AA</sub>′D<sub>2</sub> at any given time during the critical earth
pressure state in the area AEE<sup>′</sup>A<sup>′</sup>;
(3)
Utilize Equation (3) to calculate the lateral stress σ<sub>2x</sub> and the corresponding lateral
pushing force p<sub>2x</sub> = σ<sub>2x</sub>D(x) in the area BEE<sup>′</sup>B<sup>′</sup>;
(4)
Employ Equation (2) to determine the lateral stress σ<sub>20</sub> = σ<sub>hAA</sub>′ and the corresponding
lateral pushing force q<sub>20</sub> = σ<sub>20</sub>D(x) = σ<sub>hAA</sub>′D(x) at any given time during the critical
earth pressure state in the area BEE‘B<sup>′</sup>;
(5)
Assuming that the depth at the calculation point is z<sub>0</sub>, the lateral force acting on the
BB<sup>′</sup> plane is p<sub>BB</sub>′ = p<sub>sd</sub>D<sub>1</sub>;
(6)
First, the initial step in this analysis entails verifying the transfer of the lateral pushing
force p<sub>BB</sub>′ from the surcharge loading on the BB<sup>′</sup> side to the area AEE<sup>′</sup>A<sup>′</sup>. To do
this, one should equate p<sub>1x</sub> to p<sub>10</sub> and solve for the corresponding x<sub>s1</sub>. The next step
involves determining whether x<sub>s1</sub> lies within the range \[x<sub>0</sub>, x<sub>1</sub>\]. If it does, x<sub>s1</sub> should
be substituted into Equation (4) to obtain the passive loading at the corresponding
depth, which is calculated as q<sub>real</sub> = p<sub>BB</sub>′ −p<sub>1x</sub>(x<sub>s1</sub>);
(7)
If it does not, x<sub>s2</sub> should be solved for the area BEE<sup>′</sup>B<sup>′</sup> by equating p<sub>2x</sub> to q<sub>20</sub>. Once
x<sub>s2</sub> is determined, one should verify whether x<sub>s2</sub> falls within the range \[x<sub>1</sub>, x<sub>2</sub>\]. If it
does, x<sub>s2</sub> should be substituted into Equation (3) to obtain the passive loading at the
corresponding depth, which is calculated as q<sub>real</sub> = p<sub>BB</sub>′ −p<sub>1x</sub>(x<sub>s2</sub>);
(8)
If neither x<sub>s1</sub> nor x<sub>s2</sub> fall within \[x<sub>0</sub>, x<sub>2</sub>\], then the p<sub>AA</sub>′ derived from the Boussinesq
solution will exceed the p<sub>AA</sub>′ derived from the local plastic deformation theory.

From the above steps, the lateral passive loading cause by the adjacent surcharge
loading was calculated using the local plastic deformation theory and Boussinesq solution.

2.2. The Additional Lateral Stress Cause by the Adjacent Excavation

A number of researchers have studied the pile response caused by single excavation,
as shown in Figure 2. The computational model of the pile–soil induced by excavation is
easily established within the co-ordinate system. The basic assumptions of the modeling
are as follows: (a) a semi-space, homogeneous, and isotropic soil; (b) ignore the sequence
and rainfall of the foundation excavation; (c) the lateral soil unloading at the sidewalls
due to excavation is up to applying a triangular load distribution; (d) the perpendicular
unloading at the bottom of the foundation excavation is equal to applying a rectangular
load distribution; (e) ignore the lateral soil unloading at the
2⃝sidewall; (f) ignore the
influence of the presence of the pile.

<!-- Page 5 -->

Sustainability 2023, 15, 13619
5 of 13

(a)
(b)

Figure 2. Model for analyzing the interaction between the pile and excavation: (a) Vertical view;
(b) Plain view. Data from Li et al. (2023) \[24\].

According to Mindlin stress solutions \[25\], the vertical unloading stress σ<sub>x</sub><sup>d</sup> and the
horizontal unloading stress σ<sub>x</sub><sup>1</sup>, σ<sub>x</sub><sup>3</sup>, and σ<sub>x</sub><sup>4</sup> of the sidewalls along the pile centerline
are obtained:

σ<sup>d</sup>

x = −
σ
8π(1 −µ)

Z <sub>B/2</sub>

−B/2

Z <sub>L/2</sub>

L/2












−<sup>(1−2µ)(z−H)</sup>

T<sup>3</sup>

1
−<sup>(1−2µ)\[3(z−H)−4µ(z+H)\]</sup>

T<sup>3</sup>

2
+ <sup>3(x−ξ)2(z−H)</sup>

T<sup>5</sup>

1

+

(

3(3 −4µ)(x −ξ)<sup>2</sup>(z −H)−

6H(z + H)\[(1 −2µ)z −2µH\]

)

/T<sup>5</sup>

2 +<sup> 4(1−µ)(1−2µ)</sup>
T<sub>2</sub>(T<sub>2</sub>+z+H)

1 −
(x−ξ)<sup>2</sup>

T<sub>2</sub>(T<sub>2</sub>+z+H) −<sup>(x−ξ)2</sup>

T<sub>2</sub><sup>2</sup>

+ <sup>30(x−ξ)2zH(z+H)</sup>

T<sub>2</sub><sup>7</sup>












dξdη
(7)

where T<sub>1</sub><sup>2</sup> = (x −ξ)<sup>2</sup> + (y −η)<sup>2</sup> + (z −H)<sup>2</sup>; T<sub>2</sub><sup>2</sup> = (x −ξ)<sup>2</sup> + (y −η)<sup>2</sup> + (z + H)<sup>2</sup>.

σ<sub>x</sub>1 = −βK<sup>0</sup>γ(x −B/2)

8π(1 −µ)

Z <sub>L/2</sub>

−L/2

Z <sub>d</sub>

0





(1−2µ)

R<sup>3</sup>

1
−<sup>(1−2µ)(5−4µ)</sup>

R<sup>3</sup>

2
+ <sup>3(x−B/2)2</sup>

R<sup>5</sup>

1
+ <sup>3(x−B/2)2(3−4µ)</sup>

R<sup>5</sup>

2

+ <sup>4(1−µ)(1−2µ)</sup>

R<sub>2</sub>(R<sub>2</sub>+z+τ)<sup>2</sup>

3 −<sup>(x−B/2)2(3R2+z+τ)</sup>
R<sub>2</sub><sup>2</sup>(R<sub>2</sub>+z+τ)

−<sup>6τ</sup>

R<sub>2</sub><sup>5</sup>

3τ −(3 −2µ)(z + τ) + <sup>5(x−B/2)2z</sup>
R<sub>2</sub><sup>2</sup>





τdηdτ
(8)

where K<sub>0</sub> = µ/(1 −µ); β represents the stress loss rate of the retaining wall \[26\];
R<sub>1</sub><sup>2</sup> = (x −B/2)<sup>2</sup>+(y −η)<sup>2</sup>+(z −τ)<sup>2</sup>; R<sub>2</sub><sup>2</sup> = (x −B/2)<sup>2</sup> + (y −η)<sup>2</sup> + (z + τ)<sup>2</sup>.

σ<sub>x</sub>4 = βK<sup>0</sup>γ(y + L/2)

8π(1 −µ)

Z <sub>B/2</sub>

−B/2

Z <sub>d</sub>

0





(1−2µ)

R<sup>3</sup>

3
+ <sup>(1−2µ)(3−4µ)</sup>

R<sup>3</sup>

4
−<sup>3(y+L/2)2</sup>

R<sup>5</sup>

3
−<sup>3(y+L/2)2(3−4µ)</sup>

R<sup>5</sup>

4
−

4(1−µ)(1−2µ)
R<sub>4</sub>(R<sub>4</sub>+z+τ)<sup>2</sup>

1 −<sup>(y+L/2)2(3R4+z+τ)</sup>
R<sub>4</sub><sup>2</sup>(R<sub>4</sub>+z+τ)

+

6τ
R<sub>4</sub><sup>5</sup>

τ −(1 −2µ)(z + τ) + <sup>5(y+L/2)2z</sup>

R<sub>4</sub><sup>2</sup>





τdηdτ
(9)

where R<sub>3</sub><sup>2</sup> = (x −ξ)<sup>2</sup> + (y + L/2)<sup>2</sup> + (z −τ)<sup>2</sup>; R<sub>4</sub><sup>2</sup> = (x −ξ)<sup>2</sup> + (y + L/2)<sup>2</sup>+(z + τ)<sup>2</sup>.

σ<sub>x</sub>3 = −βK<sup>0</sup>γ(y −L/2)

8π(1 −µ)

Z <sub>B/2</sub>

−B/2

Z <sub>d</sub>

0





(1−2µ)

R<sup>3</sup>

5
+ <sup>(1−2µ)(3−4µ)</sup>

R<sup>3</sup>

6
−<sup>3(y−L/2)2</sup>

R<sup>5</sup>

5
−<sup>3(y−L/2)2(3−4µ)</sup>

R<sup>5</sup>

6
−

4(1−µ)(1−2µ)
R<sub>6</sub>(R<sub>6</sub>+z+τ)<sup>2</sup>

1 −<sup>(y−L/2)2(3R6+z+τ)</sup>
R<sub>6</sub><sup>2</sup>(R<sub>6</sub>+z+τ)

+

6τ
R<sub>6</sub><sup>5</sup>

τ −(1 −2µ)(z + τ) + <sup>5(y−L/2)2z</sup>

R<sub>6</sub><sup>2</sup>





τdηdτ
(10)

where R<sub>5</sub><sup>2</sup> = (x −ξ)<sup>2</sup>+(y −L/2)<sup>2</sup>+(z −τ)<sup>2</sup>; R<sub>6</sub><sup>2</sup> = (x −ξ)<sup>2</sup>+(y −L/2)<sup>2</sup> + (z + τ)<sup>2</sup>.

In order to predict the additional lateral stress applied to a single pile, a double Gauss–
Legendre formula was applied in the single excavation analysis using MATLAB R2016a,

<!-- Page 6 -->

Sustainability 2023, 15, 13619
6 of 13

and the principle of superposition of the total additional lateral stress caused by adjacent
excavation can be described as follows:

σx = σ<sup>d</sup>

x + σ<sup>1</sup>

x + σ<sup>x3</sup> + σ<sup>x4</sup>
(11)

2.3. Analysis Method
2.3.1. Pasternak Foundation Model

The Pasternak foundation model \[27\], a two-parameter model, is presented for the
lateral deformation and internal force of nearby piles, which adds a shear layer on the
spring side to considering the shearing effect, and the combined action of surcharge loading
and excavation denoted as:

p = ky −G d<sup>2</sup>y

dx<sup>2</sup>
(12)

The governing equilibrium differential equation for the deformation of passive piles
lying on the Pasternak elastic foundation, suffering from lateral passive loading and
additional lateral stress under the combined action of surcharge loading and excavation,
can be expressed as follows:

EI d<sup>4</sup>y

dx4 + Q d<sup>2</sup>y

dx2 −GD d<sup>2</sup>y

dx2 + kDy = q + σ<sup>x</sup>D
(13)

where Q represents the vertical load at the top of the pile; q denotes the lateral passive
loading cause by the adjacent surcharge loading; σ<sub>x</sub> represents the total additional lateral
stress on the pile. Note that G is equal to zero; the governing equation degenerates into the
Winkler foundation model.

To solve the direct solution for the fourth-order homogenous difference equation, the
finite difference method is adopted. Correspondingly, Equation (13) can be written:

αyi−2 + βyi−1 + λyi + βyi+1 + αyi+2 = σxi + qi/D
(14)

where σ<sub>xi</sub> denotes the additional lateral stress of node i on the pile; q<sub>i</sub> represents the lateral
passive loading of node i on the pile.





α
β
λ



=





1
0
0
−4
1
0
6
−2
1



{B}
(15)

{B} =

n

EI
Dh<sup>4</sup>

Q−GD

Dh<sup>2</sup>
k

o<sub>T</sub>

(16)

The finite difference method was adopted in the pile combined action of surcharge
loading and excavation.

The following parameters, such as the rotations, bending moment, lateral force, and
horizontal pressure of the pile, are shown in below:

θi = 1

2h(y<sub>i+1</sub> −y<sub>i−1</sub>)
(17)

Mi = EI

h2 (y<sup>i+1</sup> −2y<sup>i</sup> + y<sup>i−1</sup>)
(18)

Fi = EI

2h3 (y<sup>i+2</sup> −2y<sup>i+1</sup> + 2y<sup>i−1</sup> −y<sup>i−2</sup>) + Q −GD
2h
(y<sub>i+1</sub> −y<sub>i−1</sub>)
(19)

(q + σ<sub>x</sub>D −pD)<sub>i</sub> = EI

h4 (y<sup>i+2</sup> −4y<sup>i+1</sup> + 6y<sup>i</sup> −4y<sup>i−1</sup> + y<sup>i−2</sup>) + Q −GD

h<sup>2</sup>
(y<sub>i+1</sub> −2y<sub>i</sub> + y<sub>i−1</sub>)
(20)

<!-- Page 7 -->

Sustainability 2023, 15, 13619
7 of 13

By assuming that the pile is free up and down, the boundary conditions can
be presented:














y1 −2y0 + y−1 = 0

EI
<sub>2h</sub>3 (y2 −2y1 + 2y−1 −y−2) +<sup> Q−GD</sup>
2h
(y<sub>1</sub> −y<sub>−1</sub>) = 0

yn+1 −2yn + yn−1 = 0

EI
<sub>2h</sub>3 (yn+2 −2yn+1 + 2yn−1 −yn−2) +<sup> Q−GD</sup>
2h
(y<sub>n+1</sub> −y<sub>n−1</sub>) = 0

(21)

Combining Equations (14) and (21), the pile displacement expression of the combined
action of surcharge loading and excavation is given:

{y}<sub>(n+1)×1</sub> = \[K\]<sup>−1</sup>

<sub>(n+1)×(n+1)</sub>(σ<sub>x</sub> + q/D)<sub>(n+1)×1</sub>
(22)

where \[K\]<sup>−1</sup> is the inverse matrix of \[K\].

\[K\] =





λ + 2β + 4α
−4α
2α
0
β + 2α
λ −α
β
α
α
β
λ
β
α
· · ·
· · ·
· · ·
· · ·
α
β
λ
β
α
α
β
λ −α
β + 2α
0
2α
−4α
λ + 2β + 4α





(n+1)×(n+1)

(23)

2.3.2. Determination of Parameters

G and k are the two parameters in the Pasternak model. And a solution for the shear
stiffness G was presented by Tanahashi et al. \[28\], as below:

G =
E<sub>s</sub>t
6(1 + µ)
(24)

where t is equal to 11D, suggested by Shi et al. \[29\].

A lateral infinite beam lying on a flexible foundation using the modified Boit’s expres-
sion has been previously proposed \[30\]. An empirical formula k, namely the coefficient of
the subgrade modulus, has been adopted by numerous academics \[14,20,31\].

k =
0.65E<sub>s</sub>
(1 −µ<sup>2</sup>)

E<sub>s</sub>D<sub>4</sub>

EI

<sub>1/12</sub>

(25)

3. Verification
3.1. Yan et al.’s In Situ Test

Yan et al. (1983) \[32\] conducted an in situ test to evaluate the reaction of pile founda-
tions in soft soil to adjacent surcharge loading. The in situ test was conducted at the Baosteel
construction site, which was characterized by a 20 m thick clay layer of high compressibility,
overlain with a crust of firm clay layer of 2.5 m. The in situ test experiment comprised
the construction of a 30 m × 22 m (length × width) embankment in close proximity to
the pile groups, which were composed of four steel open tube piles with a diameter of
609 mm, 11 mm wall thickness, and a concrete cap measuring 5.4 m × 5.4 m × 2.45 m
(length × width × height). The spacing between piles was 4.2 m, they had a length of 60 m,
and a bending rigidity EI of 2.1 × 10<sup>8</sup> kN·m<sup>2</sup> was calibrated. The load increments applied
during the experiment produced a surcharge loading of 60, 90, 120, and 150 kPa, within a
period of 417 days.

Figure 3 shows the difference between the measured and estimated lateral displace-
ments of the front pile of Baosteel’s entire pile loading test. The results indicate that
the proposed method is in good agreement with the measured values of the front row

<!-- Page 8 -->

Sustainability 2023, 15, 13619
8 of 13

piles (PI1 and PI3). Additionally, the study compares the calculation results of several
researchers \[15,17,33,34\]. Shao et al. (1994) \[33\] applied the analytical solution method and
showed good agreement within the range of 20 m, but the deformation between 20 m and
30 m exceeded the measured values. Luan et al. (2004) \[34\] employed the non-linear p-curve
method, with a surcharge loading equivalent to 112 kPa and an average soil density of
17.9 kN/m<sup>3</sup>, and the lateral displacement of the pile was closer to the measured value of the
pile PI3. Li et al. (2007) \[15\] calculated the lateral displacement of the pile using Ito’s plastic-
ity theory and the m-method, which exceeded the measured value. Deng et al. (2021) \[17\]
estimated the lateral displacement of the pile using Boussinesq’s plastic deformation theory
with time effects and the elastic–plastic model, which exhibited a good agreement, but the
deformation in the range of 15 m–25 m was larger than the measured value.

Figure 3. Comparison of pile lateral displacement profiles at 417 days \[15,17,33,34\].

3.2. Ong et al.’s Single Pile Centrifuge Model Test

A set of centrifuge experiments from Ong et al. (2006) \[35\] were adopted in kaolin clay
to predict the deformation on an adjacent single pile due to excavation and the result has
already been verified \[24\]. The results showed the lateral displacement of the free head pile
versus that measured for a 1 m, 3 m, 5 m, and 7 m spacing from the excavation face to the
pile centerline; the proposed method fits the measured results well.

3.3. Validation of Numerical Simulation

To validate the proposed approach, the lateral displacement of an adjacent pile induced
by the combined action of surcharge loading and foundation excavation was simulated us-
ing PLAXIS 3D. Figure 4 shows the calculated model dimensions and plan view. Specifically,
a single pile with a free-head length of 12.5 m and a bending stiffness of 2.2 × 10<sup>5</sup> kNm<sup>2</sup>,
with a diameter of 600 mm, was positioned 3 m away from both the excavation pit,
10 m × 10 m × 1.2 m (length × width × depth), and the surcharge loading, 5 m × 5 m
and 10 kPa (length × width and loading magnitudes). The retaining wall structure, which
was 10 m in depth, was constructed to the left of the pile. The top soft clay layer depth
was 6.5 m and the underlying sand layer depth was 6 m. A numerical simulation was
carried out employing direct excavation and surcharge loading, with an elastic model for
the retaining wall structure and the single pile: the Mohr–Coulomb model for soils. The
structural parameters are given in Table 1.

<!-- Page 9 -->

Sustainability 2023, 15, 13619
9 of 13

Figure 4. Model dimensions and plain view.

Table 1. Parameters of the structures.

Structure Type
Young’s Modulus/MPa
Poisson Ratio
Unit Weight/kN·m<sup>3</sup>
c/kPa
ϕ/Degrees

Soft clay
150c<sub>u</sub> \*
0.4
16.5
1
23

Sand
6z \*\*
0.3
20
1
43

Retaining wall
20,000
0.3
27
-
-

Pile
40,000
0.3
27
-
-

\* c<sub>u</sub> denotes the undrained shear strength from Ong et al. (2006) \[35\]; \*\* z represents the depth.

Figure 5 presents a comparison between the results obtained from the analytical
method proposed in the paper and numerical simulation. The lateral displacement profiles
of the pile were analyzed, and the figures in the paper demonstrate an agreement between
the proposed method and the numerical modelling results. Although certain differences
were observed, they were attributed to the model size and the boundary effect in the
numerical simulation.

Figure 5. Proposed method and numerical values of a single pile.

From the above discussion, the proposed method was validated with two published
tests, which examined the issue of the pile foundation induced by adjacent surcharge
loading and excavation, respectively. The method was also validated with a numerical
simulation for pile deformation resulting from the combined action of surcharge loading
and foundation excavation. The comparison showed that the proposed method is rapid and
effective in evaluating pile responses subjected to such conditions during the preliminary
design stage.

4. Parametric Study and Results of Analysis

In this part, a series of parametric investigations were conducted, aimed at compre-
hensively understanding the influence of various factors on the lateral displacement of the
pile due to the combined action of surcharge loading and foundation excavation, including

<!-- Page 10 -->

Sustainability 2023, 15, 13619
10 of 13

the loading dimensions, loading magnitudes, and three-dimensional excavation dimen-
sions. To facilitate direct comparison between the different factors, this study employs the
aforementioned numerical simulation example. In general, the basic condition is as follows:
the length Le, width Be, and depth d of the excavation are defined as 10 m, 10 m, and 1.2 m,
respectively; the length L, width B, and loading magnitude p of the surcharge loading are
given as 5 m, 5 m, and 10 kPa, respectively.

4.1. Influence of Loading Dimensions and Loading Magnitudes

The findings presented in Figure 6 demonstrate a relationship between the horizontal
deformation of a pile and the surcharge loading conditions. The results indicate that
increasing loading dimensions and magnitudes lead to a corresponding increase in the
induced lateral displacement of the pile. Specifically, the maximum horizontal deformation
of the pile increases by 33.9% as the surcharge loading length is increased from 5 m to 15 m,
as depicted in Figure 6a. Additionally, Figure 6b illustrates that increasing the surcharge
loading width from 1 m to 10 m results in a 72.3% increase in the maximum horizontal
deformation of the pile. Moreover, Figure 6c shows that as the loading magnitudes increase
from 5 kPa to 20 kPa; and the maximum lateral deformation of the pile increases by
285.3%, from 19 mm to 73.2 mm. Based on these results, it can be concluded that loading
magnitudes have the greatest impact on the sensitivity to lateral displacement of the pile
under different loading conditions, followed by the loading width and loading length,
respectively. Therefore, it is recommended to avoid concentrated loading and to divide the
loading area into long strips as much as possible in engineering design.

(a)
(b)
(c)

Figure 6. Influence of surcharge loading conditions on lateral displacement of the pile: (a) Surcharge
loading length L (m); (b) Surcharge loading width B (m); (c) Surcharge loading magnitudes p (kPa).

4.2. Influence of Three-Dimensional Excavation Dimensions

The lateral displacement of a pile with three-dimensional excavation dimensions is
presented in Figure 7. The maximum horizontal deformation of the pile increases by 78.6%
as the excavation length increases from 10 m to 20 m, as shown in Figure 7a. Similarly, an
increase of 43.9% in the maximum lateral displacement of the pile is observed in Figure 7b
as the excavation width increases from 1 m to 10 m. Moreover, Figure 7c illustrates that
an increase of 143.9% in the maximum lateral displacement of the pile is observed as
the excavation depth increases from 1.2 m to 5 m. Consequently, the sensitivity to lateral
displacement of the pile under different three-dimensional excavation dimensions is ranked
as follows, from largest to smallest: excavation depth, excavation length, excavation width.
Therefore, it is recommended to conduct a step excavation for each layer of soil, and for the
soil to be excavated away from the pile foundation first in engineering design.

<!-- Page 11 -->

Sustainability 2023, 15, 13619
11 of 13

(a)
(b)
(c)

Figure 7. Influence of three-dimensional excavation dimensions on lateral displacement of the pile:
(a) Excavation length, Le (m); (b) Excavation width, Be (m); (c) Excavation depth, d (m).

5. Conclusions

This paper presents a simplified analytical approach to assess the pile deformation
response due to the combined action of surcharge loading and foundation excavation. The
following conclusions can be shown:

(1)
The proposed method utilizes a two-stage process for predicting the pile deformation.
In the first stage, the passive loading caused by surcharge loading and the additional
lateral stress acting on the centerline of the passive pile due to excavation are calcu-
lated. Furthermore, the exponential variation in the critical earth pressure with time
is also taken into account. In the second stage, the Pasternak foundation model and
finite difference method are used to solve the pile deformation.
(2)
The feasibility of the suggested approach is validated through two published mea-
surements of surcharge loading and excavation, respectively, and a 3D numerical
simulation under the combined action of surcharge loading and foundation excava-
tion. The predictions of the suggested approach are in general agreement with the
results of two published measurements and a 3D numerical simulation.
(3)
Parametric analyses are performed to explore the influence of several factors on the
lateral displacement of a pile in association with the combined action of surcharge
loading and foundation excavation, including the loading dimensions, loading mag-
nitudes, and excavation three-dimensional dimensions.
(4)
Increasing loading magnitudes will significantly increase the adverse effects on the
pile, making it imperative to avoid concentrated loading and instead divide the
loading area into long strips in engineering design.
(5)
Increasing excavation depth will clearly improve the negative impacts on the pile,
prompting the recommendation that a step excavation be conducted for each soil
layer and that soil be excavated away from the pile foundation in engineering design.
(6)
For further research, the response of passive pile groups under the combined action
of pile loading and the excavation of foundation pits \[36\], the time-dependent aspects
of passive pile groups, and environmental factors will require future research.

Author Contributions: Conceptualization, T.L., M.Y. and X.C.; methodology, T.L.; validation, T.L.,
M.Y. and X.C.; writing—original draft preparation, T.L.; writing—review and editing, T.L., M.Y. and
X.C. All authors have read and agreed to the published version of the manuscript.

Funding: This research was funded by the National Natural Science Foundation of China (Grant
No. 41877236).

Institutional Review Board Statement: Not applicable.

Informed Consent Statement: Not applicable.

<!-- Page 12 -->

Sustainability 2023, 15, 13619
12 of 13

Data Availability Statement: Not applicable.

Conflicts of Interest: The authors declare no conflict of interest.

References

1.
Son, M.; Cording, E.J. Estimation of Building Damage Due to Excavation-Induced Ground Movements. J. Geotech. Geoenviron.
Eng. 2005, 131, 162–177. \[CrossRef\]
2.
Zheng, G.; Peng, S.Y.; Ng, C.W.W.; Diao, Y. Excavation effects on pile behaviour and capacity. Can. Geotech. J. 2012, 49, 1347–1356.
\[CrossRef\]
3.
Li, Z.W.; Zheng, G. Finite element analysis of response of building with different stiffnesses adjacent to excavation. Rock Soil
Mech. 2013, 34, 1807–1814. \[CrossRef\]
4.
Li, H.; Liu, S.; Tong, L. A numerical interpretation of the soil-pile interaction for the pile adjacent to an excavation in clay. Tunn.
Undergr. Space Technol. 2022, 121, 104344. \[CrossRef\]
5.
Randolph, M.F.; Houlsby, G.T. The Limiting Pressure on a Circular Pile Loaded Laterally in Cohesive Soil. Géotechnique
1984, 34, 613–623. \[CrossRef\]
6.
Goh, A.T.C.; The, C.I.; Wong, K.S. Analysis of Piles Subjected to Embankment Induced Lateral Soil Movements. J. Geotech.
Geoenviron. Eng. 1997, 123, 792–801. \[CrossRef\]
7.
Ellis, E.A.; Durrani, I.K.; Reddish, D.J. Numerical modelling of discrete pile rows for slope stability and generic guidance for
design. Géotechnique 2010, 60, 185–195. \[CrossRef\]
8.
Li, H.Q.; Wei, L.M.; Feng, S.Y.; Chen, Z. Behavior of Piles Subjected to Surcharge Loading in Deep Soft Soils: Field Tests. Geotech.
Geol. Eng. 2019, 37, 4019–4029. \[CrossRef\]
9.
Chai, J.; Shen, S.; Ding, W.; Zhu, H.; Carter, J. Numerical investigation of the failure of a building in Shanghai, China. Comput.
Geotech. 2014, 55, 482–493. \[CrossRef\]
10.
Wang, W.D.; Li, Q.; Hu, Y.; Shi, J.W.; Ng, C.W.W. Field Investigation of Collapse of a 13-Story High-Rise Residential Building in
Shanghai. J. Perform. Constr. Facil. 2017, 31, 04017012. \[CrossRef\]
11.
Wang, W.D.; Ng, C.W.W.; Hong, Y.; Hu, Y.; Li, Q. Forensic study on the collapse of a high-rise building in Shanghai: 3D centrifuge
and numerical modelling. Géotechnique 2019, 69, 847–862. \[CrossRef\]
12.
Tan, Y.; Jiang, W.Z.; Rui, H.S.; Lu, Y.; Wang, D.L. Forensic Geotechnical Analyses on the 2009 Building-Overturning Accident in
Shanghai, China: Beyond Common Recognitions. J. Geotech. Geoenviron. Eng. 2020, 146, 05020005. \[CrossRef\]
13.
Xu, F. Investigation, Analysis and Rehabilitation of the Collapse of Lotus Riverside Residential Building in Shanghai; Tongji University:
Shanghai, China, 2020.
14.
Yang, T.; Tong, L.Y.; Pan, H.S. Lateral force and displacement of passive pile under surcharge loading and excavation of foundation
pit. J. Southeast Univ. (Nat. Sci. Ed.) 2021, 51, 449–455.
15.
Li, Z.C.; Yang, M. Computation Module of Passive Piles and Its Practical Calculation Method Considering Soil Arching Effect.
J. Tongji Univ. 2007, 07, 893–898.
16.
Zhu, M.X. Research on Behavior Mechanism of Passive Pile under Combined Loads; Southeast University: Nanjing, China, 2016.
17.
Deng, H.Y. Study on Bearing Characteristics of Pile Foundation under Surcharge Load in Coastal Reclamation Area; Southeast University:
Nanjing, China, 2021.
18.
Poulos, H.G.; Chen, L.T. Pile Response Due to Excavation-Induced Lateral Soil Movement. J. Geotech. Geoenviron. Eng.
1997, 123, 94–99. \[CrossRef\]
19.
Liang, F.Y.; Yu, F.; Li, J.P. Analysis of bearing capacity of a single pile under adjacent building subjected to lateral soil movements.
Rock Soil Mech. 2010, 31, 449–454.
20.
Liang, F.; Yu, F.; Han, J. A simplified analytical method for response of an axially loaded pile group subjected to lateral soil
movement. Ksce J. Civ. Eng. 2013, 17, 368–376. \[CrossRef\]
21.
Zhang, A.J.; Mo, H.H.; Li, A.G. Two-step analysis method for behavior of adjacent piles due to foundation pit excavation. Chin. J.
Rock Mech. Eng. 2013, 32 (Suppl. S1), 2746–2750.
22.
Qiu, J.H. Study on the Influence of Culvert Foundation Pit Construction on Plain Concrete Pile Composite Foundation in Soft Soil Area;
Guangzhou University: Guangzhou, China, 2020.
23.
Ito, T.; Matsui, T. Methods to Estimate Lateral Force Acting on Stabilizing Piles. Soils Found. 1975, 15, 43–59. \[CrossRef\]
24.
Li, T.; Yang, M.; Chen, X. A Simplified Analytical Method for the Deformation of Pile Foundations Induced by Adjacent Excavation
in Soft Clay. Buildings 2023, 13, 1919. \[CrossRef\]
25.
Mindlin, R.D. Force at a Point in the Interior of a Semi-Infinite Solid. Physics 1936, 7, 195–202. \[CrossRef\]
26.
Wei, G.; Liu, Y.Y.; Zhang, Y.Z. Calculation method of adjacent shield tunnel deformation caused by deformation of foundation pit
envelope. J. Nat. Disasters 2020, 29, 161–172.
27.
Pasternak, P.L. On a New Method of an Elastic Foundation by Means of Two Foundation Constants; Gosudarstvennoe Izdatelstro
Liberaturi po Stroitelstvui Arkhitekture: Moscow, Russia, 1954.
28.
Tanahashi, H. Formulas for an Infinitely Long Bernoulli-Euler Beam on the Pasternak Model. Soils Found. 2004, 44, 109–118.
\[CrossRef\] \[PubMed\]

<!-- Page 13 -->

Sustainability 2023, 15, 13619
13 of 13

29.
Shi, J.; NG, C.W.W.; Chen, Y. Three-dimensional numerical parametric study of the influence of basement excavation on existing
tunnel. Comput. Geotech. 2015, 63, 146–158. \[CrossRef\]
30.
Vesic, A.B. Bending of beams resting on isotropic elastic solid. J. Eng. Mech. Div. 1961, 87, 35–53. \[CrossRef\]
31.
Zhang, C.R.; Huang, M.S. Behavior of pile foundation due to excavation-induced lateral soil movement. Chin. J. Geotech. Eng.
2012, 34 (Suppl. S1), 565–570.
32.
Yan, R.J.; Ma, F.T.; Wang, W.L.; Shang, G.Z. Full-scale test on passive piles. In Proceedings of the 4th National China Conference
on Soil Mechanics and Foundation Engineering, China Architectural Industry, Beijing, China, 1 December 1983; pp. 221–228.
33.
Shao, J.Y.; Zhu, S. Side Displacement of Soft Clay Foundation and Pile under Heaped Load. Met. Mine 1994, 217, 30–33.
34.
Luan, M.T.; Han, L.J.; Nian, T.K. A Simplified Analysis of Interaction of Soils and Pile in Passive State. J. Disaster Prev. Mitig. Eng.
2004, 4, 370–374.
35.
Ong, D.E.; Leung, C.E.; Chow, Y.K. Pile Behavior due to Excavation-Induced Soil Movement in Clay. I: Stable Wall. J. Geotech.
Geoenviron. Eng. 2006, 132, 36–44. \[CrossRef\]
36.
Jamil, I.; Ahmad, I.; Ullah, W.; Ahmad, M.; Sabri, M.M.S.; Majdi, A. Experimental Study on Lateral and Vertical Capacity of Piled
Raft and Pile Group System in Sandy Soil. Appl. Sci. 2022, 12, 8853. \[CrossRef\]

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
