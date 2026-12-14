# Appendix B: Pro II Object Reference: Expander Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 240-241. Docling detected 3 table(s) in this section.

## Table B.11A Expander Unit Operation Input Data

Read an attribute: ExpanderObject.GetAttribute(AttributeName, Index)

Write an attribute: ExpanderObject.PutAttribute(AttributeName, Index)

| Property                   | Attribute Name             | Index                      | Units                      | Type                       | Description                      |
|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------------|
| Products, Class = Expander | Products, Class = Expander | Products, Class = Expander | Products, Class = Expander | Products, Class = Expander | Products, Class = Expander       |
| Number of products         | CurrentProducts            |                            |                            | Int                        |                                  |
| Product StreamIDs          | ProductData                | 0 to N- 1                  |                            | Strm ID                    | N=CurrentProducts                |
| Product stream phases      | ProductStoreData           | 0 to N- 1                  |                            | Int                        | 1-Vapor 2-Liquid 3-Solid 4-Mixed |

## Table B.11B Expander Unit Operation Calculated Properties

Read an attribute: ExpanderObject.GetAttribute(AttributeName, Index)

Write an attribute: ExpanderObject.PutAttribute(AttributeName, Index)

| Property                              | Attribute Name                        | Index                                 | Units                                 | Type                                  | Description                           |
|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|
| Expander Calculated Properties        | Expander Calculated Properties        | Expander Calculated Properties        | Expander Calculated Properties        | Expander Calculated Properties        | Expander Calculated Properties        |
| Expander Conditions, Class = Expander | Expander Conditions, Class = Expander | Expander Conditions, Class = Expander | Expander Conditions, Class = Expander | Expander Conditions, Class = Expander | Expander Conditions, Class = Expander |
| Temperature                           | TempOutletCalc                        |                                       | TEMP                                  | Real                                  |                                       |
| Pressure                              | PressOutCalc                          |                                       | PRES                                  | Real                                  |                                       |
| Pressure drop                         | PressDropCalc                         |                                       | PDIF                                  | Real                                  |                                       |
| Pressure ratio                        | PressRatioCalc                        |                                       |                                       | Real                                  |                                       |
| Actual volumetric flowrate at inlet   | VolFlowVapInlet                       |                                       | GVRA                                  | Real                                  |                                       |

| Adiabatic efficiency                                  | EffAdiaCalc                                           |                                                       | FRAC                                                  | Real                                                  |                                                       |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| Head                                                  | HeadCalc                                              |                                                       | LENG                                                  | Real                                                  |                                                       |
| Work - Theoretical                                    | WorkTheoCalc                                          |                                                       | WORK                                                  | Real                                                  |                                                       |
| Work - Actual                                         | WorkActualCalc                                        |                                                       | WORK                                                  | Real                                                  |                                                       |
| Compressibility Factor - Inlet                        | CompressFactIn                                        |                                                       |                                                       | Real                                                  |                                                       |
| Compressibility Factor - Outlet                       | CompressFactOut                                       |                                                       |                                                       | Real                                                  |                                                       |
| Isentropic/Polytropic exponent                        | IsenPolyExp                                           |                                                       |                                                       | Real                                                  |                                                       |
| Combined Streams (InTernal), Class = Expander         | Combined Streams (InTernal), Class = Expander         | Combined Streams (InTernal), Class = Expander         | Combined Streams (InTernal), Class = Expander         | Combined Streams (InTernal), Class = Expander         | Combined Streams (InTernal), Class = Expander         |
| InTernal feed StreamID                                | MergedFeed                                            | 0                                                     |                                                       | Strm ID                                               | Use element 0                                         |
| InTernal product StreamID                             | MergedProduct                                         | 0                                                     |                                                       | Strm ID                                               | Use element 0                                         |
| Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream |
| e Temperatur                                          | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |
| Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                       |
| Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                       |
| Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                       |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1
