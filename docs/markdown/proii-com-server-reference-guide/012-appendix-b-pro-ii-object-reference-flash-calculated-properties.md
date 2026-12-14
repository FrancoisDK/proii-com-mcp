# Appendix B: Pro II Object Reference: Flash Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 196-219. Docling detected 26 table(s) in this section.

## Table B.4A Flash Unit Operation Input Data

Read an attribute: FlashObject.GetAttribute(AttributeName, Index)

| Property                 | Attribute Name   | Index            | Units            | Type             | Description      |
|--------------------------|------------------|------------------|------------------|------------------|------------------|
| Flash Input Data         | Flash Input Data | Flash Input Data | Flash Input Data | Flash Input Data | Flash Input Data |
| Absolute tolerance value | AbsTol           |                  |                  | Real             |                  |
| Relative tolerance value | RelTol           |                  |                  | Real             |                  |

## Table B.4B Flash Unit Operation Calculated Properties

Read an attribute: FlashObject.GetAttribute(AttributeName, Index)

Write an attribute: FlashObject.PutAttribute(AttributeName, Index)

| Property                        | Attribute Name                  | Index     | Units   | Type   | Description         |
|---------------------------------|---------------------------------|-----------|---------|--------|---------------------|
| Flash Calculated Properties     | Flash Calculated Properties     |           |         |        |                     |
| Flash Conditions, Class = Flash | Flash Conditions, Class = Flash |           |         |        |                     |
| Temperature                     | TempCalc                        |           | TEMP    | Real   |                     |
| Pressure                        | PressCalc                       |           | PRES    | Real   |                     |
| Duty                            | DutyCalc                        |           | DUTY    | Real   |                     |
| Pressure drop                   | PressGainCalc                   |           | PDIF    | Real   |                     |
| Specification, Class = Spec     | Specification, Class = Spec     |           |         |        |                     |
| Calculated spec value           | SpecValueCalc                   |           |         |        | Real                |
| Entrainment, Class = Flash      | Entrainment, Class = Flash      |           |         |        |                     |
| Entrained molar rates           | EntrMolarRates                  | 0 to N- 1 |         | Real   | N=EntrainmentC ount |

## Table B.4B Flash Unit Operation Calculated Properties

Read an attribute: FlashObject.GetAttribute(AttributeName, Index)

Write an attribute: FlashObject.PutAttribute(AttributeName, Index)

| Entrained weight rates                     | EnteightRates                              | 0 to N- 1                                  | Real                                       |                                            |
|--------------------------------------------|--------------------------------------------|--------------------------------------------|--------------------------------------------|--------------------------------------------|
| Combined Streams (InTernal), Class = Flash | Combined Streams (InTernal), Class = Flash | Combined Streams (InTernal), Class = Flash | Combined Streams (InTernal), Class = Flash | Combined Streams (InTernal), Class = Flash |
| InTernal feed StreamID                     | MergedFeed                                 | 0                                          | Strm ID                                    | Use element 0                              |
| InTernal product StreamID                  | MergedProduct                              | 0                                          | Strm ID                                    | Use element 0                              |

## Combined Stream Properties (InTernal), Class = Stream

| Temperature   | Temperature        | TEMP   | Real   |
|---------------|--------------------|--------|--------|
| Pressure      | Pressure           | PRES   | Real   |
| Enthalpy      | TotalMolarEnthalpy | ENTH   | Real   |
| Entropy       | TotalMolarEntropy  | ENTR   | Real   |
| Cp            | VaporMolarCp       | CP     | Real   |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table 3-1.

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                            | Attribute Name                      | Inde x                              | Units                               | Type                                | Description                                         |
|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-----------------------------------------------------|
| ACE Input Data                      | ACE Input Data                      | ACE Input Data                      | ACE Input Data                      | ACE Input Data                      | ACE Input Data                                      |
| ACE Documentation, Class = UaUOP    | ACE Documentation, Class = UaUOP    | ACE Documentation, Class = UaUOP    | ACE Documentation, Class = UaUOP    | ACE Documentation, Class = UaUOP    | ACE Documentation, Class = UaUOP                    |
| Descriptive name                    | UnitName                            |                                     |                                     | Char                                | 40 char max                                         |
| ACE Configuration, Class = UaUOP    | ACE Configuration, Class = UaUOP    | ACE Configuration, Class = UaUOP    | ACE Configuration, Class = UaUOP    | ACE Configuration, Class = UaUOP    | ACE Configuration, Class = UaUOP                    |
| Calculation mode                    | IparmDataIn                         | 0                                   |                                     | INT                                 | 0 - rating mode (default) 1 - design mode           |
| Simulation Model                    | IparmDataIn                         | 70                                  |                                     | INT                                 | 0 - Pro/II's ACE 1 - HTRI's Xace                    |
| HTRI file name                      | IuTextData                          | 3                                   |                                     | Char                                | 256 char max                                        |
| ACE Air Side Options, Class = UaUOP | ACE Air Side Options, Class = UaUOP | ACE Air Side Options, Class = UaUOP | ACE Air Side Options, Class = UaUOP | ACE Air Side Options, Class = UaUOP | ACE Air Side Options, Class = UaUOP                 |
| Hot side                            | IparmDataIn                         | 1                                   |                                     | INT                                 | 0 - tube side hot (default) 1 - air side hot        |
| Flow Direction                      | IparmDataIn                         | 2                                   |                                     | INT                                 | 0 - countercurrent flow(default) 1 - cocurrent flow |
| Number of tubes per bundle          | IparmDataIn                         | 5                                   |                                     | INT                                 |                                                     |
| Number of tube passes per bundle    | IparmDataIn                         | 6                                   |                                     | INT                                 | Allowed range is 1 <= nTubePass                     |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                | Attribute Name                          | Inde x                                  | Units                                   | Type                                    | Description                                                                              |
|-----------------------------------------|-----------------------------------------|-----------------------------------------|-----------------------------------------|-----------------------------------------|------------------------------------------------------------------------------------------|
|                                         |                                         |                                         |                                         |                                         | <= 16                                                                                    |
| Number of tube rows per bundle          | IparmDataIn RparmDataIn                 | 10                                      |                                         | INT                                     |                                                                                          |
| Area per bundle                         |                                         | 0                                       | AREA                                    | Real                                    |                                                                                          |
| Tube bundle width                       | RparmDataIn                             | 35                                      | LENG                                    | Real                                    |                                                                                          |
| Tube bundle length                      | RparmDataIn                             | 38                                      | LENG                                    | Real                                    |                                                                                          |
| ACE Multi Bundle Options, Class = UaUOP | ACE Multi Bundle Options, Class = UaUOP | ACE Multi Bundle Options, Class = UaUOP | ACE Multi Bundle Options, Class = UaUOP | ACE Multi Bundle Options, Class = UaUOP | ACE Multi Bundle Options, Class = UaUOP                                                  |
| Number of bundles in series per bay     | IparmDataIn                             | 14                                      |                                         | INT                                     |                                                                                          |
| Number of bays in parallel              | IparmDataIn                             | 18                                      |                                         | INT                                     |                                                                                          |
| Number of bundles in parallel per bay   | IparmDataIn                             | 15                                      |                                         | INT                                     |                                                                                          |
| ACE Tube side Data, Class = UaUOP       | ACE Tube side Data, Class = UaUOP       | ACE Tube side Data, Class = UaUOP       | ACE Tube side Data, Class = UaUOP       | ACE Tube side Data, Class = UaUOP       | ACE Tube side Data, Class = UaUOP                                                        |
| Tube diameter option                    | IparmDataIn                             | 57, 61                                  |                                         | INT                                     | Index 57=1 - Outside diameter (Default) Index 61=1 - Nominal Pipe (Set other index to 0) |
| Outside tube                            | RparmDataIn                             | 10                                      | FLEN                                    | Real                                    |                                                                                          |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                         | Attribute Name   | Inde x     | Units   | Type   | Description                                                                                                                  |
|----------------------------------|------------------|------------|---------|--------|------------------------------------------------------------------------------------------------------------------------------|
| diameter                         |                  |            |         |        |                                                                                                                              |
| Tube Inside tube diameter option | IparmDataIn      | 58, 59, 60 |         | INT    | Index 58=1 - Inside tube diameter Index 59=1 - Tube wall thickness Index 60=1 - Tube thickness in BWG (Set Other index to 0) |
| Inside tube diameter             | RparmDataIn      | 9          | FLEN    | Real   |                                                                                                                              |
| Tube wall thickness              | RparmDataIn      | 11         | FLEN    | Real   |                                                                                                                              |
| Tube thickness in BWG            | IparmDataIn      | 3          |         | INT    | Allowed range is 9 <= iBWG <= 18.                                                                                            |
| Tube layout pattern              | IparmDataIn      | 9          |         | INT    | 0 - inline (default) 1 - staggered                                                                                           |
| Tube length                      | RparmDataIn      | 5          | LENG    | Real   |                                                                                                                              |
| Nominal Pipe Size                | RparmDataIn      | 12         | FLEN    | Real   |                                                                                                                              |
| Pipe Schedule                    | IparmDataIn      | 4          |         | INT    |                                                                                                                              |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                  | Attribute Name                            | Inde x                                    | Units                                     | Type                                      | Description                                                                 |
|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-----------------------------------------------------------------------------|
| Tube transverse pitch                     | RparmDataIn                               | 13                                        | FLEN                                      | Real                                      |                                                                             |
| Tube longitudinal pitch                   | RparmDataIn                               | 14                                        | FLEN                                      | Real                                      |                                                                             |
| ACE Tube side Nozzles Data, Class = UaUOP | ACE Tube side Nozzles Data, Class = UaUOP | ACE Tube side Nozzles Data, Class = UaUOP | ACE Tube side Nozzles Data, Class = UaUOP | ACE Tube side Nozzles Data, Class = UaUOP | ACE Tube side Nozzles Data, Class = UaUOP                                   |
| Nozzles present                           | IparmDataIn                               | 23                                        |                                           | INT                                       | 0 - no nozzles 1 - nozzles are present (default)                            |
| Number of tube inlet nozzles              | IparmDataIn                               | 24                                        |                                           | INT                                       |                                                                             |
| Number of tube outlet nozzles             | IparmDataIn                               | 25                                        |                                           | INT                                       |                                                                             |
| Tubeside nozzle inlet inside diameter     | RparmDataIn                               | 52                                        | FLEN                                      | Real                                      |                                                                             |
| Tubeside nozzle outlet inside diameter    | RparmDataIn                               | 53                                        | FLEN                                      | Real                                      |                                                                             |
| ACE Fins Options, Class = UaUOP           | ACE Fins Options, Class = UaUOP           | ACE Fins Options, Class = UaUOP           | ACE Fins Options, Class = UaUOP           | ACE Fins Options, Class = UaUOP           | ACE Fins Options, Class = UaUOP                                             |
| Fin Option                                | IparmDataIn                               | 33, 34                                    |                                           | INT                                       | Index 33 = 1 - Fin Present Index 34 = 1 - No Fin (Default) (Set other index |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                                                   | Attribute Name              | Inde x                      | Units                       | Type                        | Description                 |
|----------------------------------------------------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
|                                                                            |                             |                             |                             |                             | to 0)                       |
| Number of fins per unit length                                             | RparmDataIn                 | 21                          | FLEN                        | Real                        |                             |
| Fin thickness                                                              | RparmDataIn                 | 29                          | FLEN                        | Real                        |                             |
| Fin height                                                                 | RparmDataIn                 | 30                          | FLEN                        | Real                        |                             |
| Fin area per unit of length of the tube                                    | RparmDataIn                 | 31                          | LENG                        | Real                        |                             |
| Fin heat transfer efficiency                                               | RparmDataIn                 | 32                          | PCT                         | Real                        |                             |
| Fin bond resistance between the exchanger fins and the tube outer diameter | RparmDataIn                 | 34                          | FOUL                        | Real                        |                             |
| ACE Fan Data, Class = UaUOP                                                | ACE Fan Data, Class = UaUOP | ACE Fan Data, Class = UaUOP | ACE Fan Data, Class = UaUOP | ACE Fan Data, Class = UaUOP | ACE Fan Data, Class = UaUOP |
| Draft type                                                                 | IparmDataIn                 | 21                          |                             | INT                         | 0 - forced 1 - induced      |
| Number of fans per bay                                                     | IparmDataIn                 | 22                          |                             | INT                         |                             |
| Fan diameter                                                               | RparmDataIn                 | 49                          | LENG                        | Real                        |                             |
| Combined fan and motor efficiency                                          | RparmDataIn                 | 50                          | PCT                         | Real                        |                             |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                  | Attribute Name                       | Inde x                               | Units                                | Type                                 | Description                          |
|-------------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|
| Fan power                                 | RparmDataIn                          | 51                                   | WORK                                 | Real                                 |                                      |
| ACE Material Data, Class = UaUOP          | ACE Material Data, Class = UaUOP     | ACE Material Data, Class = UaUOP     | ACE Material Data, Class = UaUOP     | ACE Material Data, Class = UaUOP     | ACE Material Data, Class = UaUOP     |
| Tube material code                        | IparmDataIn                          | 13                                   |                                      | INT                                  |                                      |
| Tube material name                        | IuTextData                           | 0                                    |                                      | Char                                 | 12 char max                          |
| Tube material thermal conductivity        | RparmDataIn                          | 15                                   | COND                                 | Real                                 |                                      |
| Fin material code                         | IparmDataIn                          | 17                                   |                                      | INT                                  |                                      |
| Fin material name                         | IuTextData                           | 1                                    |                                      | Char                                 | 12 char max                          |
| Fin material thermal conductivity         | RparmDataIn                          | 33                                   | COND                                 | Real                                 |                                      |
| ACE Film Coefficients, Class = UaUOP      | ACE Film Coefficients, Class = UaUOP | ACE Film Coefficients, Class = UaUOP | ACE Film Coefficients, Class = UaUOP | ACE Film Coefficients, Class = UaUOP | ACE Film Coefficients, Class = UaUOP |
| Overall U-value estimate per unit of area | RparmDataIn                          | 3                                    | HTCO                                 | Real                                 |                                      |
| Overall U-value scaling factor            | RparmDataIn                          | 4                                    |                                      | Real                                 |                                      |
| Tube fouling resistance                   | RparmDataIn                          | 16                                   | FOUL                                 | Real                                 |                                      |
| Tube fouling layer thickness              | RparmDataIn                          | 17                                   | FLEN                                 | Real                                 |                                      |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                 | Attribute Name                           | Inde x                                   | Units                                    | Type                                     | Description                                                                                           |
|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Tube film coefficient                    | RparmDataIn                              | 18                                       | HTCO                                     | Real                                     |                                                                                                       |
| Tube film coefficient scaling factor     | RparmDataIn                              | 19                                       |                                          | Real                                     |                                                                                                       |
| Airside fouling resistance               | RparmDataIn                              | 39                                       | FOUL                                     | Real                                     |                                                                                                       |
| Airside fouling layer thickness          | RparmDataIn                              | 40                                       | FLEN                                     | Real                                     |                                                                                                       |
| Airside film coefficient                 | RparmDataIn                              | 41                                       | HTCO                                     | Real                                     |                                                                                                       |
| Airside film coefficient scaling factor  | RparmDataIn                              | 42                                       |                                          | Real                                     |                                                                                                       |
| ACE Pressure Drop Options, Class = UaUOP | ACE Pressure Drop Options, Class = UaUOP | ACE Pressure Drop Options, Class = UaUOP | ACE Pressure Drop Options, Class = UaUOP | ACE Pressure Drop Options, Class = UaUOP | ACE Pressure Drop Options, Class = UaUOP                                                              |
| Tube Side pressure drop option           | IparmDataIn                              | 65                                       |                                          | INT                                      | 1 - Pressure drop scaling factor (Default) 2 - Pressure drop per bundle 3 - Pressure drop per service |
| Tube side Pressure drop per bundle       | RparmDataIn                              | 20                                       | PDIF                                     | Real                                     |                                                                                                       |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                               | Attribute Name                    | Inde x                            | Units                             | Type                              | Description                                                                                                                                                 |
|----------------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tube side Pressure drop per service    | RparmDataIn                       | 23                                | PDIF                              | Real                              |                                                                                                                                                             |
| Tube side pressure drop scaling factor | RparmDataIn                       | 28                                |                                   | Real                              |                                                                                                                                                             |
| Air side pressure drop option          | IparmDataIn                       | 64                                |                                   | INT                               | 0 - Air side pressure drop per bundle 1 - Air side pressure drop scaling factor (Default)                                                                   |
| Air side pressure drop per bundle      | RparmDataIn                       | 43                                | PDIF                              | Real                              |                                                                                                                                                             |
| Air side pressure drop scaling factor  | RparmDataIn                       | 46                                |                                   | Real                              |                                                                                                                                                             |
| ACE Specifications, Class = UaUOP      | ACE Specifications, Class = UaUOP | ACE Specifications, Class = UaUOP | ACE Specifications, Class = UaUOP | ACE Specifications, Class = UaUOP | ACE Specifications, Class = UaUOP                                                                                                                           |
| Specification type                     | IparmDataIn                       | 26                                |                                   | INT                               | 0 - Tube side product temperature 1 - Air side product temperature 2 - Tube side product liquid fraction 3 - Overall duty 4 - HOCI (hot outlet - cold inlet |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                                   | Attribute Name   |   Inde x | Units   | Type   | Description                                                                                                                 |
|------------------------------------------------------------|------------------|----------|---------|--------|-----------------------------------------------------------------------------------------------------------------------------|
|                                                            |                  |          |         |        | approach) 5 - Hot side temperature drop 6 - HICO (hot inlet - cold outlet approach) 7 - Cold side temperature rise 8 - None |
| Tubeside outlet temperature specification                  | RparmDataIn      |       54 | TEMP    | Real   |                                                                                                                             |
| Airside outlet temperature specification                   | RparmDataIn      |       55 | TEMP    | Real   |                                                                                                                             |
| Overall duty specification                                 | RparmDataIn      |       57 | DUTY    | Real   |                                                                                                                             |
| Hot outlet - cold inlet temperature approach specification | RparmDataIn      |       58 | TDIF    | Real   |                                                                                                                             |
| Cold side temperature rise specification                   | RparmDataIn      |       59 | TDIF    | Real   |                                                                                                                             |
| Hot side temperature drop specification                    | RparmDataIn      |       60 | TDIF    | Real   |                                                                                                                             |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                                   | Attribute Name   |   Inde x | Units   | Type   | Description                                                                                            |
|------------------------------------------------------------|------------------|----------|---------|--------|--------------------------------------------------------------------------------------------------------|
| Hot inlet - cold outlet temperature approach specification | RparmDataIn      |       61 | TDIF    | Real   |                                                                                                        |
| Tube side Liquid Fraction Specification                    | RparmDataIn      |       67 | None    | Real   |                                                                                                        |
| Air - process stream or utility stream                     | IparmDataIn      |       68 |         | INT    | 0 - air as a process stream 1 - air as a utility stream                                                |
| Specification for air as a utility stream                  | IparmDataIn      |       66 |         | INT    | 1 - Air Outlet Temperature 2 - Air Flowrate (Standard Conditions) 3 - Air Flowrate (Actual Conditions) |
| Air ambient pressure                                       | RparmDataIn      |       68 | PRES    | Real   |                                                                                                        |
| Air flow rate (Estimate)                                   | RparmDataIn      |       69 | GVRA    | Real   |                                                                                                        |
| Air flow rate specification at Standard conditions         | RparmDataIn      |       70 | GVRA    | Real   |                                                                                                        |
| Air flow rate                                              | RparmDataIn      |       71 | GVRA    | Real   |                                                                                                        |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                        | Attribute Name                        | Inde x                                | Units                                 | Type                                  | Description                                                                   |
|-------------------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|-------------------------------------------------------------------------------|
| specification at Actual conditions              |                                       |                                       |                                       |                                       |                                                                               |
| Air inlet temperature                           | RparmDataIn                           | 72                                    | TEMP                                  | Real                                  |                                                                               |
| Air flow rate basis for air as a utility stream | IparmDataIn                           | 67                                    |                                       | INT                                   | 1 - Mole basis 2 - Mass basis 3 - Vapor volume basis                          |
| Cp method for air as a utility stream           | IparmDataIn                           | 69                                    |                                       | INT                                   | 0 - Ideal thermo method 1 - Compatible with Simple HX Air ver 8.2 and earlier |
| ACE Design Constraints, Class = UaUOP           | ACE Design Constraints, Class = UaUOP | ACE Design Constraints, Class = UaUOP | ACE Design Constraints, Class = UaUOP | ACE Design Constraints, Class = UaUOP | ACE Design Constraints, Class = UaUOP                                         |
| Minimum tube passes per bundle                  | IparmDataIn                           | 7                                     |                                       | INT                                   |                                                                               |
| Maximum tube passes per bundle                  | IparmDataIn                           | 8                                     |                                       | INT                                   |                                                                               |
| Minimum number of tube rows per bundle          | IparmDataIn                           | 11                                    |                                       | INT                                   |                                                                               |
| Maximum number of tube rows per bundle          | IparmDataIn                           | 12                                    |                                       | INT                                   |                                                                               |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                              | Attribute Name   |   Inde x | Units   | Type   | Description   |
|---------------------------------------|------------------|----------|---------|--------|---------------|
| Minimum bays in parallel              | IparmDataIn      |       19 |         | INT    |               |
| Maximum bays in parallel              | IparmDataIn      |       20 |         | INT    |               |
| Minimum area per bundle               | RparmDataIn      |        1 | AREA    | Real   |               |
| Maximum area per bundle               | RparmDataIn      |        2 | AREA    | Real   |               |
| Minimum tube length                   | RparmDataIn      |        6 | LENG    | Real   |               |
| Maximum tube length                   | RparmDataIn      |        7 | LENG    | Real   |               |
| Tube length increment                 | RparmDataIn      |        8 | LENG    | Real   |               |
| Minimum tube pressure drop per bundle | RparmDataIn      |       24 | PDIF    | Real   |               |
| Maximum tube pressure drop per bundle | RparmDataIn      |       25 | PDIF    | Real   |               |
| Minimum tube side velocity            | RparmDataIn      |       26 | VELO    | Real   |               |
| Maximum tube side velocity            | RparmDataIn      |       27 | VELO    | Real   |               |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                 | Attribute Name                   | Inde x                           | Units                            | Type                             | Description                                                                          |
|------------------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|--------------------------------------------------------------------------------------|
| Minimum bundle width                     | RparmDataIn                      | 36                               | LENG                             | Real                             |                                                                                      |
| Maximum bundle width                     | RparmDataIn                      | 37                               | LENG                             | Real                             |                                                                                      |
| Minimum airside pressure drop per bundle | RparmDataIn                      | 44                               | PDIF                             | Real                             |                                                                                      |
| Maximum airside pressure drop per bundle | RparmDataIn                      | 45                               | PDIF                             | Real                             |                                                                                      |
| Minimum air side face velocity           | RparmDataIn                      | 47                               | VELO                             | Real                             |                                                                                      |
| Maximum air side face velocity           | RparmDataIn                      | 48                               | VELO                             | Real                             |                                                                                      |
| ACE Print Options, Class = UaUOP         | ACE Print Options, Class = UaUOP | ACE Print Options, Class = UaUOP | ACE Print Options, Class = UaUOP | ACE Print Options, Class = UaUOP | ACE Print Options, Class = UaUOP                                                     |
| Standard TEMA datasheet printout         | IparmDataIn                      | 29                               |                                  | INT                              | 0 - No TEMA datasheet in output report 1 - TEMA datasheet in output report (default) |
| Extended TEMA datasheet printout         | IparmDataIn                      | 30                               |                                  | INT                              | 0 - No extended TEMA datasheet in output report 1 - Extended                         |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                                                       | Attribute Name                    | Inde x                            | Units                             | Type                              | Description                                                                                |
|--------------------------------------------------------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|--------------------------------------------------------------------------------------------|
|                                                                                |                                   |                                   |                                   |                                   | TEMA datasheet in output report (default)                                                  |
| Zones analysis report                                                          | IparmDataIn                       | 31                                |                                   | INT                               | 0 - Zones printout is suppressed 1 - Zones printout is included in output report (default) |
| Provides iterative information (Design logic monitor)                          | IparmDataIn                       | 32                                |                                   | INT                               | 0 - No iterative printout (default) 1 - Iterative Print                                    |
| Number of pressure points for pressure- temperature grid generation to HTRI    | IparmDataIn                       | 74                                |                                   | INT                               |                                                                                            |
| Number of temperature points for pressure- temperature grid generation to HTRI | IparmDataIn                       | 75                                |                                   | INT                               |                                                                                            |
| ACE Calculated Data                                                            | ACE Calculated Data               | ACE Calculated Data               | ACE Calculated Data               | ACE Calculated Data               | ACE Calculated Data                                                                        |
| ACE Result Summary, Class = UaUOP                                              | ACE Result Summary, Class = UaUOP | ACE Result Summary, Class = UaUOP | ACE Result Summary, Class = UaUOP | ACE Result Summary, Class = UaUOP | ACE Result Summary, Class = UaUOP                                                          |
| Total Duty                                                                     | RparmDataCalc                     | 100                               | DUTY                              | Real                              |                                                                                            |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                               | Attribute Name   |   Inde x | Units   | Type   | Description   |
|----------------------------------------|------------------|----------|---------|--------|---------------|
| Actual U-Value (or) Dirty U-Value      | RparmDataCalc    |      101 | HTCO    | Real   |               |
| Clean U-Value                          | RparmDataCalc    |      102 | HTCO    | Real   |               |
| LMTD                                   | RparmDataCalc    |      106 | TDIF    | Real   |               |
| Actual Area                            | RparmDataCalc    |      440 | AREA    | Real   |               |
| Shell side Fouling Resistance Required | RparmDataCalc    |      115 | FOUL    | Real   |               |
| Tube side Fouling Resistance Required  | RparmDataCalc    |      116 | FOUL    | Real   |               |
| Required Overall-U                     | RparmDataCalc    |      190 | HTCO    | Real   |               |
| Required Area                          | RparmDataCalc    |      191 | AREA    | Real   |               |
| Tube side Outlet Temperature           | RparmDataCalc    |      196 | TEMP    | Real   |               |
| Air side Outlet Temperature            | RparmDataCalc    |      197 | TEMP    | Real   |               |
| Tube Length                            | RparmDataCalc    |      441 | LENG    | Real   |               |
| Tube Thickness                         | RparmDataCalc    |      442 | FLEN    | Real   |               |
| Tube Thermal Conductivity              | RparmDataCalc    |      450 |         | Real   |               |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                               | Attribute Name   |   Inde x | Units   | Type   | Description   |
|----------------------------------------|------------------|----------|---------|--------|---------------|
| Fin Thickness                          | RparmDataCalc    |      443 | FLEN    | Real   |               |
| Fin Efficiency                         | RparmDataCalc    |      444 |         | Real   |               |
| Bundle Width                           | RparmDataCalc    |      445 | LENG    | Real   |               |
| Fan Diameter                           | RparmDataCalc    |      446 | LENG    | Real   |               |
| Fan Power                              | RparmDataCalc    |      447 | WORK    | Real   |               |
| Fan Efficiency                         | RparmDataCalc    |      451 |         | Real   |               |
| Fin Outside Diameter                   | RparmDataCalc    |      192 | FLEN    | Real   |               |
| Fin Root Outside Diameter              | RparmDataCalc    |      160 |         | Real   |               |
| Outside to Inside Area ratio           | RparmDataCalc    |      161 |         | Real   |               |
| Tube Inlet Nozzle Outside Diameter     | RparmDataCalc    |      448 | FLEN    | Real   |               |
| Tube Outlet Nozzle Diameter            | RparmDataCalc    |      449 | FLEN    | Real   |               |
| Air side Inlet Nozzle Inside Diameter  | RparmDataCalc    |      119 | FLEN    | Real   |               |
| Air side Outlet Nozzle Inside Diameter | RparmDataCalc    |      120 | FLEN    | Real   |               |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                              | Attribute Name                      | Inde x                              | Units                               | Type                                | Description                                                                                                |
|---------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|------------------------------------------------------------------------------------------------------------|
| Air side pressure drop                | RparmDataCalc                       | 109                                 | PDIF                                | Real                                |                                                                                                            |
| Air side total pressure drop          | RparmDataCalc                       | 143                                 | PDIF                                | Real                                | Same as Air side pressure drop as there are no nozzles on air side                                         |
| Tube side Pressure drop in the Bundle | RparmDataCalc                       | 112                                 | PDIF                                | Real                                |                                                                                                            |
| Tube side Inlet Nozzle Pressure drop  | RparmDataCalc                       | 110                                 | PDIF                                | Real                                |                                                                                                            |
| Tube side Outlet Nozzle Pressure drop | RparmDataCalc                       | 111                                 | PDIF                                | Real                                |                                                                                                            |
| Tube side total pressure drop         | RparmDataCalc                       | 144                                 | PDIF                                | Real                                | Tube side Pressure drop in the Bundle + Tube inlet nozzle pressure drop + Tube outlet nozzle pressure drop |
| ACE Flowrate details, Class = UaUOP   | ACE Flowrate details, Class = UaUOP | ACE Flowrate details, Class = UaUOP | ACE Flowrate details, Class = UaUOP | ACE Flowrate details, Class = UaUOP | ACE Flowrate details, Class = UaUOP                                                                        |
| Air density at standard conditions    | RparmDataCalc                       | 193                                 |                                     | Real                                |                                                                                                            |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                    | Attribute Name                              | Inde x                                      | Units                                       | Type                                        | Description                                 |
|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|
| Air density at standard conditions          | RparmDataCalc                               | 193                                         |                                             | Real                                        |                                             |
| Average Air Velocity                        | RparmDataCalc                               | 113                                         | VELO                                        | Real                                        |                                             |
| Average Tube Velocity                       | RparmDataCalc                               | 114                                         | VELO                                        | Real                                        |                                             |
| Tube Side Reynolds Number                   | RparmDataCalc                               | 155                                         |                                             | Real                                        |                                             |
| Air Side Reynolds Number                    | RparmDataCalc                               | 156                                         |                                             | Real                                        |                                             |
| Air Side Prandtl Number                     | RparmDataCalc                               | 162                                         |                                             | Real                                        |                                             |
| Tube Side Prandtl Number                    | RparmDataCalc                               | 163                                         |                                             | Real                                        |                                             |
| Air density at standard conditions          | RparmDataCalc                               | 193                                         |                                             | Real                                        |                                             |
| Air flow rate at standard conditions        | RparmDataCalc                               | 209                                         | GVRA                                        | Real                                        |                                             |
| Air flow rate at actual conditions          | RparmDataCalc                               | 210                                         | GVRA                                        | Real                                        |                                             |
| ACE Film Coefficient details, Class = UaUOP | ACE Film Coefficient details, Class = UaUOP | ACE Film Coefficient details, Class = UaUOP | ACE Film Coefficient details, Class = UaUOP | ACE Film Coefficient details, Class = UaUOP | ACE Film Coefficient details, Class = UaUOP |
| Air side Film                               | RparmDataCalc                               | 194                                         | HTCO                                        | Real                                        |                                             |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                               | Attribute Name   |   Inde x | Units   | Type   | Description   |
|----------------------------------------|------------------|----------|---------|--------|---------------|
| Coefficient                            |                  |          |         |        |               |
| Tube side Film Coefficient             | RparmDataCalc    |      195 | HTCO    | Real   |               |
| MTD                                    | RparmDataCalc    |      146 | TDIF    | Real   | LMTD*FTX      |
| LMTD Correction Factor (FT)            | RparmDataCalc    |      147 |         | Real   |               |
| LMTD Correction Factor (FTX)           | RparmDataCalc    |      121 |         | Real   |               |
| Air Side thermal resistance absolute   | RparmDataCalc    |      180 | FOUL    | Real   |               |
| Tube Side thermal resistance absolute  | RparmDataCalc    |      181 | FOUL    | Real   |               |
| Metal thermal resistance absolute      | RparmDataCalc    |      182 | FOUL    | Real   |               |
| Fouling thermal resistance absolute    | RparmDataCalc    |      183 | FOUL    | Real   |               |
| Adjusted thermal resistance absolute   | RparmDataCalc    |      184 | FOUL    | Real   |               |
| Air Side thermal resistance percentage | RparmDataCalc    |      185 |         | Real   |               |
| Tube Side thermal resistance           | RparmDataCalc    |      186 |         | Real   |               |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                   | Attribute Name                            | Inde x                                    | Units                                     | Type                                      | Description                                      |
|--------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|--------------------------------------------------|
| percentage                                 |                                           |                                           |                                           |                                           |                                                  |
| Metal Side thermal resistance percentage   | RparmDataCalc                             | 187                                       |                                           | Real                                      |                                                  |
| Fouling Side thermal resistance percentage | RparmDataCalc                             | 188                                       |                                           | Real                                      |                                                  |
| Adjusted thermal resistance percentage     | RparmDataCalc                             | 189                                       |                                           | Real                                      |                                                  |
| ACE Temperature Difference, Class = UaUOP  | ACE Temperature Difference, Class = UaUOP | ACE Temperature Difference, Class = UaUOP | ACE Temperature Difference, Class = UaUOP | ACE Temperature Difference, Class = UaUOP | ACE Temperature Difference, Class = UaUOP        |
| HOCI                                       | RparmDataCalc                             | 198                                       | TDIF                                      | Real                                      | Hot Outlet Temperature - Cold Inlet Temperature  |
| HICO                                       | RparmDataCalc                             | 199                                       | TDIF                                      | Real                                      | Hot Inlet Temperature - Cold Outlet Temperature  |
| HOCO                                       | RparmDataCalc                             | 200                                       | TDIF                                      | Real                                      | Hot Outlet Temperature - Cold Outlet Temperature |
| HIHO                                       | RparmDataCalc                             | 201                                       | TDIF                                      | Real                                      | Hot Inlet Temperature - Hot Outlet               |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                                 | Attribute Name                              | Inde x                                      | Units                                       | Type                                        | Description                                      |
|----------------------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|--------------------------------------------------|
|                                                          |                                             |                                             |                                             |                                             | Temperature                                      |
| COCI                                                     | RparmDataCalc                               | 202                                         | TDIF                                        | Real                                        | Cold Outlet Temperature - Cold Inlet Temperature |
| HICI                                                     | RparmDataCalc                               | 203                                         | TDIF                                        | Real                                        | Hot Inlet Temperature - Cold Inlet Temperature   |
| ACE Design variables monitor, Class = UaUOP              | ACE Design variables monitor, Class = UaUOP | ACE Design variables monitor, Class = UaUOP | ACE Design variables monitor, Class = UaUOP | ACE Design variables monitor, Class = UaUOP | ACE Design variables monitor, Class = UaUOP      |
| Dirty U-Value for Design Logic Monitor                   | RparmDataCalc                               | 132                                         | HTCO                                        | Real                                        |                                                  |
| Tube length for Design Logic Monitor                     | RparmDataCalc                               | 133                                         | LENG                                        | Real                                        |                                                  |
| Tube side Pressure drop for Design Logic Monitor         | RparmDataCalc                               | 134                                         | PDIF                                        | Real                                        |                                                  |
| Tube side Average Pressure drop for Design Logic Monitor | RparmDataCalc                               | 135                                         | PDIF                                        | Real                                        |                                                  |
| Air side Pressure drop for Design Logic Monitor          | RparmDataCalc                               | 136                                         | PDIF                                        | Real                                        |                                                  |

## Table B.5 Air-Cooled Heat Exchanger (ACE) Unit Operation

Read an attribute: ACEObject.GetAttribute(AttributeName, Index)

Write an attribute: ACEObject.PutAttribute(AttributeName, Index)

(Refer to Keyword Manual for more details on Property)

| Property                                                | Attribute Name   |   Inde x | Units   | Type   | Description   |
|---------------------------------------------------------|------------------|----------|---------|--------|---------------|
| Air side Average Pressure drop for Design Logic Monitor | RparmDataCalc    |      137 | PDIF    | Real   |               |
| Air side velocity for Design Logic Monitor              | RparmDataCalc    |      138 | VELO    | Real   |               |
| Air side Average Velocity for Design Logic Monitor      | RparmDataCalc    |      139 | VELO    | Real   |               |
| Tube side velocity for Design Logic Monitor             | RparmDataCalc    |      140 | VELO    | Real   |               |
| Tube side Average Velocity for Design Logic Monitor     | RparmDataCalc    |      141 | VELO    | Real   |               |
| Bundle Width for Design Logic Monitor                   | RparmDataCalc    |      142 | LENG    | Real   |               |
