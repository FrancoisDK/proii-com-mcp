# Appendix B: Pro II Object Reference: ConReactor Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 358-361. Docling detected 3 table(s) in this section.

## Table B.19B Conversion Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                               | Attribute Name                         | Index                                  | Units                                  | Type                                   | Description                                                     |
|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|-----------------------------------------------------------------|
| ConReactor Calculated Properties       | ConReactor Calculated Properties       | ConReactor Calculated Properties       | ConReactor Calculated Properties       | ConReactor Calculated Properties       | ConReactor Calculated Properties                                |
| Thermal Conditions, Class = ConReactor | Thermal Conditions, Class = ConReactor | Thermal Conditions, Class = ConReactor | Thermal Conditions, Class = ConReactor | Thermal Conditions, Class = ConReactor | Thermal Conditions, Class = ConReactor                          |
| Inlet temperature                      | RxIntemp                               |                                        | TEM P                                  | Real                                   |                                                                 |
| Outlet temperature                     | OutTempCalc                            |                                        | TEM P                                  | Real                                   |                                                                 |
| Inlet pressure                         | RxInPres                               |                                        | PRES                                   | Real                                   |                                                                 |
| Outlet pressure                        | OutPresCalc                            |                                        | PRES                                   | Real                                   |                                                                 |
| Calculated pressure drop               | ReactorPresDropCalc                    |                                        | PDIF                                   | Real                                   |                                                                 |
| Duty                                   | AdiaDutyCalc                           |                                        | DUTY                                   | Real                                   |                                                                 |
| Total heat of reaction                 | HeatOfReaction                         |                                        | ENTH                                   | Real                                   |                                                                 |
| Negative component rate flag           | NegCompFlag                            |                                        |                                        | Int                                    | 0 - No negative components 1 - Negative component rate detected |
| Number of reactions                    | NumberOfReactions                      |                                        |                                        | Int                                    |                                                                 |
| Calculated conversions                 | CalcConversions                        | 0 to NR - 1                            |                                        | Real                                   | NR = NumberOfReaction s                                         |

## Table B.19B Conversion Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                                            | Attribute Name                           | Index                                    | Units                                    | Type                                     | Description                                             |
|---------------------------------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|---------------------------------------------------------|
| ConReactor Calculated Properties                                    | ConReactor Calculated Properties         | ConReactor Calculated Properties         | ConReactor Calculated Properties         | ConReactor Calculated Properties         | ConReactor Calculated Properties                        |
| Base component number                                               | BaseCompNumbers                          | 0 to NR - 1                              |                                          | Int                                      |                                                         |
| Base component name                                                 | BaseCompID                               | 0 to NR - 1                              | CID                                      | Char                                     |                                                         |
| Amount of base component reacted                                    | BaseCompRxnRates                         | 0 to NR - 1                              |                                          | Real                                     |                                                         |
| Conversion basis flag                                               | ConvBasisFlag                            |                                          |                                          |                                          | 1 - Feed based conversion 2 - Reaction based conversion |
| Reference Conditions, Class = ConReactor                            | Reference Conditions, Class = ConReactor | Reference Conditions, Class = ConReactor | Reference Conditions, Class = ConReactor | Reference Conditions, Class = ConReactor | Reference Conditions, Class = ConReactor                |
| Reference conditions temperature for heat of reaction calcultations | RefTemp                                  |                                          | TEM P                                    | Real                                     |                                                         |
| Reference conditions phase                                          | RefPhaseFlag                             |                                          |                                          | Int                                      | 1 - vapor 2 - liquid                                    |
| Feed reference conditions stream                                    | RefFeedISN                               |                                          | SID                                      | Char                                     |                                                         |
| Feed reference condition pressure                                   | RefFeedPres                              |                                          | PRES                                     | Real                                     |                                                         |

## Table B.19B Conversion Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                   | Attribute Name                     | Index                              | Units                              | Type                               | Description                        |
|--------------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|
| ConReactor Calculated Properties           | ConReactor Calculated Properties   | ConReactor Calculated Properties   | ConReactor Calculated Properties   | ConReactor Calculated Properties   | ConReactor Calculated Properties   |
| Feed reference condition enthalpy          | RefFeedEnthalpy                    |                                    | ENTH                               | Real                               |                                    |
| Product reference conditions stream        | RefProdISN                         |                                    | SID                                | Char                               |                                    |
| Product reference condition pressure       | RefProdPres                        |                                    | PRES                               | Real                               |                                    |
| Product reference condition enthalpy       | RefProdEnthalpy                    |                                    | ENTH                               | Real                               |                                    |
| Base component for heat of reaction        | HeatOfRxnBaseComp                  | 0 to NR - 1                        |                                    | Int                                | NR = NumberOfReaction s            |
| Reference temperature for heat of reaction | HeatOfRxnRefTemp                   | 0 to NR - 1                        |                                    | Real                               |                                    |
| Merged Streams, Class = ConReactor         | Merged Streams, Class = ConReactor | Merged Streams, Class = ConReactor | Merged Streams, Class = ConReactor | Merged Streams, Class = ConReactor | Merged Streams, Class = ConReactor |
| Internal stream containing feed conditions | MergedFeed                         |                                    | SID                                | Char                               |                                    |
| Feed stream enthalpy                       | FeedEnthalpy                       |                                    | ENTH                               | Real                               |                                    |

## Table B.19B Conversion Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## ConReactor Calculated Properties

Internal stream containing product conditions

Product stream enthalpy MergedProduct SID Char

ProdEnthalpy ENTH Real

## Combined Stream Properties (Internal), Class = Stream

- e

Temperatur Temperature

Pressure Pressure TEM P

Real

PRES Real

Enthalpy TotalMolarEnthalpy ENTH Real

Entropy TotalMolarEntropy ENTR Real

Cp VaporMolarCp CP Real

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1
