# Appendix B: Pro II Object Reference: PFR Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 348-352. Docling detected 6 table(s) in this section.

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                             | Attribute Name   | Index          | Units          | Type           | Description                             |
|--------------------------------------|------------------|----------------|----------------|----------------|-----------------------------------------|
| PFR Input Data                       | PFR Input Data   | PFR Input Data | PFR Input Data | PFR Input Data | PFR Input Data                          |
| Kinetic procedure InT parameter data | ProcIntVars      | 0 to NP - 1    |                | Int            | NP = number of parameters (Default = 9) |

## Table B.18B Plug Flow Reactor(PFR) Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                         | Attribute Name                   | Index                            | Units                            | Type                             | Description                      |
|----------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|
| PFR Calculated Properties        | PFR Calculated Properties        | PFR Calculated Properties        | PFR Calculated Properties        | PFR Calculated Properties        | PFR Calculated Properties        |
| Thermal Conditions, Class = Plug | Thermal Conditions, Class = Plug | Thermal Conditions, Class = Plug | Thermal Conditions, Class = Plug | Thermal Conditions, Class = Plug | Thermal Conditions, Class = Plug |
| Inlet temperature                | FeedTemp                         |                                  | TEMP                             | Real                             |                                  |
| Outlet temperature               | TempCalc                         |                                  | TEMP                             | Real                             |                                  |
| Inlet pressure                   | FeedPress                        |                                  | PRES                             | Real                             |                                  |
| Temperature profile data         | TempProfile                      | 0 to NP - 1                      | TEMP                             | Real                             | NP = TempProfPoInts              |
| Temperature profile locations    | TempProfLocs                     | 0 to NP - 1                      | FLEN                             | Real                             | NP = TempProfPoInts              |

## Table B.18B Plug Flow Reactor(PFR) Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                              | Attribute Name            | Index                     | Units                     | Type                      | Description               |
|---------------------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|
| PFR Calculated Properties             | PFR Calculated Properties | PFR Calculated Properties | PFR Calculated Properties | PFR Calculated Properties | PFR Calculated Properties |
| Outlet pressure                       | PresCalc                  |                           | PDIF                      | Real                      |                           |
| Outlet pressure                       | ProdPres                  |                           | PRES                      | Real                      |                           |
| Calculated pressure drop              | PresDropCalc              |                           | PDIF                      | Real                      |                           |
| Pressure profile data                 | PresProfile               | 0 to NP - 1               | PRES                      | Real                      | NP = PresProfPoInts       |
| Pressure profile locations            | PresProfLocs              | 0 to NP - 1               | FLEN                      | Real                      | NP = PresProfPoInts       |
| Duty                                  | DutyCalc                  |                           | DUTY                      | Real                      |                           |
| Calculated reactor volume             | ReacVolume                |                           | LIQV                      | Real                      |                           |
| Total heat of reaction                | TotalHOR                  |                           | ENER                      | Real                      |                           |
| Individual reactions heat of reaction | HeatsOfRxn                | 0 to NR - 1               | ENTH                      | Real                      | NR = number of reactions  |
| Base component name                   | BaseCompNumbers           | 0 to NR - 1               |                           | Comp ID                   | NR = number of reactions  |
| Individual component reaction rates   | ReactionRates             | 0 to NC - 1               | MRAT                      | Real                      | NC = number of components |
| Calculated activation energy          | ActualActEnergy           | 0 to NR - 1               | ENER                      | Real                      | NR = number of reactions  |

## Table B.18B Plug Flow Reactor(PFR) Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                                           | Attribute Name                     | Index                              | Units                              | Type                               | Description                        |
|--------------------------------------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|
| PFR Calculated Properties                                          | PFR Calculated Properties          | PFR Calculated Properties          | PFR Calculated Properties          | PFR Calculated Properties          | PFR Calculated Properties          |
| Calculated (-E/RT) terms                                           | ERTs                               | 0 to NR - 1                        |                                    | Real                               | NR = number of reactions           |
| Feed component rates                                               | FeedCompRates                      | 0 to NC - 1                        | MRAT                               | Real                               | NC = number of components          |
| Product component rates                                            | ProdCompRates                      | 0 to NC - 1                        | MRAT                               | Real                               | NC = number of components          |
| Fractional conversion                                              | FracConversions                    | 0 to NR - 1                        |                                    | Real                               | NR = number of reactions           |
| Maximum velocity                                                   | VmaxCalc                           |                                    | VELO                               | Real                               |                                    |
| Residence time                                                     | ResidenceTime                      |                                    | TIME                               | Real                               |                                    |
| Heat transfer coefficient                                          | HTCCalc                            |                                    | HTCO                               | Real                               |                                    |
| Array for storing prInt results                                    | PrIntResults                       | 0 to 69                            |                                    | Real                               |                                    |
| Reference Conditions, Class = Plug                                 | Reference Conditions, Class = Plug | Reference Conditions, Class = Plug | Reference Conditions, Class = Plug | Reference Conditions, Class = Plug | Reference Conditions, Class = Plug |
| Reference conditions temperature for heat of reaction calculations | RefTempHOR                         |                                    | TEMP                               | Real                               |                                    |
| Reference conditions phase                                         | RefPhaseFlag                       |                                    |                                    | Int                                | 1 - vapor 2 - liquid               |

## Table B.18B Plug Flow Reactor(PFR) Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                                             | Attribute Name               | Index                        | Units                        | Type                         | Description                  |
|----------------------------------------------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|
| PFR Calculated Properties                                            | PFR Calculated Properties    | PFR Calculated Properties    | PFR Calculated Properties    | PFR Calculated Properties    | PFR Calculated Properties    |
| Feed reference conditions stream                                     | RxFeedRefISN                 |                              | SID                          | Char                         |                              |
| Product reference conditions stream                                  | RxProdRefISN                 |                              | SID                          | Char                         |                              |
| Reference temperature for enthalpy calculations                      | RefTemp                      |                              | TEMP                         | Real                         |                              |
| Individual reaction reference temperatures for enthalpy calculations | HeatOfRxnRefTemp             | 0 to NR - 1                  | TEMP                         | Real                         | NR = number of reactions     |
| Base component for heat of reaction                                  | HeatOfRxnBaseComp            | 0 to NR - 1                  |                              | Comp ID                      | NR = number of reactions     |
| Merged Streams, Class = Plug                                         | Merged Streams, Class = Plug | Merged Streams, Class = Plug | Merged Streams, Class = Plug | Merged Streams, Class = Plug | Merged Streams, Class = Plug |
| Internal stream containing feed conditions                           | MergedFeed                   |                              | SID                          | Char                         |                              |
| Feed stream enthalpy                                                 | FeedEnthalpy                 |                              | DUTY                         | Real                         |                              |
| Internal stream containing product conditions                        | MergedProduct                |                              | SID                          | Char                         |                              |

## Table B.18B Plug Flow Reactor(PFR) Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                              | Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                           |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| PFR Calculated Properties                             | PFR Calculated Properties                             | PFR Calculated Properties                             | PFR Calculated Properties                             | PFR Calculated Properties                             | PFR Calculated Properties                             | PFR Calculated Properties                             |
| Product stream enthalpy                               | Product stream enthalpy                               | ProdEnthalpy                                          |                                                       | DUTY                                                  | Real                                                  |                                                       |
| Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream |
| e                                                     | Temperatur                                            | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |
|                                                       | Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |
|                                                       | Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                       |
|                                                       | Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                       |
|                                                       | Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                       |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1
