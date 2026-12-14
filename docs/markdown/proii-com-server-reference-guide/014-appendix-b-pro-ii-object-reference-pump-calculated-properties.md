# Appendix B: Pro II Object Reference: Pump Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 221-222. Docling detected 2 table(s) in this section.

## Table B.6 Pump Unit Operation

Read an attribute: PumpObject.GetAttribute(AttributeName, Index)

Write an attribute: PumpObject.PutAttribute(AttributeName, Index)

| Property                        | Attribute Name                | Index                         | Units                         | Type                          | Description                      |
|---------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|----------------------------------|
| Pump Input Data                 | Pump Input Data               | Pump Input Data               | Pump Input Data               | Pump Input Data               | Pump Input Data                  |
| Products, Class = Pump          | Products, Class = Pump        | Products, Class = Pump        | Products, Class = Pump        | Products, Class = Pump        | Products, Class = Pump           |
| Number of products              | CurrentProducts               |                               |                               | Int                           |                                  |
| Product StreamIDs               | ProductData                   | 0 to N- 1                     |                               | Strm ID                       | N=CurrentProducts                |
| Product stream phases           | ProductStoreData              | 0 to N- 1                     |                               | Int                           | 1-Vapor 2-Liquid 3-Solid 4-Mixed |
| Pump Calculated Properties      | Pump Calculated Properties    | Pump Calculated Properties    | Pump Calculated Properties    | Pump Calculated Properties    | Pump Calculated Properties       |
| Pump Conditions, Class = Pump   | Pump Conditions, Class = Pump | Pump Conditions, Class = Pump | Pump Conditions, Class = Pump | Pump Conditions, Class = Pump | Pump Conditions, Class = Pump    |
| Temperature                     | TempCalc                      |                               | TEMP                          | Real                          |                                  |
| Pressure                        | PressCalc                     |                               | PRES                          | Real                          |                                  |
| Duty                            | DutyCalc                      |                               | DUTY                          | Real                          |                                  |
| Pressure gain                   | PressGainCalc                 |                               | PDIF                          | Real                          |                                  |
| Pressure ratio                  | PressRatioCalc                |                               |                               | Real                          |                                  |
| Work                            | WorkCalc                      |                               | WORK                          | Real                          |                                  |
| Head                            | HeadCalc                      |                               | LENG                          | Real                          |                                  |
| Efficiency                      | EffCalc                       |                               | FRAC                          | Real                          | Percent efficiency%.             |
| Total inlet volumetric flowrate | FlowInletCalc                 |                               | LVRA                          | Real                          |                                  |

## Table B.6 Pump Unit Operation

Read an attribute: PumpObject.GetAttribute(AttributeName, Index)

Write an attribute: PumpObject.PutAttribute(AttributeName, Index)

| Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                           |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| Pump Input Data                                       | Pump Input Data                                       | Pump Input Data                                       | Pump Input Data                                       | Pump Input Data                                       | Pump Input Data                                       |
| Total outlet volumetric flowrate                      | FlowOutletCalc                                        |                                                       | LVRA                                                  | Real                                                  |                                                       |
| Combined Streams (InTernal), Class = Pump             | Combined Streams (InTernal), Class = Pump             | Combined Streams (InTernal), Class = Pump             | Combined Streams (InTernal), Class = Pump             | Combined Streams (InTernal), Class = Pump             | Combined Streams (InTernal), Class = Pump             |
| InTernal feed StreamID                                | MergedFeed                                            | 0                                                     |                                                       | STreamI D                                             | Use element 0                                         |
| InTernal product StreamID                             | MergedProduct                                         | 0                                                     |                                                       | STreamI D                                             | Use element 0                                         |
| Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream |
| Temperature                                           | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |
| Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                       |
| Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                       |
| Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                       |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1
