# Appendix B: Pro II Object Reference: Stream Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 155-166. Docling detected 13 table(s) in this section.

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                               | Attribute Name                         | Index                                  | Units                                  | Type                                   | Description                                             |
|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|---------------------------------------------------------|
| Stream Input Data                      | Stream Input Data                      | Stream Input Data                      | Stream Input Data                      | Stream Input Data                      | Stream Input Data                                       |
| Stream Documentation, Class = StreamIn | Stream Documentation, Class = StreamIn | Stream Documentation, Class = StreamIn | Stream Documentation, Class = StreamIn | Stream Documentation, Class = StreamIn | Stream Documentation, Class = StreamIn                  |
| Name (Description)                     | StreamName                             |                                        |                                        | Char                                   | 40 char max                                             |
| Stream Conditions, Class = StreamIn    | Stream Conditions, Class = StreamIn    | Stream Conditions, Class = StreamIn    | Stream Conditions, Class = StreamIn    | Stream Conditions, Class = StreamIn    | Stream Conditions, Class = StreamIn                     |
| Stream type                            | StreamTypeFlag                         |                                        |                                        | InT                                    | 1 - Composition defined 2 - Assay 10 - Reference stream |
| Solids only stream flag                | SolidsOnlyFlag                         |                                        |                                        | InT                                    | 1 - Composition defined stream containing only solids   |
| Thermo method                          | StreamThermoMeth od                    |                                        |                                        | Therm ID                               | 0 - Global default >0 - Specified thermo-dynamic method |
| Specification, Class = StreamIn        | Specification, Class = StreamIn        | Specification, Class = StreamIn        | Specification, Class = StreamIn        | Specification, Class = StreamIn        | Specification, Class = StreamIn                         |
| Temperature                            | Temperature                            |                                        | TEM P                                  | Real                                   |                                                         |
| Pressure                               | Pressure                               |                                        | PRE S                                  | Real                                   |                                                         |
| Phase                                  | InputPhaseFlag                         |                                        |                                        | InT                                    | 0 - Mixed                                               |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                     | Attribute Name    | Index             | Units             | Type              | Description                                                                                                                                           |
|------------------------------|-------------------|-------------------|-------------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Stream Input Data            | Stream Input Data | Stream Input Data | Stream Input Data | Stream Input Data | Stream Input Data                                                                                                                                     |
|                              |                   |                   |                   |                   | 1 - Vapor 2 - Liquid                                                                                                                                  |
| Liquid fraction present flag | StrmLiqFracFlg    |                   |                   | InT               | 0 - Bubble, dew, liquid fraction specs) 1 - Temperature and pressure specs                                                                            |
| Liquid fraction basis flag   | LfracBasisFlag    |                   |                   | InT               | 1 - Mole 2 - Weight 3 - Liquid volume                                                                                                                 |
| Liquid fraction              | LiquidFraction    |                   |                   | Real              |                                                                                                                                                       |
| Total stream rate            | TotalRate         |                   |                   | Real              |                                                                                                                                                       |
| Rate basis                   | RateBasisFlag     |                   |                   | InT               | 1 - Mole 2 - Weight 3 - Liquid volume 4 - Gas volume                                                                                                  |
| Stream Temp Press Flg        | StrmTempPressFlg  |                   |                   | InT               | 0 - Both pressure and temperature are specified 1 - Only pressure is specified 2 - Only temperature is specified 3 - Neither is specified (only valid |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                      | Attribute Name                | Index                         | Units                         | Type                          | Description                                                                                                        |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|--------------------------------------------------------------------------------------------------------------------|
| Stream Input Data             | Stream Input Data             | Stream Input Data             | Stream Input Data             | Stream Input Data             | Stream Input Data                                                                                                  |
|                               |                               |                               |                               |                               | for reference streams)                                                                                             |
| Composition, Class = StreamIn | Composition, Class = StreamIn | Composition, Class = StreamIn | Composition, Class = StreamIn | Composition, Class = StreamIn | Composition, Class = StreamIn                                                                                      |
| Composition/Rate flag         | StrmCompRateFlg               |                               |                               | Int                           | 0 - Total rate and composition supplied 1 - Total rate and assay supplied 2 - Individual component rates supplied. |
| Number of components          | CompVectorDimen sion          |                               |                               | Int                           |                                                                                                                    |
| Composition units of measure  | CompositionDimen Unit         |                               |                               | UO M                          |                                                                                                                    |
| Composition basis             | CompositionBasisFl ag         |                               |                               | Int                           | 1 - Mole 2 - Weight 3 - Liquid volume 4 - Vapor volume                                                             |
| Component index               | ComponentID                   | 0 to N- 1                     |                               | Com pID                       | Component IDs N = CompVectorDimen sion                                                                             |
| Component composition or      | Composition                   | 0 to N- 1                     |                               | Real                          |                                                                                                                    |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name                              | Index                                       | Units                                       | Type                                        | Description                                       |
|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------------|
| Stream Input Data                           | Stream Input Data                           | Stream Input Data                           | Stream Input Data                           | Stream Input Data                           | Stream Input Data                                 |
| rate                                        |                                             |                                             |                                             |                                             |                                                   |
| Normalize flag                              | NoCheckBasisFlag                            |                                             |                                             | Int                                         | 0 - Normalization off 1 - Normalization on        |
| Streams with Assay data, Class = StreamAsIn | Streams with Assay data, Class = StreamAsIn | Streams with Assay data, Class = StreamAsIn | Streams with Assay data, Class = StreamAsIn | Streams with Assay data, Class = StreamAsIn | Streams with Assay data, Class = StreamAsIn       |
| Distillation type                           | DistType                                    |                                             |                                             | Int                                         | 1 - D86 2 - TBP 3 - D1160 4 - D2887               |
| Basis                                       | Basis                                       |                                             |                                             | Int                                         | 1 - Liquid volume 2 - Weight                      |
| Distillation reference pressure             | DistPres                                    |                                             | PRES                                        | Real                                        |                                                   |
| Cracking correction for D86 data            | Cracking                                    |                                             |                                             | Int                                         | 0 - No cracking correction 1 - Correction applied |
| Temperature basis for distillation data     | TempBasis                                   |                                             |                                             | Int                                         | 10 - K 11 - C 12 - R 13 - F                       |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name                              | Index                                       | Units                                       | Type                                        | Description                                 |
|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|
| Stream Input Data                           | Stream Input Data                           | Stream Input Data                           | Stream Input Data                           | Stream Input Data                           | Stream Input Data                           |
| Distillation curve data, Class = StreamAsIn | Distillation curve data, Class = StreamAsIn | Distillation curve data, Class = StreamAsIn | Distillation curve data, Class = StreamAsIn | Distillation curve data, Class = StreamAsIn | Distillation curve data, Class = StreamAsIn |
| Number of assay points (Pct/Temp pairs)     | Temperatures                                |                                             |                                             | Int                                         |                                             |
| Percent                                     | DistPct                                     | 0 to N- 1                                   |                                             | Real                                        | N = Temperatures                            |
| Value                                       | DistTemp                                    | 0 to N- 1                                   | TEMP                                        | Real                                        |                                             |
| Gravity Data, Class = StreamAsIn            | Gravity Data, Class = StreamAsIn            | Gravity Data, Class = StreamAsIn            | Gravity Data, Class = StreamAsIn            | Gravity Data, Class = StreamAsIn            | Gravity Data, Class = StreamAsIn            |
| Gravity type                                | GravType                                    |                                             |                                             | Int                                         | 1 - API 2 - Specific gravity 3 - Watson K   |
| Average stream gravity                      | AvgGravity                                  |                                             |                                             | Real                                        |                                             |
| Number of points (Pct/Gravity pairs)        | Gravities                                   |                                             |                                             | Int                                         |                                             |
| Percent                                     | GravPct                                     | 0 to N- 1                                   |                                             | Real                                        | N = Gravities                               |
| Value                                       | GravVal                                     | 0 to N- 1                                   |                                             | Real                                        |                                             |
| Molecular Weight Data, Class = StreamAsIn   | Molecular Weight Data, Class = StreamAsIn   | Molecular Weight Data, Class = StreamAsIn   | Molecular Weight Data, Class = StreamAsIn   | Molecular Weight Data, Class = StreamAsIn   | Molecular Weight Data, Class = StreamAsIn   |
| Average                                     | AvgMW                                       |                                             |                                             | Real                                        |                                             |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                           | Attribute Name                     | Index                              | Units                              | Type                               | Description                                          |
|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------------------------|
| Stream Input Data                  | Stream Input Data                  | Stream Input Data                  | Stream Input Data                  | Stream Input Data                  | Stream Input Data                                    |
| molecular weight                   | molecular weight                   |                                    |                                    |                                    |                                                      |
| Number of points (Pct/MW pairs)    | MWs                                |                                    |                                    | InT                                |                                                      |
| Percent                            | MWPct                              | 0 to N- 1                          |                                    | Real                               | N=MWs                                                |
| Value                              | MWVal                              | 0 to N- 1                          |                                    | Real                               |                                                      |
| Lightends Data, Class = StreamAsIn | Lightends Data, Class = StreamAsIn | Lightends Data, Class = StreamAsIn | Lightends Data, Class = StreamAsIn | Lightends Data, Class = StreamAsIn | Lightends Data, Class = StreamAsIn                   |
| Lightends rate                     | LeRate                             |                                    |                                    | Real                               |                                                      |
| Rate basis                         | LeRateBasis                        |                                    |                                    | Int                                | 1 - Mole 2 - Weight 3 - LV 4 - GV                    |
| Rate UOM                           | LeRateUOM                          |                                    | UOM                                |                                    |                                                      |
| Lightends fraction                 | LeFrac                             |                                    |                                    | Real                               |                                                      |
| Fraction basis                     | LeFrnBasis                         |                                    |                                    | Int                                | 1 - Mole 2 - Weight 3 - Liquid volume 4 - Gas Volume |
| Lightends percent                  | LePct                              |                                    |                                    | Real                               |                                                      |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                                        | Attribute Name                                     | Index                                              | Units                                              | Type                                               | Description                                          |
|-----------------------------------------------------------------|----------------------------------------------------|----------------------------------------------------|----------------------------------------------------|----------------------------------------------------|------------------------------------------------------|
| Stream Input Data                                               | Stream Input Data                                  | Stream Input Data                                  | Stream Input Data                                  | Stream Input Data                                  | Stream Input Data                                    |
| Percent basis                                                   | LePctBasis                                         |                                                    |                                                    | Int                                                | 1 - Mole 2 - Weight 3 - Liquid volume 4 - Gas Volume |
| Match TBP curve                                                 | LeMatch                                            |                                                    |                                                    | Int                                                | 0 - No Match 1 - Match                               |
| Composition basis                                               | LeCompBasis                                        |                                                    |                                                    | Int                                                | 1 - Mole 2 - Weight 3 - Liquid Volume 4 - Gas Volume |
| Number of components                                            | LeComps                                            |                                                    |                                                    | Int                                                |                                                      |
| Component index                                                 | LeCompIDs                                          | 0 to N- 1                                          |                                                    | Com p ID                                           | N = LeComps                                          |
| Value                                                           | LeVal                                              | 0 to N- 1                                          |                                                    | Real                                               |                                                      |
| Refinery inspection properties, Class = StreamAsIn              | Refinery inspection properties, Class = StreamAsIn | Refinery inspection properties, Class = StreamAsIn | Refinery inspection properties, Class = StreamAsIn | Refinery inspection properties, Class = StreamAsIn | Refinery inspection properties, Class = StreamAsIn   |
| Number of standard refinery inspection properties in simulation | GenPropCount                                       |                                                    |                                                    | Int                                                |                                                      |
| Property names                                                  | GenPropNames                                       | 0 to N-                                            |                                                    | Char                                               | N = GenPropCount                                     |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                                                                    | Attribute Name                                                                              | Index                                                                                       | Units                                                                                       | Type                                                                                        | Description                                                                                 |
|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Stream Input Data                                                                           | Stream Input Data                                                                           | Stream Input Data                                                                           | Stream Input Data                                                                           | Stream Input Data                                                                           | Stream Input Data                                                                           |
|                                                                                             |                                                                                             | 1                                                                                           |                                                                                             |                                                                                             |                                                                                             |
| Refinery inspection properties, Class = StrmSPGenIn (object given by StreamID.GenPropNames) | Refinery inspection properties, Class = StrmSPGenIn (object given by StreamID.GenPropNames) | Refinery inspection properties, Class = StrmSPGenIn (object given by StreamID.GenPropNames) | Refinery inspection properties, Class = StrmSPGenIn (object given by StreamID.GenPropNames) | Refinery inspection properties, Class = StrmSPGenIn (object given by StreamID.GenPropNames) | Refinery inspection properties, Class = StrmSPGenIn (object given by StreamID.GenPropNames) |
| Average stream value for refinery inspection property                                       | AverageValue                                                                                |                                                                                             |                                                                                             | Real                                                                                        |                                                                                             |
| Average value qualifier                                                                     | AverageQualifier                                                                            |                                                                                             |                                                                                             | InT                                                                                         | 10 - Fraction 11 - Percent 12 - PPM                                                         |
| Number of data points (PCT/value pairs)                                                     | NumDataPairs                                                                                |                                                                                             |                                                                                             | Int                                                                                         |                                                                                             |
| Mid point percents                                                                          | AssayPercentage                                                                             | 0 to N1                                                                                     |                                                                                             | Real                                                                                        | N1 = NumDataPairs                                                                           |
| Values (or Kinematic viscosity 1st value)                                                   | PropertyValue                                                                               | 0 to N1                                                                                     |                                                                                             | Real                                                                                        |                                                                                             |
| No. of data points for Kin. Visc. 2nd value                                                 | LengthKVisT2                                                                                |                                                                                             |                                                                                             | Int                                                                                         |                                                                                             |
| Kinematic viscosity 2nd values                                                              | KVis2Value                                                                                  | 0 to N2                                                                                     | KVIS                                                                                        | Real                                                                                        | N2 = LengthKVisT2                                                                           |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                                                                      | Attribute Name                                                                                | Index                                                                                         | Units                                                                                         | Type                                                                                          | Description                                                                                   |
|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| Stream Input Data                                                                             | Stream Input Data                                                                             | Stream Input Data                                                                             | Stream Input Data                                                                             | Stream Input Data                                                                             | Stream Input Data                                                                             |
| Value qualifier                                                                               | DataQualifier                                                                                 | 0 to N2                                                                                       |                                                                                               | Int                                                                                           | 10 - Fraction 11 - Percent 12 - PPM                                                           |
| Kinematic viscosity 1st temperature                                                           | KVisTemp1                                                                                     |                                                                                               | TEMP                                                                                          | Real                                                                                          |                                                                                               |
| Kinematic viscosity 2nd temperature                                                           | KVisTemp2                                                                                     |                                                                                               | TEMP                                                                                          | Real                                                                                          |                                                                                               |
| User-defined special properties, Class = StreamAsIn                                           | User-defined special properties, Class = StreamAsIn                                           | User-defined special properties, Class = StreamAsIn                                           | User-defined special properties, Class = StreamAsIn                                           | User-defined special properties, Class = StreamAsIn                                           | User-defined special properties, Class = StreamAsIn                                           |
| Number special of properties                                                                  | UserPropCount                                                                                 |                                                                                               |                                                                                               | Int                                                                                           |                                                                                               |
| Property names                                                                                | UserPropames                                                                                  | 0 to N                                                                                        |                                                                                               | Char                                                                                          | Normally 1, 2, 3, etc. for Special Properties 1, 2, 3 etc. N = UserPropCount                  |
| User-defined special properties, Class = StrmSPUsrIn (object given by StreamID.UserPropNames) | User-defined special properties, Class = StrmSPUsrIn (object given by StreamID.UserPropNames) | User-defined special properties, Class = StrmSPUsrIn (object given by StreamID.UserPropNames) | User-defined special properties, Class = StrmSPUsrIn (object given by StreamID.UserPropNames) | User-defined special properties, Class = StrmSPUsrIn (object given by StreamID.UserPropNames) | User-defined special properties, Class = StrmSPUsrIn (object given by StreamID.UserPropNames) |
| Average stream value                                                                          | AverageValue                                                                                  |                                                                                               |                                                                                               | Real                                                                                          |                                                                                               |
| Number of special property data point pairs                                                   | NumDataPairs                                                                                  |                                                                                               |                                                                                               | Int                                                                                           |                                                                                               |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                               | Attribute Name                                         | Index                                                  | Units                                                  | Type                                                   | Description                                                                  |
|--------------------------------------------------------|--------------------------------------------------------|--------------------------------------------------------|--------------------------------------------------------|--------------------------------------------------------|------------------------------------------------------------------------------|
| Stream Input Data                                      | Stream Input Data                                      | Stream Input Data                                      | Stream Input Data                                      | Stream Input Data                                      | Stream Input Data                                                            |
| Midpoint Percents                                      | AssayPercentage                                        | 0 to N                                                 |                                                        | Real                                                   | N = NumDataPairs                                                             |
| Values                                                 | PropertyValue                                          | 0 to N                                                 |                                                        | Real                                                   |                                                                              |
| Solids Flowrate and Composition data, Class = StreamIn | Solids Flowrate and Composition data, Class = StreamIn | Solids Flowrate and Composition data, Class = StreamIn | Solids Flowrate and Composition data, Class = StreamIn | Solids Flowrate and Composition data, Class = StreamIn | Solids Flowrate and Composition data, Class = StreamIn                       |
| Mole based solids                                      | Mole based solids                                      | Mole based solids                                      | Mole based solids                                      | Mole based solids                                      | Mole based solids                                                            |
| Stream data type                                       | SolidMoleCompRat eFlg                                  |                                                        |                                                        | Int                                                    | 1 - Total rate, composition supplied 2 - Individual component rates supplied |
| Mole flowrate solids                                   | SolidsMoleRate                                         |                                                        |                                                        | Real                                                   |                                                                              |
| Flowrate UOM                                           | SolidMoleRateUnit                                      |                                                        |                                                        | UO M                                                   |                                                                              |
| Number of mole based solid components                  | SolidMoleCompVec Dim                                   |                                                        |                                                        | Int                                                    |                                                                              |
| Component index                                        | SolidMoleCompID                                        | 0 to N- 1                                              |                                                        | Com p ID                                               |                                                                              |
| Composition value                                      | SolidsMoleComp                                         | 0 to N- 1                                              |                                                        | Real                                                   | N = SlidMoleCompVecDi m                                                      |
| Composition units of measure                           | SolidMoleCompUnit                                      |                                                        |                                                        | UO M                                                   |                                                                              |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                | Attribute Name       | Index               | Units Type          | Description                                                                  |
|-----------------------------------------|----------------------|---------------------|---------------------|------------------------------------------------------------------------------|
| Stream Input Data                       | Stream Input Data    | Stream Input Data   | Stream Input Data   | Stream Input Data                                                            |
| Composition normalize flag              | SolidMoleNoCheck Flg |                     | Int                 | 0 - Do not normalize 1 - Normalize                                           |
| Weight based solids                     | Weight based solids  | Weight based solids | Weight based solids | Weight based solids                                                          |
| Stream data type                        | SolidWtCompRat eFlg  |                     | Int                 | 1 - Total rate, composition supplied 2 - Individual component rates supplied |
| Weight flowrate solids                  | SolidsWeightRate     |                     | Real                |                                                                              |
| Flowrate UOM                            | SolidWtRateUnit      |                     | UOM                 |                                                                              |
| Number of weight based solid components | SolidWtCompVec Dim   |                     | Int                 |                                                                              |
| Component index                         | SolidWtCompID        | 0 to N- 1           | Comp ID             |                                                                              |
| Composition value                       | SolidsWtComp         | 0 to N- 1           | Real                |                                                                              |
| Composition unit                        | SolidWtCompUnit      |                     | UOM                 |                                                                              |
| Composition normalize flag              | SolidWtNoCheck Flg   |                     | Int                 | 0 - Do not normalize 1 - Normalize                                           |

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## Stream Input Data

## Particle Size Distribution, Class = StrmPSDIn

| Number of components with PSD   | NumPSDCmps   |           | Int     |                                                                       |
|---------------------------------|--------------|-----------|---------|-----------------------------------------------------------------------|
| Component Ids                   | PSDComp      | 0 to N- 1 | Comp ID | N = NumPSDCmps                                                        |
| Starting value index            | PSDStart     |           | Int     |                                                                       |
| Ending value index              | PSDEnd       |           | Int     |                                                                       |
| Value                           | PSDData      |           | Real    | Values between PSDStart[i] and PSDEnd[i] indices belong to PSDComp[i] |
| Number of non- zero cuts data   | NumPSDNonZ   |           | InT     | Number of non-zero cuts for general                                   |

The particle size distribution ranges for the each component are defined in the CompPSD object. The data supplied in streams are the values for these ranges.

## General Solid Attributes, Class = StrmMscIn

| Number of components with general solid data   | NumGenCmps   | N       | Int   |
|------------------------------------------------|--------------|---------|-------|
| Component Ids                                  | GenComp      | 0 to N- | Comp  |
