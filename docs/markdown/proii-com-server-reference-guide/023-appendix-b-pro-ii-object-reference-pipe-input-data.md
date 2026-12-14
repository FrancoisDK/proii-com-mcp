# Appendix B: Pro II Object Reference: Pipe Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 242-245. Docling detected 4 table(s) in this section.

## Table B.12A Pipe Unit Operation Input Data

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property                                     | Attribute Name                               | Index                                        | Units                                        | Type                                         | Description                                  |
|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|
| Pipe Input Data                              | Pipe Input Data                              | Pipe Input Data                              | Pipe Input Data                              | Pipe Input Data                              | Pipe Input Data                              |
| Pipe Documentation, Class = Pipe             | Pipe Documentation, Class = Pipe             | Pipe Documentation, Class = Pipe             | Pipe Documentation, Class = Pipe             | Pipe Documentation, Class = Pipe             | Pipe Documentation, Class = Pipe             |
| Descriptive name                             | UnitName                                     |                                              |                                              | Char                                         | 40 char max                                  |
| Pipe Configuration, Class = Pipe             | Pipe Configuration, Class = Pipe             | Pipe Configuration, Class = Pipe             | Pipe Configuration, Class = Pipe             | Pipe Configuration, Class = Pipe             | Pipe Configuration, Class = Pipe             |
| Inside Diameter                              | LineInsideDiam                               |                                              | FLEN                                         | Real                                         |                                              |
| NPS                                          | NPS                                          | NPS                                          | NPS                                          | NPS                                          | NPS                                          |
| - Size                                       | NominalPipeSize                              |                                              |                                              | Real                                         |                                              |
| - Schedule                                   | PipeSchedule                                 |                                              |                                              | Real                                         |                                              |
| Length                                       | LineLength                                   |                                              | LENG                                         | Int                                          |                                              |
| Number of Segments                           | NumSegments                                  |                                              |                                              | Real                                         |                                              |
| Elevation gain                               | NetChangeInElevn                             |                                              | LENG                                         | Real                                         |                                              |
| Flow efficiency                              | LineFlowEffic                                |                                              | PCT                                          | Real                                         |                                              |
| Moody friction factor                        | LineFrictFactor                              |                                              |                                              | Real                                         |                                              |
| Absolute roughness                           | AbsLineRoughness                             |                                              | FLEN                                         | Real                                         |                                              |
| Relative roughness                           | RelLineRoughness                             |                                              |                                              | Real                                         |                                              |
| Allowable Diameters for Sizing, Class = Pipe | Allowable Diameters for Sizing, Class = Pipe | Allowable Diameters for Sizing, Class = Pipe | Allowable Diameters for Sizing, Class = Pipe | Allowable Diameters for Sizing, Class = Pipe | Allowable Diameters for Sizing, Class = Pipe |
| Number of Pipe sizes supplied                | NumSizes                                     |                                              |                                              | Int                                          |                                              |

## Table B.12A Pipe Unit Operation Input Data

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property                         | Attribute Name                   | Index                            | Units                            | Type                             | Description                                                                                                                                                               |
|----------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pipe Input Data                  | Pipe Input Data                  | Pipe Input Data                  | Pipe Input Data                  | Pipe Input Data                  | Pipe Input Data                                                                                                                                                           |
| Available diameters              | SizingPipeInTDiam                | 0 to N-1                         | FLEN                             | Real                             | N=NumSizes                                                                                                                                                                |
| Available NPS                    | SizingNomPipeSize                | 0 to N-1                         |                                  | Real                             | Value in inches                                                                                                                                                           |
| Available schedule values        | SizingPipeSchedules              | 0 to N-1                         |                                  | Int                              |                                                                                                                                                                           |
| Process Conditions, Class = Pipe | Process Conditions, Class = Pipe | Process Conditions, Class = Pipe | Process Conditions, Class = Pipe | Process Conditions, Class = Pipe | Process Conditions, Class = Pipe                                                                                                                                          |
| Duty                             | HeatDuty                         |                                  | DUTY                             | Real                             |                                                                                                                                                                           |
| U                                | HeatTransfCoeff                  |                                  | HTCO                             | Real                             |                                                                                                                                                                           |
| Ambient temperature              | AmbientTemperature               |                                  | TEMP                             | Real                             |                                                                                                                                                                           |
| Isothermal operation             | IsothermalFlag                   |                                  |                                  | Int                              | Missing - Exit temperature includes heat transfer 1 - Outlet temperature will be the same as the inlet temperature and PRO/II automatically calculates the required duty. |

## Table B.12A Pipe Unit Operation Input Data

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property                  | Attribute Name       | Index           | Units           | Type            | Description                                                                                                                                                                                                                                                     |
|---------------------------|----------------------|-----------------|-----------------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pipe Input Data           | Pipe Input Data      | Pipe Input Data | Pipe Input Data | Pipe Input Data | Pipe Input Data                                                                                                                                                                                                                                                 |
| Pressure drop correlation | PressDropCorrelation |                 |                 | Int             | 1 - Beggs-Brill- Moody 2 - Olimens 3 - Dukler-Eaton- Flanigan 4 - Gray 5 - Hagedorn- Brown 6 - Mukherjee- Brill 7 - Beggs-Brill- Moody w/Palmer mod 8 - User supplied correlation 1 9 - User supplied correlation 2 10 - Proprietary user 11 - Proprietary user |
| Pressure drop estimate    | DeltaPEstimate       |                 | PDIF            | Real            |                                                                                                                                                                                                                                                                 |
| Pressure drop tolerance   | DPRelConvergToler    |                 |                 | Real            |                                                                                                                                                                                                                                                                 |

## Table B.12A Pipe Unit Operation Input Data

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property                                     | Attribute Name         | Index                  | Units                  | Type                   | Description                                                       |
|----------------------------------------------|------------------------|------------------------|------------------------|------------------------|-------------------------------------------------------------------|
| Pipe Input Data                              | Pipe Input Data        | Pipe Input Data        | Pipe Input Data        | Pipe Input Data        | Pipe Input Data                                                   |
| Disable acceleration pressure gradient calcs | AccelTermFlag          |                        |                        | Int                    | Missing - Not disabled 1 - Disabled                               |
| Calculate pressure from outlet to inlet      | BackwardDPCalcFlag     |                        |                        | Int                    | Missing - Calc in forward direction 1 - Calc from outlet to inlet |
| Fittings factor                              | FittingResisCoeff      |                        |                        | Real                   |                                                                   |
| Maximum allowable pressure drop              | SizingDeltaP           |                        | PDIF                   | Real                   |                                                                   |
| Maximum allowable velocity                   | SizingMaxVelocity      |                        | VELO                   | Real                   |                                                                   |
| Minimum allowable pressure                   | SizingMinPress         |                        | PRES                   | Real                   |                                                                   |
| Method                                       | MethodData             | 0                      |                        | Meth ID                | Use element 0                                                     |
| Feeds, Class = Pipe                          | Feeds, Class = Pipe    | Feeds, Class = Pipe    | Feeds, Class = Pipe    | Feeds, Class = Pipe    | Feeds, Class = Pipe                                               |
| Number of feeds                              | CurrentFeeds           |                        |                        | Int                    |                                                                   |
| Feed StreamIDs                               | FeedData               | 0 to N-1               |                        | Strm ID                | N=CurrentFeeds                                                    |
| Products, Class = Pipe                       | Products, Class = Pipe | Products, Class = Pipe | Products, Class = Pipe | Products, Class = Pipe | Products, Class = Pipe                                            |
| Number of products                           | CurrentProducts        |                        |                        | Int                    |                                                                   |
