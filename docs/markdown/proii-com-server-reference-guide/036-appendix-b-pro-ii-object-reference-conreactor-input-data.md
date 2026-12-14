# Appendix B: Pro II Object Reference: ConReactor Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 353-357. Docling detected 5 table(s) in this section.

## Table B.19A Conversion Reactor Unit Operation

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                             | Attribute Name                                       | Index                                                | Units                                                | Type Description                                     |                                                             |
|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|-------------------------------------------------------------|
| ConReactor Input Data                                | ConReactor Input Data                                | ConReactor Input Data                                | ConReactor Input Data                                | ConReactor Input Data                                | ConReactor Input Data                                       |
| Conversion Reactor Documentation, Class = ConReactor | Conversion Reactor Documentation, Class = ConReactor | Conversion Reactor Documentation, Class = ConReactor | Conversion Reactor Documentation, Class = ConReactor | Conversion Reactor Documentation, Class = ConReactor | Conversion Reactor Documentation, Class = ConReactor        |
| Descriptive name                                     | UnitName                                             |                                                      |                                                      | Char                                                 | 40 char max                                                 |
| Feeds, Class = ConReactor                            | Feeds, Class = ConReactor                            | Feeds, Class = ConReactor                            | Feeds, Class = ConReactor                            | Feeds, Class = ConReactor                            | Feeds, Class = ConReactor                                   |
| Number of feeds                                      | CurrentFeeds                                         |                                                      |                                                      | InT                                                  |                                                             |
| Feed StreamIDs                                       | FeedData                                             | 0 to NF-1                                            |                                                      | STrea mID                                            | NF=CurrentFeeds                                             |
| Products, Class = ConReactor                         | Products, Class = ConReactor                         | Products, Class = ConReactor                         | Products, Class = ConReactor                         | Products, Class = ConReactor                         | Products, Class = ConReactor                                |
| Number of products                                   | CurrentProducts                                      |                                                      |                                                      | InT                                                  |                                                             |
| Product StreamIDs                                    | ProductData                                          | 0 to NP-1                                            |                                                      | Strm ID                                              | NP=CurrentProduct s                                         |
| Product stream phases                                | ProductStoreData                                     | 0 to NP-1                                            |                                                      | InT                                                  | 0-Unspecified 1-Vapor 2-Liquid 3-Solid 4-Mixed              |
| Conversion Reactor Conditions, Class = ConReactor    | Conversion Reactor Conditions, Class = ConReactor    | Conversion Reactor Conditions, Class = ConReactor    | Conversion Reactor Conditions, Class = ConReactor    | Conversion Reactor Conditions, Class = ConReactor    | Conversion Reactor Conditions, Class = ConReactor           |
| Reactor Operation Type                               | RxOperTypeIn                                         |                                                      |                                                      | InT                                                  | 1 - Fixed outlet temperature 2 - Fixed duty 3 - Temperature |

## Table B.19A Conversion Reactor Unit Operation

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name        | Index                 | Units                 | Type                  | Description                                                                              |
|---------------------------------------------|-----------------------|-----------------------|-----------------------|-----------------------|------------------------------------------------------------------------------------------|
| ConReactor Input Data                       | ConReactor Input Data | ConReactor Input Data | ConReactor Input Data | ConReactor Input Data | ConReactor Input Data                                                                    |
|                                             |                       |                       |                       |                       | rise                                                                                     |
| Shift/Methanator flag                       | RxType                |                       |                       |                       | 0 - User specified stoichiometry 1 - Shift reactor 2 - Methanator reactor                |
| Outlet temperature delta above feed         | IsoDTFeedIn           |                       | TDIF                  | Real                  |                                                                                          |
| Outlet temperature                          | OutTempIn             |                       | TEM P                 | Real                  |                                                                                          |
| Duty                                        | ReactorDutyIn         |                       | DUTY                  | Real                  |                                                                                          |
| Maximum temperature                         | AdiaTmaxIn            |                       | TEM P                 | Real                  |                                                                                          |
| Minimum temperature                         | AdiaTminIn            |                       | TEM P                 | Real                  |                                                                                          |
| Heat balance flag                           | HeatBalanceFlagIn     |                       |                       | InT                   | 1 - No heat balance otherwise - perform heat balance                                     |
| Flag for prInting the heat of reaction path | PrIntPathFlagIn       |                       |                       |                       | 0 - Heat path calculation not prInted 1 - Heat path calculation prInted in output report |

## Table B.19A Conversion Reactor Unit Operation

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property               | Attribute Name        | Index                 | Units                 | Type                  | Description                                                                                                                      |
|------------------------|-----------------------|-----------------------|-----------------------|-----------------------|----------------------------------------------------------------------------------------------------------------------------------|
| ConReactor Input Data  | ConReactor Input Data | ConReactor Input Data | ConReactor Input Data | ConReactor Input Data | ConReactor Input Data                                                                                                            |
| Stop option            | XoptionFlagIn         |                       |                       | InT                   | 1(MISS) - Stop calculation 2 - Continue calculations with no reaction 3 - Add makeup for limiting reactant 4 - Reduce conversion |
| Pressure flag          | PressureFlagIn        |                       |                       |                       | 1 - Reactor pressure drop given 2 - Reactor outlet pressure given                                                                |
| Pressure drop          | ReactorPresDropIn     |                       | PDIF                  | Real                  |                                                                                                                                  |
| Outlet pressure        | OutPresIn             |                       | PRES                  | Real                  |                                                                                                                                  |
| Input conversion basis | ConvBasisFlagIn       |                       |                       | InT                   | 1 - Feed based conversion 2 - Reaction based conversion                                                                          |
| Reaction type          | RxTypeIn              |                       |                       | InT                   | 0 - User specified reaction set 1 - Shift reaction 2 - Methanation reaction                                                      |

## Table B.19A Conversion Reactor Unit Operation

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                                | Attribute Name                                          | Index                                                   | Units                                                   | Type                                                    | Description                                             |                                                         |
|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| ConReactor Input Data                                   | ConReactor Input Data                                   | ConReactor Input Data                                   | ConReactor Input Data                                   | ConReactor Input Data                                   | ConReactor Input Data                                   | ConReactor Input Data                                   |
| Reaction set selected                                   | RxnSetID                                                |                                                         |                                                         | RxnS et ID                                              |                                                         |                                                         |
| Number of reactions in the selected set                 | NumberOfReactions                                       |                                                         |                                                         | InT                                                     |                                                         |                                                         |
| Reaction ids                                            | RxnID                                                   | 0 to NR - 1                                             |                                                         |                                                         |                                                         |                                                         |
| Reaction component base                                 | BaseCompID                                              | 0 to NR - 1                                             | CID                                                     | Char                                                    | NR = s                                                  | NumberOfReaction                                        |
| User supplied conversion coefficients                   | ConvCoeffIn                                             | 0 to 3*NR -1                                            |                                                         | Real                                                    |                                                         |                                                         |
| Temperature basis for conversion coefficients           | 0 to NR - 1                                             | 0 to NR - 1                                             |                                                         | Char                                                    |                                                         |                                                         |
| Conversion Reactor Define Stoichiometry, Class = Define | Conversion Reactor Define Stoichiometry, Class = Define | Conversion Reactor Define Stoichiometry, Class = Define | Conversion Reactor Define Stoichiometry, Class = Define | Conversion Reactor Define Stoichiometry, Class = Define | Conversion Reactor Define Stoichiometry, Class = Define | Conversion Reactor Define Stoichiometry, Class = Define |
| Number of components in simulation                      | NumberOfComponen ts                                     |                                                         |                                                         | InT                                                     | (Not available in v5.61)                                | (Not available in v5.61)                                |
| CompID                                                  |                                                         | 0 to NC-1                                               | CID                                                     | Char                                                    | (Not available in v5.61)                                | (Not available in v5.61)                                |
| Stoichiometry Coefficients actually used                | StoiCoefIn                                              | 0 to NC * NR -1                                         |                                                         |                                                         | NC = NumberOfComponents*                                | NC = NumberOfComponents*                                |

## Table B.19A Conversion Reactor Unit Operation

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

Property Attribute Name

ConReactor Input Data Index Units Type Description

NR =

NumberOfReactions Index =

NOC *( j - 1) + i -1

i = component number

j = reaction number

* To obtain NOC, execute the GetObjectCount method on object CompIn.

For example: NOC = P2File.GetObjectCount("CompIn")

| Primary Unit for Define   | PriUnitID         | Unit ID   | Contains Calculator UID                     |
|---------------------------|-------------------|-----------|---------------------------------------------|
| Starting element          | PriVectorVatEntry | Int       | Contains starting element for stoichiometry |
