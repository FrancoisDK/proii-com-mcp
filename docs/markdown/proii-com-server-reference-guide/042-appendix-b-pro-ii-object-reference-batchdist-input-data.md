# Appendix B: Pro II Object Reference: BatchDist Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 387-410. Docling detected 25 table(s) in this section.

## Table B.21B Equilibrium Reactor Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                         | Attribute Name     | Index              | Units              | Type               | Description                                             |
|----------------------------------|--------------------|--------------------|--------------------|--------------------|---------------------------------------------------------|
| Class = EquReactor               | Class = EquReactor | Class = EquReactor | Class = EquReactor | Class = EquReactor | Class = EquReactor                                      |
| Amount of base component reacted | BaseCompRxnRat es  | 0 to NR - 1        |                    | Real               |                                                         |
| Conversion basis flag            | ConvBasisFlag      |                    |                    | Int                | 1 - Feed based conversion 2 - Reaction based conversion |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## Class = BatchDistil

## BatchDist Input Data

Descriptive name UnitName Char 40 char max

## Column and Calculation parameters, Class = BatchDistil

| Number of trays                 | NumColumnTrays       | Int   | Number of column trays input    |
|---------------------------------|----------------------|-------|---------------------------------|
| Indicator for upper vessel      | UpperVesselIndicator | Int   | 0 = not present, 1 = Present    |
| Number of trays in upper column | NumUpperColumnTra ys | Int   | Number of trays in upper column |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                           | Attribute Name       | Index               | Units               | Type                | Description                                                                                           |
|------------------------------------|----------------------|---------------------|---------------------|---------------------|-------------------------------------------------------------------------------------------------------|
| Class = BatchDistil                | Class = BatchDistil  | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                                                                   |
| Total number of stages             | NumStagesInput       |                     |                     | Int                 | Total number of stages - input                                                                        |
| Update Interval for Energy balance | EnergyBalUpdIntvlInp |                     | TIME                | Real scalar         | Update Interval for EB - input                                                                        |
| Tray efficiency method             | TrayEfficFlag        |                     |                     | Int scalar          | 1 - No tray efficiency 2 - Murphree efficiency 3 - Equilibrium efficiency 4 - Vaporization efficiency |
| Tray thermo method                 | VlleTrayMethod       |                     |                     | Int                 | Tray thermo method                                                                                    |
| Thermo method flag                 | ColThermoMethod      |                     |                     | Int                 | Column thermo method                                                                                  |
| Efficiency input code              | EffFlg               |                     |                     | Int                 | 0 - none, 1 - TEFF, 2 - CEFF, 3 - Both TEFF & CEFF                                                    |
| Component efficiency               | CompEff1             |                     |                     | Real vector         | Vectors of component efficiencies - set 1                                                             |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                        | Attribute Name                     | Index                              | Units                              | Type                               | Description                                           |
|-------------------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|-------------------------------------------------------|
| Class = BatchDistil                             | Class = BatchDistil                | Class = BatchDistil                | Class = BatchDistil                | Class = BatchDistil                | Class = BatchDistil                                   |
| Tray efficiency                                 | TrayEfficiency                     |                                    |                                    | Real vector                        | Tray efficiency vector                                |
| Maximum number of VLLE stages                   | VlleCheckMaxNewTra ys              |                                    |                                    | Int                                | Default = No. of trays                                |
| Component ID set 1                              | CompIdsCEffic1                     |                                    |                                    | Int Vector                         | Vector of comp IDs for component efficiency set 1     |
| Tray numbers for efficiency                     | TrayNumsCEffic1                    |                                    |                                    | Int Vector                         | Vector of tray numbers for component efficiency set 1 |
| Efficiency factor                               | TrayEfficiencyFactor               |                                    |                                    | Real scalar                        | efficiency factor for tray efficiencies               |
| Number of tray comp efficiency components - set | NumOfCompEfComps Set1              |                                    |                                    | Int scalar                         |                                                       |
| Number of tray comp efficiency trays - set 1    | NumOfCompEffTrays 1                |                                    |                                    | Int scalar                         |                                                       |
| Feed data,Class = BatchDistil                   | Feed data,Class = BatchDistil      | Feed data,Class = BatchDistil      | Feed data,Class = BatchDistil      | Feed data,Class = BatchDistil      | Feed data,Class = BatchDistil                         |
| Number of feeds                                 | CurrentFeeds                       |                                    |                                    | Int                                | Number of feeds                                       |
| Feed StreamIDs                                  | FeedData                           | 0 to N -1                          |                                    | Stream ID                          | N=CurrentFeeds                                        |
| Products data, Class = BatchDistil              | Products data, Class = BatchDistil | Products data, Class = BatchDistil | Products data, Class = BatchDistil | Products data, Class = BatchDistil | Products data, Class = BatchDistil                    |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                                  | Attribute Name      | Index               | Units               | Type                | Description                                               |
|-----------------------------------------------------------|---------------------|---------------------|---------------------|---------------------|-----------------------------------------------------------|
| Class = BatchDistil                                       | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                       |
| Number of products                                        | CurrentProdu cts    |                     |                     | Int                 | Number of products                                        |
| Product StreamIDs                                         | ProductData         | 0 to N - 1          |                     | Strm ID             | N = CurrentProducts                                       |
| VLLE check for condenser product                          | VllecondenserCheck  |                     |                     | Int                 |                                                           |
| VLLE check flag                                           | ThermoClassVLLEFlg  |                     |                     | Int                 | 0 - No VLLE, 1 - VLLE                                     |
| Flag to check phase split on a tray with condenser thermo | VlleTrayChkFlag     |                     |                     | Int Vector          | Flag to check phase split on a tray with condenser thermo |
| Product definition vector                                 | ProdDefinition      |                     |                     | Int Vector          | 1 - Heel, 2 - Accumulator, 3 - Overhead                   |
| Equimolal-overflow flag                                   | EquiMolOverflowFlag |                     |                     | Int                 | 1 = Specified, 2 = not specified                          |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                     | Attribute Name                               | Index                                        | Units                                        | Type                                         | Description                                                  |
|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|--------------------------------------------------------------|
| Class = BatchDistil                          | Class = BatchDistil                          | Class = BatchDistil                          | Class = BatchDistil                          | Class = BatchDistil                          | Class = BatchDistil                                          |
| Condenser Specifications,Class = BatchDistil | Condenser Specifications,Class = BatchDistil | Condenser Specifications,Class = BatchDistil | Condenser Specifications,Class = BatchDistil | Condenser Specifications,Class = BatchDistil | Condenser Specifications,Class = BatchDistil                 |
| Condenser Option                             | CondenserTypeInput                           |                                              |                                              | Int                                          | 1 = Partial, 2 = Mixed, 3 = Bubble, 4 = fixed temp, 5 = DTBB |
| Condenser HX check                           | CondHXCheck                                  |                                              |                                              | Int                                          |                                                              |
| Tube passes                                  | CondHXTubePassIn                             |                                              |                                              | Int                                          | Tube Passes of Hx used as Condenser                          |
| Shell passes                                 | CondHxShellPassIn                            |                                              |                                              | Int                                          | Shell Passes of Hx used as Condenser                         |
| Condenser thermo method                      | ConThermoMethod                              |                                              |                                              | Int                                          |                                                              |
| Condenser temperature                        | CondenserTemperatu re                        |                                              | TEMP                                         | Real scalar                                  | Input condenser temperature                                  |
| Condenser limiting vapor fraction            | CondVapFracLimInput                          |                                              | FRAC                                         | Real scalar                                  | Input condenser limiting vapor fraction                      |
| Condenser temperature drop                   | CondenserTempDrop                            |                                              | TDIF                                         | Real scalar                                  | condenser temperature drop - Input                           |
| Condenser pressure                           | CondenserPressure                            |                                              | PRES                                         | Real scalar                                  | Condenser pressure - Input                                   |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name                              | Index                                       | Units                                       | Type                                        | Description                                     |
|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|-------------------------------------------------|
| Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                             |
| Condenser holdup                            | CondenserHoldup                             |                                             |                                             | Real scalar                                 | condenser holdup - Input                        |
| Condenser area                              | CondHxAreaIn                                |                                             | AREA                                        | Real scalar                                 | Area of Hx used as Condenser - Input            |
| U Value for Condenser                       | CondHxUvalueIn                              |                                             | HTCO                                        | Real scalar                                 | U Value of Hx used as Condenser                 |
| Ft Factor of Condenser                      | CondHxFtFactorIn                            |                                             |                                             | Real scalar                                 | Ft Factor of Hx used as Condenser               |
| condenser HX tolerance                      | HxConvergeTol                               |                                             |                                             | Real scalar                                 | condenser HX tolerance                          |
| condenser holdup Liquid L1                  | CondensL1Holdup                             |                                             |                                             | Real scala                                  | condenser holdup Liquid L1                      |
| condenser holdup Liquid L2                  | CondensL2Holdup                             |                                             |                                             | Real scalar                                 | condenser holdup Liquid L2                      |
| Reboiler Specifications,Class = BatchDistil | Reboiler Specifications,Class = BatchDistil | Reboiler Specifications,Class = BatchDistil | Reboiler Specifications,Class = BatchDistil | Reboiler Specifications,Class = BatchDistil | Reboiler Specifications,Class = BatchDistil     |
| Reboiler HX check                           | ReboilHXCheck                               |                                             |                                             | Int                                         |                                                 |
| Check for Heat media spec                   | ReboilerSpecFlag                            |                                             |                                             | Int Vector                                  | Index: check for Heat media spec                |
| Stream reference for reboiler charge        | ReboilerStreamRef                           |                                             |                                             | Int Vector                                  | Stream reference (StreamID) for reboiler charge |
| Area of Reboiler                            | ReboilHxAreaIn                              |                                             | AREA                                        | Real scalar                                 | Area of Hx used as Reboiler                     |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                   | Attribute Name                             | Index                                      | Units                                      | Type                                       | Description                                  |
|--------------------------------------------|--------------------------------------------|--------------------------------------------|--------------------------------------------|--------------------------------------------|----------------------------------------------|
| Class = BatchDistil                        | Class = BatchDistil                        | Class = BatchDistil                        | Class = BatchDistil                        | Class = BatchDistil                        | Class = BatchDistil                          |
| U Value of Reboiler                        | ReboilHxUvalueIn                           |                                            | HTCO                                       | Real scalar                                | U Value of Hx used as Reboiler               |
| Reboiler HX tolerance                      | ReboilConvergeTol                          |                                            |                                            | Real scalar                                | Reboiler HX tolerance                        |
| Rate of reboiler utility                   | ReboilerRateIn                             |                                            |                                            | Real vector                                | Rate of reboiler utility - Input             |
| Reboiler fluid pressure drop               | ReboilerPressDpIn                          |                                            | PDIF                                       | Real vector                                | Reboiler fluid pressure drop - Input         |
| Thermo method ID for ending stage          | StageThermoMethodI n                       |                                            |                                            | Int Vector                                 | Thermo method ID for ending stage            |
| Pressure profile data, Class = BatchDistil | Pressure profile data, Class = BatchDistil | Pressure profile data, Class = BatchDistil | Pressure profile data, Class = BatchDistil | Pressure profile data, Class = BatchDistil | Pressure profile data, Class = BatchDistil   |
| Top tray pressure                          | TopTrayPressure                            |                                            | PRES                                       | Real scalar                                | Top tray pressure - Input                    |
| Stillpot pressure                          | StillpotPressure                           |                                            | PRES                                       | Real scalar                                | Stillpot pressure - Input                    |
| Pressure drop per stage                    | PressureDropPerStg                         |                                            | PDIF                                       | Real scalar                                | pressure drop per stage - Input              |
| Pressure drop per column                   | PressureDropPerColu                        |                                            | PDIF                                       | Real scalar                                | pressure drop per column - Input             |
| Stage pressures                            | StagePressures                             |                                            | PRES                                       | Real vector                                | Stage Pressures (top down) - pressure values |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                               | Attribute Name                                         | Index                                                  | Units                                                  | Type                                                   | Description                                             |
|--------------------------------------------------------|--------------------------------------------------------|--------------------------------------------------------|--------------------------------------------------------|--------------------------------------------------------|---------------------------------------------------------|
| Class = BatchDistil                                    | Class = BatchDistil                                    | Class = BatchDistil                                    | Class = BatchDistil                                    | Class = BatchDistil                                    | Class = BatchDistil                                     |
| Stage liquid holdup specifications,Class = BatchDistil | Stage liquid holdup specifications,Class = BatchDistil | Stage liquid holdup specifications,Class = BatchDistil | Stage liquid holdup specifications,Class = BatchDistil | Stage liquid holdup specifications,Class = BatchDistil | Stage liquid holdup specifications,Class = BatchDistil  |
| Tray holdup                                            | TrayHoldup                                             |                                                        |                                                        | Real scalar                                            | tray holdup - Input                                     |
| UOM basis for holdups                                  | HoldupBasisInp                                         |                                                        |                                                        | Int                                                    | 1 = Molar, 2 = Weight, 3 = Liquid volume                |
| Stage Holdups                                          | StageHoldups                                           |                                                        |                                                        | Real vector                                            | Stage Holdups (top down) - holdup values                |
| Stop criteria data,Class = BatchDistil                 | Stop criteria data,Class = BatchDistil                 | Stop criteria data,Class = BatchDistil                 | Stop criteria data,Class = BatchDistil                 | Stop criteria data,Class = BatchDistil                 | Stop criteria data,Class = BatchDistil                  |
| Number of triggers in STOP statements                  | NumOfStopTriggers                                      |                                                        |                                                        | InT scalar                                             | Number of triggers in STOP statements                   |
| Maximum time stop criterion                            | MaxTime                                                |                                                        | TIME                                                   | Real scalar                                            | maximum time stop criterion                             |
| Minimum charge fraction stop criterion                 | MinChargeFractionInp                                   |                                                        | FRAC                                                   | Real scalar                                            | Minimum charge fraction stop criterion-input            |
| Stop trigger values                                    | StopTrigValue                                          |                                                        |                                                        | Real vector                                            |                                                         |
| Policy ID                                              | StopChgFracGoPSInp                                     |                                                        |                                                        | Int Vector                                             | Policy segment ID for GOTO associated with STOP CHGFRAC |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                         | Attribute Name      | Index               | Units               | Type                | Description                                                     |
|----------------------------------|---------------------|---------------------|---------------------|---------------------|-----------------------------------------------------------------|
| Class = BatchDistil              | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                             |
| Stop trigger basis               | StopTrigBasisInp    |                     |                     | Int Vector          | 1 = Molar, 2 = Weight, 3 = Liquid volume                        |
| UOM basis for change fraction    | ChgFracBasisInp     |                     |                     | Int                 | 1 = Molar, 2 = Weight, 3 = Liquid volume                        |
| Policy ID                        | StopTrigGoPolSegInp |                     |                     | Int Vector          | Policy segment ID for GOTO associated with stop trigger         |
| Stop trigger type                | StopTrigType        |                     |                     | Int Vector          | 4 - Amount, 5 - Fraction, 6 - Percent, 7 - PPM, 8 - Temperature |
| Stop trigger location index      | StopTrigLocation    |                     |                     | Int Vector          | 1 - Pot, 2 - top vapor, 3 - inst. Distillate, 4 - accumulator   |
| Stop trigger component index     | StopTrigCompIndex   |                     |                     | Int Vector          |                                                                 |
| Stop trigger 2nd component index | StopTrigCompIndex2  |                     |                     | Int Vector          |                                                                 |
| Stop trigger approach            | StopTrigApproach    |                     |                     | Int                 | 1 - from either                                                 |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name                              | Index                                       | Units                                       | Type                                        | Description                                                    |
|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|----------------------------------------------------------------|
| Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                                            |
| direction                                   |                                             |                                             |                                             | Vector                                      | direction, 2 - from above 3 - from below                       |
| Snapshot specifications,Class = BatchDistil | Snapshot specifications,Class = BatchDistil | Snapshot specifications,Class = BatchDistil | Snapshot specifications,Class = BatchDistil | Snapshot specifications,Class = BatchDistil | Snapshot specifications,Class = BatchDistil                    |
| Snapshot data flag                          | SnapInterdataFlag                           |                                             |                                             | Int                                         | Flag for creating file for snapshot Intermittant data          |
| Policy ID flag                              | SnapdataPolicyID                            |                                             |                                             | Int                                         | Policy ID for which Snapshot data is selected - input          |
| Storage type flag                           | SnapTypeFlag                                |                                             |                                             | Int                                         | Flag for tpye of storeage for snapshot(average/ end of policy) |
| Data file name                              | DataFileName                                |                                             |                                             | Int                                         | File name for data access of trend and snap shots              |
| Time to begin saving                        | DataTimeStart                               |                                             | TIME                                        | Real scalar                                 | Time to begin saving                                           |
| Time to end saving                          | DataTimeEnd                                 |                                             | TIME                                        | Real scalar                                 | Time to end saving                                             |
| Frequency to end saving                     | DataTimeFreq                                |                                             | TIME                                        | Real scalar                                 | Frequency to end saving                                        |
| Names of the input save objects             | SaveObjNameIn                               |                                             |                                             | Int Vector                                  | Names of the input save objects                                |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name                              | Index                                       | Units                                       | Type                                        | Description                                                               |
|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------------------------------------|
| Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                         | Class = BatchDistil                                                       |
| Trend graph flag                            | TrendInterdataFlag                          |                                             |                                             | Int                                         | Flag for creating file for trend graph Intermittant data                  |
| Operational Policy data,Class = BatchDistil | Operational Policy data,Class = BatchDistil | Operational Policy data,Class = BatchDistil | Operational Policy data,Class = BatchDistil | Operational Policy data,Class = BatchDistil | Operational Policy data,Class = BatchDistil                               |
| Number of policy segments                   | NumOfPolicySegment s                        |                                             |                                             | Int scalar                                  | Number of policy segments                                                 |
| Policy segment ID                           | PolSegID                                    |                                             |                                             | Int Vector                                  | Policy segment ID                                                         |
| Policy segment sequential flag              | PolSegSequenFlag                            |                                             |                                             | Int Vector                                  | 0 - not sequential, 1 - sequential                                        |
| Policy segment use indicator                | PolSegUseInp                                |                                             |                                             | Int Vector                                  | 1 = Single, 2 = Multiple                                                  |
| Policy ID                                   | PolStartWithSegID                           |                                             |                                             | Int Vector                                  | Policy segment ID for WITH associated with policy START                   |
| Policy ID                                   | PolStartPendedSegID                         |                                             |                                             | Int Vector                                  | Policy segment ID for PENDED associated with policy START                 |
| Policy start incidence matrix               | PolStartIncidence                           |                                             |                                             | Int Vector                                  |                                                                           |
| Position of first trigger                   | PolStartTriggerOff                          |                                             |                                             | Int Vector                                  | Position in policy start trigger vector of first trigger for given policy |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                          | Attribute Name      | Index               | Units               | Type                | Description                                                               |
|-----------------------------------|---------------------|---------------------|---------------------|---------------------|---------------------------------------------------------------------------|
| Class = BatchDistil               | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                                       |
|                                   |                     |                     |                     |                     | segment                                                                   |
| Number triggers in POLICY STARTs  | NumOfStartTriggers  |                     |                     | Int scalar          | Number triggers in POLICY STARTs                                          |
| Start trigger basis               | StartTrigBasisInp   |                     |                     | Int Vector          | 1 = Molar, 2 = Weight, 3 = Liquid volume                                  |
| Start trigger values              | StartTrigValue      |                     |                     | Real vector         |                                                                           |
| Start trigger type                | StartTrigType       |                     |                     | Real vector         | 2 - time, 4 - Amount, 5 - Fraction, 6 - Percent, 7 - PPM, 8 - temperature |
| Start trigger location index      | StartTrigLocation   |                     |                     | Real vector         | 1 - Pot, 2 - top vapor, 3 - inst. Distillate, 4 - accumulator             |
| Start trigger component index     | StartTrigCompIndex  |                     |                     | Real vector         |                                                                           |
| Start trigger 2nd component index | StartTrigCompIndex2 |                     |                     | Real vector         |                                                                           |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                          | Attribute Name      | Index               | Units               | Type                | Description                                                                                                                     |
|---------------------------------------------------|---------------------|---------------------|---------------------|---------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Class = BatchDistil                               | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                                                                                             |
| Start trigger approach direction                  | StartTrigApproach   |                     |                     | Real vector         | 1 - from either direction, 2 - from above 3 - from below                                                                        |
| Start trigger policy segment                      | StartTrigPolSeg     |                     |                     | Real vector         | Policy segment (psn) in which start trigger occurs                                                                              |
| Ordinal number of start trigger in policy segment | StartTrigSeqInPol   |                     |                     | Real vector         |                                                                                                                                 |
| Total number of charges                           | NumOfCharges        |                     |                     | Int scalar          | Total number of charges                                                                                                         |
| Charge Type                                       | ChargeType          |                     |                     | Int Vector          | 1 - Only amount given, 2- Only rate given, 3 - Amount and rate given, 4 - Amount and duration given 5 - rate and duration given |
| Charge incidence matrix                           | ChargeIncidence     |                     |                     | Int Vector          |                                                                                                                                 |
| Charge ID                                         | ChargeIDInp         |                     |                     | Int Vector          | Charge ID - input                                                                                                               |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                            | Attribute Name        | Index               | Units               | Type                | Description                              |
|-------------------------------------|-----------------------|---------------------|---------------------|---------------------|------------------------------------------|
| Class = BatchDistil                 | Class = BatchDistil   | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                      |
| Stream reference for charge         | ChargeStreamRef       |                     |                     | Int Vector          | Stream reference (StreamID) for charge   |
| Destination stage number for charge | ChargeStage           |                     |                     | Int Vector          | Destination stage number for charge      |
| Charge amount UOM basis             | ChargeAmountBasisIn p |                     |                     | Int Vector          | 1 = Molar, 2 = Weight, 3 = Liquid volume |
| Charge rate UOM basis               | ChargeRateBasisInp    |                     |                     | Int Vector          | 1 = Molar, 2 = Weight, 3 = Liquid volume |
| Amount of charge                    | ChargeAmount          |                     |                     | Real vector         |                                          |
| Rate of charge                      | ChargeRateInput       |                     |                     | Real vector         | Rate of charge - input                   |
| Charge duration                     | ChargeDurationInput   |                     | TIME                | Real vector         | Charge duration - input                  |
| Total number of draws               | NumOfDraws            |                     |                     | InT scalar          | Total number of draws                    |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                          | Attribute Name      | Index               | Units               | Type                | Description                                                                                                                     |
|-----------------------------------|---------------------|---------------------|---------------------|---------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Class = BatchDistil               | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                                                                                             |
| Draw Type                         | DrawType            |                     |                     | Int Vector          | 1 - Only amount given, 2- Only rate given, 3 - Amount and rate given, 4 - Amount and duration given 5 - rate and duration given |
| Product stream reference for draw | DrawProdStreamRef   |                     |                     | Int Vector          | Product stream reference (StreamID) for draw                                                                                    |
| Source stage number for draw      | DrawStageInp        |                     |                     | Int Vector          | Source stage number for draw - input                                                                                            |
| Draw amount UOM basis             | DrawAmountBasisInp  |                     |                     | Int Vector          | 1 = Molar, 2 = Weight, 3 = Liquid volume                                                                                        |
| Draw rate UOM basis               | DrawRateBasisInp    |                     |                     | Int Vector          | 1 = Molar, 2 = Weight, 3 = Liquid volume                                                                                        |
| Draw incidence matrix             | DrawIncidence       |                     |                     | Int Vector          |                                                                                                                                 |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                            | Attribute Name        | Index               | Units               | Type                | Description                                                  |
|-------------------------------------|-----------------------|---------------------|---------------------|---------------------|--------------------------------------------------------------|
| Class = BatchDistil                 | Class = BatchDistil   | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                          |
| Flag for draw from accumulator      | DrawAccumFlag         |                     |                     | Int Vector          | 0 - not specified, 1 - specified                             |
| Amount of draw                      | DrawAmount            |                     |                     | Real vector         | Amount of draw                                               |
| Rate of draw                        | DrawRateInput         |                     |                     | Real vector         | Rate of draw - input                                         |
| Draw duration                       | DrawDurationInput     |                     | TIME                | Real vector         | Draw duration - input                                        |
| Number triggers in POLICY RUNUNTILs | NumOfRunUntlTrigger s |                     |                     | Int scalar          | Number triggers in POLICY RUNUNTILs                          |
| Rununtil trigger basis              | RunuTrigBasisInp      |                     |                     | Int Vector          | 1 = Molar, 2 = Weight, 3 = Liquid volume                     |
| Policy ID                           | RunuTrigGoPolSegIn p  |                     |                     | Int Vector          | Policy segment ID for GOTO associated with rununtill trigger |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                             | Attribute Name      | Index               | Units               | Type                | Description                                                                         |
|--------------------------------------|---------------------|---------------------|---------------------|---------------------|-------------------------------------------------------------------------------------|
| Class = BatchDistil                  | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                                                 |
| Rununtil trigger values              | RunuTrigValue       |                     |                     | Real vector         |                                                                                     |
| Rununtil trigger type                | RunuTrigType        |                     |                     | Int vector          | 2 - time, 3 - DTIME 4 - Amount, 5 - Fraction, 6 - Percent, 7 - PPM, 8 - temperature |
| Rununtil trigger location index      | RunuTrigLocation    |                     |                     | Int vector          | 1 - Pot, 2 - top vapor, 3 - inst. Distillate, 4 - accumulator                       |
| Rununtil trigger component index     | RunuTrigCompIndex   |                     |                     | Int vector          |                                                                                     |
| Rununtil trigger 2nd component index | RunuTrigCompIndex2  |                     |                     | Int vector          |                                                                                     |
| Rununtil trigger approach direction  | RunuTrigApproach    |                     |                     | Int vector          | 1 - from either direction, 2 - from above 3 - from below                            |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                              | Attribute Name       | Index               | Units               | Type                | Description                        |
|-------------------------------------------------------|----------------------|---------------------|---------------------|---------------------|------------------------------------|
| Class = BatchDistil                                   | Class = BatchDistil  | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                |
| Policy segment (psn) in which rununtil trigger occurs | RunuTrigPolSeg       |                     |                     | Int vector          |                                    |
| Ordinal number of rununtil trigger in policy segment  | RunuTrigSeqInPol     |                     |                     | Int vector          |                                    |
| RunUntil incidence matrix                             | RunUntilIncidence    |                     |                     | Int vector          |                                    |
| UOM for top vapor rate                                | TopVapRateUOMBasi s  |                     |                     | Int Vector          | 1 = Mole, 2 = WT, 3 = LV, 4 = GV   |
| UOM for ditillate                                     | DistilRateUOMBasis   |                     |                     | Int Vector          | 1 = Mole, 2 = WT, 3 = LV, 4 = GV   |
| Number of specs in POLICY DISTILLs                    | NumOfPolDistillSpecs |                     |                     | Int scalar          | Number of specs in POLICY DISTILLs |
| Distill occurrence vector                             | DistilOccurrence     |                     |                     | Int Vector          | 0 - not present, 1 - present       |
| Distill incidence matrix                              | DistilIncidence      |                     |                     | Int Vector          |                                    |

| Table B.22A Batch Distillation Unit Operation Input Data Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index) Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index) - Property   | Table B.22A Batch Distillation Unit Operation Input Data Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index) Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index) - Attribute Name   | Table B.22A Batch Distillation Unit Operation Input Data Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index) Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index) - Index   | Table B.22A Batch Distillation Unit Operation Input Data Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index) Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index) - Units   | Table B.22A Batch Distillation Unit Operation Input Data Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index) Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index) - Type   | Table B.22A Batch Distillation Unit Operation Input Data Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index) Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index) - Description         |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Class = BatchDistil                                                                                                                                                                                                      | Class = BatchDistil                                                                                                                                                                                                            | Class = BatchDistil                                                                                                                                                                                                   | Class = BatchDistil                                                                                                                                                                                                   | Class = BatchDistil                                                                                                                                                                                                  | Class = BatchDistil                                                                                                                                                                                                               |
| Distill spec type                                                                                                                                                                                                        | DistilSpecType                                                                                                                                                                                                                 |                                                                                                                                                                                                                       |                                                                                                                                                                                                                       | Int Vector                                                                                                                                                                                                           | 1 - top vapor rate 2 - distillate rate 3 - reflux ratio 4 - prInt Interval 5 - step size 6 - max. step size 7 - error tolerance 8 - liquid1 dist. Rate 9 - liquid2 dist. Rate 10 - liquid1 reflux ratio 11 - liquid2 reflux ratio |
| Distill spec values                                                                                                                                                                                                      | DistilSpecValue                                                                                                                                                                                                                |                                                                                                                                                                                                                       |                                                                                                                                                                                                                       | Real vector                                                                                                                                                                                                          | Distill spec values                                                                                                                                                                                                               |
| Controller incidence flag                                                                                                                                                                                                | ControllerIncidence                                                                                                                                                                                                            |                                                                                                                                                                                                                       |                                                                                                                                                                                                                       | InT Vector                                                                                                                                                                                                           | 0 - not specified 1 - specified                                                                                                                                                                                                   |
| Controller spec UOM basis                                                                                                                                                                                                | ControlSpecBasisInp                                                                                                                                                                                                            |                                                                                                                                                                                                                       |                                                                                                                                                                                                                       | Int Vector                                                                                                                                                                                                           | 1 = Molar, \2 = Weight, 3 = Liquid volume                                                                                                                                                                                         |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name       | Index               | Units               | Type                | Description                                                |
|---------------------------------------------|----------------------|---------------------|---------------------|---------------------|------------------------------------------------------------|
| Class = BatchDistil                         | Class = BatchDistil  | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                                        |
| Controller - stage for specified variable   | ControlStage         |                     |                     | Int Vector          | Controller - stage for specified variable                  |
| Controller component number codes           | ControlCompNums      |                     |                     | Int Vector          | Controller component number codes                          |
| Controller component number incidence       | ControlCompNumInci d |                     |                     | Int Vector          |                                                            |
| Controller vary type                        | ControlVaryType      |                     |                     | Int Vector          | 1 = reflux ratio, 2 = distillate rate                      |
| Controller spec type                        | ControlSpecType      |                     |                     | Int Vector          | 1 - Temperature 2 - DTEMP 3 - Fraction 4 - Percent 5 - PPM |
| Specified value for controller              | ControlSpecValue     |                     |                     | Real vector         | Specified value for controller                             |
| Controller - min. value for varied variable | ControlMinVary       |                     |                     | Real vector         | Controller - min. value for varied variable                |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                    | Attribute Name      | Index               | Units               | Type                | Description                                    |
|---------------------------------------------|---------------------|---------------------|---------------------|---------------------|------------------------------------------------|
| Class = BatchDistil                         | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                            |
| Controller - max. value for varied variable | ControlMaxVary      |                     |                     | Real vector         | Controller - max. value for varied variable    |
| Controller gain                             | ControllerGainInp   |                     |                     | Real vector         | Controller gain - input                        |
| Number of comp.numbers in controller specs  | NumOfControllerCnos |                     |                     | Int scalar          | Number of comp.numbers in controller specs     |
| Check for coolant spec                      | CoolantSpecFlag     |                     |                     | Int Vector          | Index: check for coolant spec                  |
| Stream reference for Coolent charge         | CoolantStreamRef    |                     |                     | InT Vector          | Stream reference (StreamID) for Coolent charge |
| Rate of coolant                             | CoolantRateIn       |                     |                     | Real vector         | Rate of coolant - input                        |
| coolant Pressure drop                       | CoolantPressDpIn    |                     | PDIF                | Real vector         | coolant Pressure drop - input                  |
| UOM for cooling stream                      | CoolantstrmBasis    |                     |                     | Int Vector          | 1 = Mole, 2 = WT, 3 = LV, 4 = GV               |
| UOM for heating stream                      | HeatingstrmBasis    |                     |                     | Int Vector          | 1 = Mole, 2 = WT, 3 = LV, 4 = GV               |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                              | Attribute Name      | Index               | Units               | Type                | Description                                     |
|---------------------------------------|---------------------|---------------------|---------------------|---------------------|-------------------------------------------------|
| Class = BatchDistil                   | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil | Class = BatchDistil                             |
| Product ID                            | EndcutProduct       |                     |                     | Int Vector          | Product stream reference (Stream ID) for endcut |
| selection of Liquid phase for End cut | EndcutLiqphase      |                     |                     | Int Vector          | 0 = both L1 & L2, 1 = L1, 2 = L2                |
| Endcut incidence flag                 | EndcutIncidence     |                     |                     | Int Vector          | 0 - not specified 1 - specified                 |
| Policy segment ID for GOTO            | GoPolSegInput       |                     |                     | Int Vector          | Policy segment ID for GOTO                      |
| Policy GoTo incidence flag            | GoToIncidence       |                     |                     | Int Vector          | 0 - not specified 1 - specified                 |
| Check for policy pressure time        | PressTimeCheck      |                     |                     | Int Vector          | Index: check for policy pressure time           |
| Check for policy pressure             | IndexSegPress       |                     |                     | Int Vector          | Index: check for policy pressure                |
| condenser pressure for policy         | CondenserPolyPress  |                     | PRES                | Real vector         | condenser pressure for policy                   |
| top tray pressure for policy          | TopTrayPolyPress    |                     | PRES                | Real vector         | top tray pressure for policy                    |
| stillpot pressure for policy          | StillpotPolyPress   |                     | PRES                | Real vector         | stillpot pressure for policy                    |
| pressure drop per                     | PolyPressDropPerStg |                     | PDIF                | Real                | pressure drop per                               |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                                | Attribute Name                                      | Index                                               | Units                                               | Type                                                | Description                                         |
|---------------------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|
| Class = BatchDistil                                     | Class = BatchDistil                                 | Class = BatchDistil                                 | Class = BatchDistil                                 | Class = BatchDistil                                 | Class = BatchDistil                                 |
| stage for policy                                        |                                                     |                                                     |                                                     | vector                                              | stage for policy                                    |
| pressure drop per column for policy                     | PolyPressDropPerCol                                 |                                                     | PDIF                                                | Real vector                                         | pressure drop per column for policy                 |
| Stage Pressures - pressure values                       | StagePOLYPressures                                  |                                                     | PRES                                                | Real vector                                         | Stage Pressures (top down) - pressure values        |
| Time for pressure change from the previous policy value | PressTimePeriod                                     |                                                     | TIME                                                | Real vector                                         |                                                     |
| Calculation method data,Class = BatchDistil             | Calculation method data,Class = BatchDistil         | Calculation method data,Class = BatchDistil         | Calculation method data,Class = BatchDistil         | Calculation method data,Class = BatchDistil         | Calculation method data,Class = BatchDistil         |
| Integration method indicator                            | IntegMethodInp                                      |                                                     |                                                     | Int                                                 | 1 = SIT, 2 = LSODA                                  |
| Starting Integration step size                          | IntegStepSizeInp                                    |                                                     |                                                     | Real scalar                                         | starting Integration step size - input              |
| Integration max. step size                              | IntegMaxStepSizeInp                                 |                                                     |                                                     | Real scalar                                         | Integration max. step size - input                  |
| Integration error tolerance                             | IntrorTolInp                                        |                                                     |                                                     | Real scalar                                         | Integration error tolerance - input                 |
| Liquid density calculation data,Class = BatchDistil     | Liquid density calculation data,Class = BatchDistil | Liquid density calculation data,Class = BatchDistil | Liquid density calculation data,Class = BatchDistil | Liquid density calculation data,Class = BatchDistil | Liquid density calculation data,Class = BatchDistil |
| Liquid Density Calculation Indicator                    | LiqDensityCalcInp                                   |                                                     |                                                     | Int                                                 | 1 = rigorous, 2 = shortcut                          |

## Table B.22A Batch Distillation Unit Operation Input Data

Read an attribute: BatchDistil Object.GetAttribute(AttributeName, Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName, Index)

| Property                                      | Attribute Name                          | Index                                   | Units                                   | Type                                    | Description                                           |
|-----------------------------------------------|-----------------------------------------|-----------------------------------------|-----------------------------------------|-----------------------------------------|-------------------------------------------------------|
| Class = BatchDistil                           | Class = BatchDistil                     | Class = BatchDistil                     | Class = BatchDistil                     | Class = BatchDistil                     | Class = BatchDistil                                   |
| Reference temperature for volume calculations | RefTempForVolumeInp                     |                                         | TEMP                                    | Real scalar                             | reference temperature for volume calculations - input |
| Output options data,Class = BatchDistil       | Output options data,Class = BatchDistil | Output options data,Class = BatchDistil | Output options data,Class = BatchDistil | Output options data,Class = BatchDistil | Output options data,Class = BatchDistil               |
| PrInt level                                   | PrIntLevelInput                         |                                         |                                         | Int                                     | 1 = none, 2 = events, 3 = all                         |
| Time step (DTIME) for PRINT                   | PrIntTimeStep                           |                                         | TIME                                    | Real scalar                             | time step for PRINT                                   |
| Start time for PRINT                          | PrIntStartTime                          |                                         | TIME                                    | Real scalar                             | start time for PRINT                                  |
| End time for PRINT                            | PrIntEndTime                            |                                         | TIME                                    | Real scalar                             | end time for PRINT                                    |
| Batch cycle time,Class = BatchDistil          | Batch cycle time,Class = BatchDistil    | Batch cycle time,Class = BatchDistil    | Batch cycle time,Class = BatchDistil    | Batch cycle time,Class = BatchDistil    | Batch cycle time,Class = BatchDistil                  |
| Batch cycle time                              | BatchCycleTime                          |                                         | TIME                                    | Real scalar                             | batch cycle time - Input                              |
