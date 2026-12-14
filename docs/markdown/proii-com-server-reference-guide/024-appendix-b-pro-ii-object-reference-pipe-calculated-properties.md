# Appendix B: Pro II Object Reference: Pipe Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 246-249. Docling detected 5 table(s) in this section.

## Table B.12A Pipe Unit Operation Input Data

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property              | Attribute Name   | Index           | Units           | Type            | Description                      |
|-----------------------|------------------|-----------------|-----------------|-----------------|----------------------------------|
| Pipe Input Data       | Pipe Input Data  | Pipe Input Data | Pipe Input Data | Pipe Input Data | Pipe Input Data                  |
| Product StreamIDs     | ProductData      | 0 to N-1        |                 | Strm ID         | N=CurrentProduct s               |
| Product stream phases | ProductStoreData | 0 to N-1        |                 | Int             | 1-Vapor 2-Liquid 3-Solid 4-Mixed |

## Table B.12B Pipe Unit Operation Calculated Properties

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property                   | Attribute Name             | Index                      | Units                      | Type                       | Description                |
|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|
| Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties |
| Duty                       | HeatDutyCalc               |                            | DUTY                       | Real                       |                            |
| Pressure drop              |                            |                            |                            |                            |                            |
| - Line friction            | PresDropLineFric           |                            | PDIF                       | Real                       |                            |
| - Elevation                | PresDropElev               |                            | PDIF                       | Real                       |                            |
| - Acceleration             | PresDropAccel              |                            | PDIF                       | Real                       |                            |
| - Fitting                  | PresDropFitting            |                            | PDIF                       | Real                       |                            |

## Table B.12B Pipe Unit Operation Calculated Properties

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property                    | Attribute Name             | Index                      | Units                      | Type                       | Description                |
|-----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|
| Pipe Calculated Properties  | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties |
| - Total                     | PresDropTotalLine          |                            | PDIF                       | Real                       |                            |
| Maximum line fluid velocity | LineMaxVelocCalc           |                            | PDIF                       | Real                       |                            |
| Average fluid velocity      | UnitAvVelCalc              |                            | VELO                       | Real                       |                            |
| Inside diameter             | LineInsideDiamCalc         |                            | VELO                       | Real                       |                            |
| Line length                 | LineLengthCalc             |                            | FLEN                       | Real                       |                            |
| Fittings factor             | LineAverFricFact           |                            |                            | Real                       |                            |
| Average Reynold's Number    | LineAverReyNum             |                            |                            | Real                       |                            |
| Absolute roughness          | AbsLineRoughnessCal c      |                            |                            | Real                       |                            |
| Relative roughness          | RelLineRoughnessCalc       |                            |                            | Real                       |                            |
| Flow efficiency             | LineFlowEfficCalc          |                            |                            | Real                       |                            |
| Temperature                 | Temperature                | Temperature                | Temperature                | Temperature                | Temperature                |
| - Inlet                     | TempInlet                  |                            | TEMP                       | Real                       |                            |
| - Outlet                    | TempOutlet                 |                            | TEMP                       | Real                       |                            |
| Pressure                    | Pressure                   | Pressure                   | Pressure                   | Pressure                   | Pressure                   |
| - Inlet                     | PressInlet                 |                            | PRES                       | Real                       |                            |

## Table B.12B Pipe Unit Operation Calculated Properties

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property                              | Attribute Name             | Index                      | Units                      | Type                       | Description                |
|---------------------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|
| Pipe Calculated Properties            | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties | Pipe Calculated Properties |
| - Outlet                              | PressOutlet                |                            | PRES                       | Real                       |                            |
| Mole fraction liquid                  |                            |                            |                            |                            |                            |
| - Inlet                               | MolFracLiqInlet            |                            |                            | Real                       |                            |
| - Outlet                              | MolFracLiqOutlet           |                            |                            | Real                       |                            |
| Average Velocity                      |                            |                            |                            |                            |                            |
| - Inlet                               | VelocAvgInlet              |                            | VELO                       | Real                       |                            |
| - Outlet                              | UnitAvVelCalc              |                            | VELO                       | Real                       |                            |
| Slip density                          |                            |                            |                            |                            |                            |
| - Inlet                               | SlipDensInlet              |                            | LDEN                       | Real                       |                            |
| - Outlet                              | SlipDensOutlet             |                            | LDEN                       | Real                       |                            |
| Slip liquid holdup fraction (Vol/Vol) |                            |                            |                            |                            |                            |
| - Outlet                              | SlipLiqHoldupOutlet        |                            |                            | Real                       |                            |
| - Inlet                               | SlipLiqHoldupInlet         |                            |                            | Real                       |                            |
| Taitel-Dunkelr- Barnea flow regime    |                            |                            |                            |                            |                            |
| - Inlet                               | FlowRegimeInlet            |                            |                            | Int                        | 1 - Stratified             |

## Table B.12B Pipe Unit Operation Calculated Properties

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                                                                                     |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Pipe Calculated Properties                            | Pipe Calculated Properties                            | Pipe Calculated Properties                            | Pipe Calculated Properties                            | Pipe Calculated Properties                            | Pipe Calculated Properties                                                                                      |
| - Outlet                                              | FlowRegimeOutlet                                      |                                                       |                                                       | Int                                                   | Smooth 2 - Stratified Wavy 3 - InTermittent 4 - Disprs Bubble 5 - Annular 6 - Bubble 7 - Churn 8 - Single Phase |
| Combined Streams (Internal), Class = Pipe             | Combined Streams (Internal), Class = Pipe             | Combined Streams (Internal), Class = Pipe             | Combined Streams (Internal), Class = Pipe             | Combined Streams (Internal), Class = Pipe             | Combined Streams (Internal), Class = Pipe                                                                       |
| InTernal feed StreamID                                | MergedFeed                                            | 0                                                     |                                                       | Strm ID                                               | Use element 0                                                                                                   |
| InTernal product StreamID                             | MergedProduct                                         | 0                                                     |                                                       | Strm ID                                               | Use element 0                                                                                                   |
| Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream                                                           |
| Temperature                                           | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                                                                                 |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                                                                                 |
| Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                                                                                 |
| Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                                                                                 |
| Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                                                                                 |
