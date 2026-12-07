<!-- Page 5 -->

### Table 1. Model pile dimensions and soil at pile base.

| Piles | Type of Pile | Length<br>(m) | Diameter<br>(m) | Soil at Pile Base |
| --- | --- | --- | --- | --- |
| T22D0.6 | Bored | 22.0 | 0.6 | Stiff clay |
| T27D0.6 | Bored | 27.0 | 0.6 | 1st Sand |
| T39D1.0 | Bored | 39.0 | 1.0 | Stiff clay |
| T55D1.0 | Bored | 55.0 | 1.0 | 2nd Sand |
| T55D1.5 | Bored | 55.0 | 1.5 | 2nd Sand |

<!-- Page 7 -->

### Table 2. Speswhite kaolin clay parameters for numerical method verification.

| Parameters | Symbol | Unit | Speswhite Kaolin Clay | Pile |
| --- | --- | --- | --- | --- |
| Material property |  |  |  |  |
| Material model | - | - | HSsmall | LE |
| Drainage type | - | - | Drained | NP |
| Unit weight below phreatic level | γ<sub>sat</sub> | kN/m<sup>3</sup> | 17 | - |
| Unit weight above phreatic level | γ<sub>unsat</sub> | kN/m<sup>3</sup> | 10.5 | 24 |
| Secant stiffness in standard drained triaxial test | E<sub>50</sub><sup>ref</sup> | kN/m<sup>2</sup> | 1500 | E = 2.7 × 10<sup>7</sup> |
| Tangent stiffness for primary oedometer loading | E<sub>oed</sub><sup>ref</sup> | kN/m<sup>2</sup> | 750 | - |
| Unloading/reloading stiffness | E<sub>ur</sub><sup>ref</sup> | kN/m<sup>2</sup> | 8000 | - |
| Power for stress level dependency of stiffness | power (m) | - | 1.00 | - |
| Cohesion | C’<sub>ref</sub> | kN/m<sup>2</sup> | 0.00 | - |
| Friction angle | ϕ′ | degree | 21.00 | - |
| Dilatancy angle | ψ | degree | 0 | - |
| Shear strain at which Gs = 0.722G<sub>0</sub> | γ<sub>0.7</sub> | - | 0.0002 | - |
| Shear modulus at very small strain | G<sub>0</sub><sup>ref</sup> | kN/m<sup>2</sup> | 33300 | - |
| Poisson’s ratio | v’<sub>ur</sub> | - | 0.20 | v(nu) = 0.15 |
| Reference pressure | P<sub>ref</sub> | kN/m<sup>2</sup> | 100 | - |
| Coefficient of lateral earth pressure for a normally | K<sub>0</sub><sup>nc</sup> | - | 0.64 | - |
| Failure ratio | R<sub>f</sub> | - | 0.9 | - |
| Interface reduction factor | R<sub>inter</sub> | - | 0.75 | 1 |
| Over consolidation ratio | OCR | - | 1.00 | - |
| References | - | - | after Benz \[29\] |  |
| Groundwater property |  |  |  |  |
| Data set |  | - | User-defined | Non porous |
| Model |  | - | Van Genuchten | - |
| Residual saturation | S<sub>res</sub> | - | 0.0500 | - |
| Saturated saturation | S<sub>sat</sub> | - | 1.000 | - |
| Fitting parameters (Van Genuchten) | g<sub>n</sub> | - | 1.600 | - |
| Fitting parameters (Van Genuchten) | g<sub>a</sub> | 1/m | 0.0400 | - |
| Fitting parameters (Van Genuchten) | g<sub>l</sub> | - | 0.5000 | - |
| Horizontal Permeability | k<sub>x</sub> | m/day | 8.64 × 10<sup>−3</sup> | - |
| Vertical Permeability | k<sub>y</sub> | m/day | 8.640 × 10<sup>−3</sup> | - |
| References |  |  | Gallipoli et al. \[32\] |  |

<!-- Page 8 -->

### Table 3. Model parameters used in analyses.

| Parameters | Unit | Weathered<br>Clay | Soft Clay | Medium<br>Stiff Clay | Stiff to<br>Very Stiff<br>Clay | 1st Sand | 2nd sand | Hard Clay | Pile |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  | Material property |  |  |  |  |
| Model | - | MC | HSsmall | HSsmall | HSsmall | MC | MC | HSsmall | LE |
| Material<br>type | - | Undrained | Drained | Drained | Drained | Drained | Drained | Drained | NP |
| γ<sub>sat</sub> | kN/m<sup>3</sup> | 17 | 16.5 | 18 | 20 | 20 | 20 | 20 | - |
| γ<sub>unsat</sub> | kN/m<sup>3</sup> | 16 | 15 | 17 | 18 | 19 | 19 | 18 | 24 |
| E<sub>50</sub><sup>ref</sup> | kN/m<sup>2</sup> | E<sup>′</sup> = 6000 | 800 | 1650 | 8500 | E<sup>′</sup> = 85,800 | E<sup>′</sup> = 85,800 | 30,000 | E = 2.70 × 10<sup>7</sup> |
| E<sub>oed</sub><sup>ref</sup> | kN/m<sup>2</sup> | - | 850 | 1650 | 9000 | - | - | 30,000 | - |
| E<sub>ur</sub><sup>ref</sup> | kN/m<sup>2</sup> | - | 8000 | 5400 | 30,000 | - | - | 120,000 | - |
| power (m) | - | - | 1.00 | 1.00 | 1.00 | - | - | 1.00 | - |
| C’<sub>ref</sub> | kN/m<sup>2</sup> | Su = 40 | 1.00 | 10.00 | 25.00 | 0.1 | 0.1 | 40.00 | - |
| ϕ′ | degree | 0 | 23 | 25 | 26 | 36 | 37 | 24 | - |
| ψ | degree | 0 | 0 | 0 | 0 | 5 | 5 | 0 | - |
| γ<sub>0.7</sub> | - | - | 0.05000 | 0.00100 | 0.00100 | - | - | 0.00150 | - |
| G<sub>0</sub><sup>ref</sup> | kN/m<sup>2</sup> | - | 10,000 | 16,000 | 50,000 | - | - | 124,000 | - |
| v’<sub>ur</sub> | - | 0.30 | 0.20 | 0.20 | 0.20 | 0.30 | 0.30 | 0.20 | v(nu) = 0.15 |
| P<sub>ref</sub> | kN/m<sup>2</sup> | - | 100 | 100 | 100 | - | - | 100 | - |
| K<sub>0</sub><sup>nc</sup> | - | - | 0.74 | 0.65 | 0.50 | 0.5 | 0.5 | 0.50 | - |
| R<sub>f</sub> | - | - | 0.90 | 0.90 | 0.90 | - | - | 0.90 | - |
| R<sub>inter</sub> | - | - | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 1.00 |
| OCR | - | - | 1.2 | 2.0 | 2.0 | - | - | 1.1 | - |
|  |  |  |  |  | Groundwater property |  |  |  |  |
| Data set | - | Standard | Standard | Standard | Standard | Standard | Standard | Standard | - |
| Soil type | - | Coarse | Very fine | Fine | Fine | Coarse | Fine | Fine | - |
| k<sub>x</sub> | m/day | 8.64 × 10<sup>−7</sup> | 8.64 × 10<sup>−5</sup> | 8.64 × 10<sup>−4</sup> | 8.64 × 10<sup>−4</sup> | 1.60 | 0.80 | 8.64 × 10<sup>−5</sup> | - |
| k<sub>y</sub> | m/day | 8.64 × 10<sup>−7</sup> | 8.64 × 10<sup>−5</sup> | 8.64 × 10<sup>−4</sup> | 8.64 × 10<sup>−4</sup> | 1.60 | 0.80 | 8.64 × 10<sup>−5</sup> | - |

<!-- Page 10 -->

### Table 4. Applied loads.

| Piles | Stress 10%D <sup>1</sup><br>(kN/m<sup>2</sup>) | Load 10%D <sup>1</sup><br>(Ton) | Applied Stress<br>2 (kN/m2) | Applied Load <sup>2</sup><br>(Ton) |
| --- | --- | --- | --- | --- |
| T22D0.6 | 12,000 | 340 | 4800 | 136 |
| T27D0.6 | 22,000 | 625 | 8800 | 250 |
| T39D1.0 | 30,000 | 2365 | 12,000 | 945 |
| T55D1.0 | 45,700 | 3600 | 18,280 | 1440 |
| T55D1.5 | 33,850 | 6000 | 13,540 | 2400 |
