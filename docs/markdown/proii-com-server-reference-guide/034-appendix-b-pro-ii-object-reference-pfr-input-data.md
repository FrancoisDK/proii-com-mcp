# Appendix B: Pro II Object Reference: PFR Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 337-347. Docling detected 10 table(s) in this section.

## Table B.17B LNG Heat Exchanger Output Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

Property Attribute Name Index Units Type Description

## LNGHX Calculated Data

Cold side temperatures for each zone ZoneColdSideTemp 0 to

N - 1

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## PFR Input Data

## PFR Documentation, Class = Plug

Descriptive name UnitName Char 40 char max

## Feeds, Class = Plug

Number of feeds CurrentFeeds InT

Feed StreamIDs FeedData

## Products, Class = Plug

Number of products CurrentProdu

cts

0 to NF-1

STrea mID NF=CurrentFeeds

Int

TEMP

0 - Cold side inlet

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                        | Attribute Name                                  | Index                                           | Units                                           | Type                                            | Description                                                       |
|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------------------------|
| PFR Input Data                                  | PFR Input Data                                  | PFR Input Data                                  | PFR Input Data                                  | PFR Input Data                                  | PFR Input Data                                                    |
| Product StreamIDs                               | ProductData                                     | 0 to NP-1                                       |                                                 | Strm ID                                         | NP=CurrentProduct s                                               |
| Product stream phases                           | ProductStore Data                               | 0 to NP-1                                       |                                                 | Int                                             | 0- Unspecified 1- Vapor 2-Liquid 3-Solid 4-Mixed                  |
| PFR Configuration, Class = Plug                 | PFR Configuration, Class = Plug                 | PFR Configuration, Class = Plug                 | PFR Configuration, Class = Plug                 | PFR Configuration, Class = Plug                 | PFR Configuration, Class = Plug                                   |
| Reactor length                                  | LengthIn                                        |                                                 | FLEN                                            | Real                                            |                                                                   |
| Reactor diameter                                | DiamIn                                          |                                                 | FLEN                                            | Real                                            |                                                                   |
| Number of tubes                                 | TubesIn                                         |                                                 |                                                 | Int                                             |                                                                   |
| Number of poInts in reactor profile prIntout    | NumProfPrIntPts                                 |                                                 |                                                 | Int                                             | Default=10                                                        |
| PFR Reactor Tube Pressure Profile, Class = Plug | PFR Reactor Tube Pressure Profile, Class = Plug | PFR Reactor Tube Pressure Profile, Class = Plug | PFR Reactor Tube Pressure Profile, Class = Plug | PFR Reactor Tube Pressure Profile, Class = Plug | PFR Reactor Tube Pressure Profile, Class = Plug                   |
| Reactor pressure flag                           | PressureFlag                                    |                                                 |                                                 | Int                                             | 0 - Pressure given 1 - Pressure Drop (DP) given 2 - Neither given |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                                      | Attribute Name   | Index          | Units          | Type           | Description                                                                         |
|---------------------------------------------------------------|------------------|----------------|----------------|----------------|-------------------------------------------------------------------------------------|
| PFR Input Data                                                | PFR Input Data   | PFR Input Data | PFR Input Data | PFR Input Data | PFR Input Data                                                                      |
| Reactor inlet pressure flag                                   | RxPresInFlag     |                |                | Int            | 1 - Lowest feed pressure 2 - User input inlet pressure 3 - Pressure drop below feed |
| User supplied reactor inlet pressure                          | InPresIn         |                | PRES           | Real           |                                                                                     |
| Reactor outlet pressure flag                                  | RxPresOutFlag    |                |                | Int            | 1 - Lowest feed pressure 2 - User input outlet pressure 3 - Reactor pressure drop   |
| User supplied reactor outlet pressure                         | PresIn           |                | PRES           | Real           |                                                                                     |
| User supplied reactor inlet pressure drop below feed pressure | InPresDropIn     |                | PDIF           | Real           |                                                                                     |
| User supplied reactor pressure drop                           | PresDropIn       |                | PDIF           | Real           |                                                                                     |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                             | Attribute Name                       | Index                                | Units                                | Type                                 | Description                                                            |
|--------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|------------------------------------------------------------------------|
| PFR Input Data                       | PFR Input Data                       | PFR Input Data                       | PFR Input Data                       | PFR Input Data                       | PFR Input Data                                                         |
| Pressure profile flag                | PProfileFlag                         |                                      |                                      | Int                                  | 0 - No pressure profile 1 - Pressure profile input                     |
| Number of pressure profile poInts    | PresProfPoInts                       |                                      |                                      | Int                                  |                                                                        |
| Pressure profile                     | PresProfile                          | 0 to NP - 1                          | TEMP                                 | Real                                 | NP = PresProfPoInts                                                    |
| Pressure profile locations           | PresProfLocs                         | 0 to NP - 1                          | FLEN                                 | Real                                 | NP = PresProfPoInts                                                    |
| Pressure profile location basis      | PProfileLocFlag                      |                                      |                                      | Int                                  | 0 - Actual reactor length 1 - Fraction of length 2 - Percent of length |
| PFR Thermal Conditions, Class = Plug | PFR Thermal Conditions, Class = Plug | PFR Thermal Conditions, Class = Plug | PFR Thermal Conditions, Class = Plug | PFR Thermal Conditions, Class = Plug | PFR Thermal Conditions, Class = Plug                                   |
| Operating phase flag                 | RxOperPhaseIn                        |                                      |                                      | Int                                  | 1 - Vapor (Default) 2 - Liquid                                         |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                  | Attribute Name   | Index          | Units          | Type           | Description                                                                                                                      |
|---------------------------|------------------|----------------|----------------|----------------|----------------------------------------------------------------------------------------------------------------------------------|
| PFR Input Data            | PFR Input Data   | PFR Input Data | PFR Input Data | PFR Input Data | PFR Input Data                                                                                                                   |
| Reactor Operation Type    | RxOperTypeIn     |                |                | Int            | 1 - Thermal (isothermal or temperature profile) 2 - Fixed duty 3 - External heat (co-current) 4 - External heat (countercurrent) |
| Isothermal operation flag | IsoTempInFlag    |                |                | Int            | 0 = Not input - combined feed temperature or from profile if supplied 1 = Fixed temperature supplied                             |
| Outlet temperature        | TempIn           |                | TEMP           | Real           | Fixed temperature operation only                                                                                                 |
| Temperature profile flag  | TProfileFlag     |                |                | Int            | 0 - Temperature Profile Not Input 1 - Temperature Profile Input                                                                  |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                  | Attribute Name   | Index          | Units          | Type           | Description                                                                                  |
|-------------------------------------------|------------------|----------------|----------------|----------------|----------------------------------------------------------------------------------------------|
| PFR Input Data                            | PFR Input Data   | PFR Input Data | PFR Input Data | PFR Input Data | PFR Input Data                                                                               |
| Number of temperature profile poInts      | TempProfPoInts   |                |                | Int            | 0 - No temperature profile (feed temperature) N - No. of temperature profile locations input |
| Basis of location for temperature profile | TProfileLocFlag  |                |                | Int            | 0 - Actual Reactor Length 1 - Fraction of Length 2 - Percent of Length                       |
| Temperature profile locations             | TempProfLocs     | 0 to NP - 1    | FLEN           | Real           | NP = TempProfPoInts                                                                          |
| Input temperature profile                 | TempProfile      | 0 to NP - 1    | TEMP           | Real           | NP = TempProfPoInts                                                                          |
| Duty (DUTY)                               | DutyIn           |                | DUTY           | Real           | RxOperTypeIn = 2 only                                                                        |
| Cooling/heating stream outlet temperature | ColdOutTempIn    |                | TEMP           | Real           | External heat option only                                                                    |
| External stream heat type                 | SideFlag         |                |                | Int            | 0 - None 1 - Cooling 2 - Heating                                                             |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name   | Index          | Units          | Type           | Description                                                                                     |
|---------------------------------------------|------------------|----------------|----------------|----------------|-------------------------------------------------------------------------------------------------|
| PFR Input Data                              | PFR Input Data   | PFR Input Data | PFR Input Data | PFR Input Data | PFR Input Data                                                                                  |
| Input heat transfer coefficient             | HTCIn            |                | HTCO           | Real           | Default = 1 Btu/hr ft 2 F                                                                       |
| Heating/cooling medium inlet pressure flag  | HotPresInFlag    |                |                | Int            | 1 - Combined feed pressure (Default) 2 - User input inlet pressure 3 - Pressure drop below feed |
| Heating/cooling medium outlet pressure flag | HotPresOutFlag   |                |                | Int            | 1 - Combined feed pressure (Default) 2 - User input inlet pressure 3 - Pressure drop below feed |
| Heating/cooling medium inlet pressure       | ColdInPress      |                | PRES           | Real           |                                                                                                 |
| Heating/cooling medium outlet pressure      | ColdOutPress     |                | PRES           | Real           |                                                                                                 |
| Heating/cooling medium inlet pressure drop  | ColdPressDropIn  |                | PDIF           | Real           |                                                                                                 |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name                         | Index                                  | Units                                  | Type                                   | Description                                                                              |
|---------------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|------------------------------------------------------------------------------------------|
| PFR Input Data                              | PFR Input Data                         | PFR Input Data                         | PFR Input Data                         | PFR Input Data                         | PFR Input Data                                                                           |
| Heating/cooling medium pressure drop        | ColdPressDrop                          |                                        | PDIF                                   | Real                                   |                                                                                          |
| Flag for prInting the heat of reaction path | PrIntPathFlagIn                        |                                        |                                        | Int                                    | 0 - Heat path calculation not prInted 1 - Heat path calculation prInted in output report |
| PFR Integration Method, Class = Define      | PFR Integration Method, Class = Define | PFR Integration Method, Class = Define | PFR Integration Method, Class = Define | PFR Integration Method, Class = Define | PFR Integration Method, Class = Define                                                   |
| Integration method flag                     | IntMethodFlagIn                        |                                        |                                        | Int                                    | 1 = Runge Kutta 2 = Gear 3 = LSODA                                                       |
| Runge Kutta option flag                     | RungeKuttaOption                       |                                        |                                        | Int                                    | 1=RungeKutta steps 2=RungeKutta step size                                                |
| Number of Steps for Runge Kutta Integration | RungeKuttaStepsIn                      |                                        |                                        | Int                                    | Default =20                                                                              |
| Runge-Kutta step size                       | IntStepSize                            |                                        |                                        | Real                                   |                                                                                          |
| Gear/LSODA tolerance                        | IntCalcTolIn                           |                                        |                                        | Real                                   | Default = 0.1                                                                            |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                      | Attribute Name                                | Index                                         | Units                                         | Type                                          | Description                                                                   |
|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-------------------------------------------------------------------------------|
| PFR Input Data                                | PFR Input Data                                | PFR Input Data                                | PFR Input Data                                | PFR Input Data                                | PFR Input Data                                                                |
| PFR Unit Reaction Definitions, Class = Define | PFR Unit Reaction Definitions, Class = Define | PFR Unit Reaction Definitions, Class = Define | PFR Unit Reaction Definitions, Class = Define | PFR Unit Reaction Definitions, Class = Define | PFR Unit Reaction Definitions, Class = Define                                 |
| Reaction set selected                         | RxnSetID                                      |                                               |                                               | Rxn Set ID                                    |                                                                               |
| Reaction ids                                  | RxnID                                         | 0 to NR - 1                                   |                                               |                                               |                                                                               |
| Number of components in simulation            | NumberOfRxnComps                              |                                               |                                               | InT                                           | Number of components in the simulation                                        |
| Component ids                                 | CompID                                        | 0 to NOC-1                                    | CID                                           | Comp ID                                       | NOC = NumberOfRxnCom ps                                                       |
| Calculation method for kinetic data           | KIntypeFlagIn                                 |                                               |                                               | InT                                           | 1 - Power Law Equation 2 - User Kinetic Subroutine 3 - In-Line Procedure      |
| Reaction activity basis                       | CompBasisFlagIn                               |                                               |                                               | InT                                           | 1 = Concentration 2 = Partial pressure 3 = Vapor fugacity 4 = Liquid activity |
| Number of reactions in the selected set       | NumberOfReactions                             |                                               |                                               | InT                                           |                                                                               |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                   | Attribute Name   | Index          | Units          | Type           | Description             |
|--------------------------------------------|------------------|----------------|----------------|----------------|-------------------------|
| PFR Input Data                             | PFR Input Data   | PFR Input Data | PFR Input Data | PFR Input Data | PFR Input Data          |
| Reaction component base                    | BaseCompIDIn     | 0 to NR - 1    | CID            | Char           | NR = NumberOfReaction s |
| User supplied pre- exponential factor (A)  | PexpFactors      | 0 to NR - 1    |                | Real           |                         |
| User supplied activation energy (E)        | ActivationEnergy | 0 to NR - 1    |                | Real           |                         |
| User supplied temperature exponent (n)     | Texponents       | 0 to NR - 1    |                | Real           |                         |
| User supplied - rate equation volume UoM   | PexpLiqvUOMIn    | 0 to NR - 1    | LIQV           | Real           |                         |
| User supplied - rate equation pressure UoM | PexpPresUOMIn    | 0 to NR - 1    | PRES           | Real           |                         |
| User supplied - weight equation volume UoM | PexpWtUOMIn      | 0 to NR - 1    | WT             | Real           |                         |
| User supplied - time equation volume UoM   | PexpTimeUOMIn    | 0 to NR - 1    | TIME           | Real           |                         |

## Table B.18A Plug Flow Reactor(PFR) Unit Operation Input Data

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                                | Attribute Name   | Index          | Units          | Type           | Description                                                           |
|---------------------------------------------------------|------------------|----------------|----------------|----------------|-----------------------------------------------------------------------|
| PFR Input Data                                          | PFR Input Data   | PFR Input Data | PFR Input Data | PFR Input Data | PFR Input Data                                                        |
| User supplied order of reaction                         | ExpoRxnComps     | 0 to NOC - 1   |                | Real           | NOC = NumberOfRxnCom ps                                               |
| User kinetic subroutine flag                            | USKINIDIn        |                |                | Int            | 1 - User Kinetic Subroutine = U1 2 - User Kinetic Subroutine = U2 etc |
| Kinetic subroutine InT parameter data (IPARM)           | UserAddedIparm   | 0 to NP - 1    |                | Int            | NP = number of parameters (Default = 9)                               |
| Kinetic subroutine real parameter data (RPARM)          | UserAddedRparmIn | 0 to NP - 1    |                | Real           | NP = number of parameters (Default = 69)                              |
| Kinetic subroutine supplemental parameter data (SUPPLE) | UserAddedSupple  | 0 to NP - 1    |                | Real           | NP = number of parameters (Default = 199)                             |
| Kinetic procedure ID                                    | ProcedureIDIn    |                |                | Char           |                                                                       |
| Kinetic procedure InT parameter data                    | ProcIntVars      | 0 to NP - 1    |                | Int            | NP = number of parameters (Default = 9)                               |
| Kinetic procedure real parameter data                   | ProcRealVars     | 0 to NP - 1    |                | Real           | NP = number of parameters (Default = 270)                             |
