# Appendix B: Pro II Object Reference: Column Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 252-278. Docling detected 27 table(s) in this section.

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                             | Attribute Name                  | Index                           | Units                           | Type                            | Description                                                                                                               |
|--------------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| Column Input Data                    | Column Input Data               | Column Input Data               | Column Input Data               | Column Input Data               | Column Input Data                                                                                                         |
| Documentation, Class = ColumnIn      | Documentation, Class = ColumnIn | Documentation, Class = ColumnIn | Documentation, Class = ColumnIn | Documentation, Class = ColumnIn | Documentation, Class = ColumnIn                                                                                           |
| Descriptive name                     | UnitName                        |                                 |                                 | Char                            | 40 char max                                                                                                               |
| Parameter, Class = ColumnIn          | Parameter, Class = ColumnIn     | Parameter, Class = ColumnIn     | Parameter, Class = ColumnIn     | Parameter, Class = ColumnIn     | Parameter, Class = ColumnIn                                                                                               |
| Side or main                         | ColumnType                      |                                 |                                 | Int                             | 0 - Main Column 3 - Side Column                                                                                           |
| Number of trays                      | NumberOfTrays                   |                                 |                                 |                                 |                                                                                                                           |
| Solution method                      | CalculationMethod               |                                 |                                 | Int                             | 1 - Sure Method 2 - not used in PRO/II 3 - IO, Enhanced IO 4 - Chemdist , Liquid/liquid extraction, Reactive distillation |
| Maximum number of iterations allowed | ColMaxIter                      |                                 |                                 | Int                             |                                                                                                                           |
| Error increase factor                | MaxErrorCheckRa tio             |                                 |                                 | Real                            |                                                                                                                           |
| Damping                              | DampingFactor                   |                                 |                                 | Real                            |                                                                                                                           |
| SURE method stop level               |                                 |                                 |                                 | Int                             |                                                                                                                           |
| Component averaging level            | CompositionAvera ging           |                                 |                                 | Int                             |                                                                                                                           |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                | Attribute Name          | Index                   | Units                   | Type                    | Description                                                                                                 |
|-------------------------|-------------------------|-------------------------|-------------------------|-------------------------|-------------------------------------------------------------------------------------------------------------|
| SURE key component      | KeyComponent            |                         |                         | Comp ID                 |                                                                                                             |
| Freewater flag          | FreeWaterFlag           |                         |                         | Int                     | 0 - water can be decanted only on the top tray or condenser 1 - free water can exist anywhere in the column |
| Cutoff factor           | CutoffErrorSum          |                         |                         |                         |                                                                                                             |
| Simulation Stop Flag    | COLSTOPMAX              |                         |                         | Int                     |                                                                                                             |
| Feeds, Class = ColumnIn | Feeds, Class = ColumnIn | Feeds, Class = ColumnIn | Feeds, Class = ColumnIn | Feeds, Class = ColumnIn | Feeds, Class = ColumnIn                                                                                     |
| Number of feeds         | CurrentFeeds            |                         |                         | Int                     | Number of feeds, including returns from side columns.                                                       |
| Feed StreamIDs          | FeedData                | 0 to NF - 1             |                         | Strm ID                 | NF=CurrentFeeds                                                                                             |
| Feed tray numbers       | FeedTrays               | 0 to NF - 1             |                         | Int                     |                                                                                                             |
| Feed separate flag      | FeedSeparateFlag        |                         |                         | Int                     | 0 - Feeds are not separated 1 - Feeds are separated, vapor into the tray above                              |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                   | Attribute Name             | Index                      | Index                      | Units                      | Type                       | Type                       | Description                | Description                                                                                                                                                                                                                                                                 |
|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Products, Class = ColumnIn | Products, Class = ColumnIn | Products, Class = ColumnIn | Products, Class = ColumnIn | Products, Class = ColumnIn | Products, Class = ColumnIn | Products, Class = ColumnIn | Products, Class = ColumnIn | Products, Class = ColumnIn                                                                                                                                                                                                                                                  |
| Number of products         | CurrentProducts            | CurrentProducts            |                            |                            |                            | Int                        | Int                        |                                                                                                                                                                                                                                                                             |
| Product StreamIDs          | ProductData                | ProductData                | 0 to NP - 1                | 0 to NP - 1                |                            | Strm ID                    | Strm ID                    | NP =CurrentProducts                                                                                                                                                                                                                                                         |
| Product tray numbers       | ProdTrays                  | ProdTrays                  | 0 to NP - 1                | 0 to NP - 1                |                            | Int                        | Int                        |                                                                                                                                                                                                                                                                             |
| Product type               | ProdType                   | ProdType                   | 0 to NP - 1                | 0 to NP - 1                |                            | Int                        | Int                        | 1 - vapor draw 2 - liq draw 3 - overhead vapor (partial condenser type) 4 - overhead liquid (total condenser type) 5 - bottoms 6 - water decant 11 - L1 total draw 12 - L2 total draw 13 - L1 partial draw 14 - L2 partial draw 15 - L1 overhead prod 16 - L2 overhead prod |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                   | Attribute Name        | Index                 | Index        | Units        | Type   | Type      | Description   | Description                                                        |
|--------------------------------------------|-----------------------|-----------------------|--------------|--------------|--------|-----------|---------------|--------------------------------------------------------------------|
| Product rate estimates                     | ProdRateEstimates     | ProdRateEstimates     | 0 to NP - 1  | 0 to NP - 1  |        | Real      | Real          |                                                                    |
| Basis for product estimates                | ProdRateBasis         | ProdRateBasis         | 0 to NP - 1  | 0 to NP - 1  |        | Int 1 2   | Int 1 2       | - Mole - Weight 3 - Standard liquid volume 4 - Standard gas volume |
| Number of pseudo- products                 | NumberOfTflowStrea ms | NumberOfTflowStrea ms |              |              |        | Int       | Int           | Does not include pseudostreams related to thermosiphon reboilers   |
| Tray number for pseudo-products            | TFlowTrayNum          | TFlowTrayNum          | 0 to NPs - 1 | 0 to NPs - 1 |        | Int       | Int           | NPs = NumberOfTflowStr eams                                        |
| Pseudo-products ids                        | TFlowStreamIDs        | TFlowStreamIDs        | 0 to NPs - 1 | 0 to NPs - 1 |        | Stream ID | Stream ID     |                                                                    |
| Net or total flow flag for pseudo-products | TFlowNetOrTotalFlag   | TFlowNetOrTotalFlag   | 0 to NPs - 1 | 0 to NPs - 1 |        | InT 0     | InT 0         | - Net flow 1 - Total flow                                          |
| Phase flag for pseudo-products             | TFlowPhaseFlag        | TFlowPhaseFlag        | 0 to NPs - 1 | 0 to NPs - 1 |        | InT       | InT           | 1 - Vapor 2 - Liquid                                               |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                 | Attribute Name              | Index                       | Units                       | Type                        | Description                                                                                                        |
|------------------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|--------------------------------------------------------------------------------------------------------------------|
| Condenser, Class = ColumnIn              | Condenser, Class = ColumnIn | Condenser, Class = ColumnIn | Condenser, Class = ColumnIn | Condenser, Class = ColumnIn | Condenser, Class = ColumnIn                                                                                        |
| Condenser flag                           | CondenserType               |                             |                             | Int                         | 0 - No condenser 1 - Partial 2 - Mixed phase 3 - Bubble point 4 - Fixed temperature 5 - Degrees below bubble point |
| Condenser pressure                       | CondenserPressure           |                             | PRES                        | Real                        |                                                                                                                    |
| Condenser temperature                    | CondenserTemperatur e       |                             | TEMP                        | Real                        |                                                                                                                    |
| Condenser temperature below bubble point | CondenserTempDrop           |                             | TDIF                        | Real                        |                                                                                                                    |
| Estimated condenser temperature          | CondenserTempEst            |                             | TEMP                        | Real                        |                                                                                                                    |
| Reboiler, Class = ColumnIn               | Reboiler, Class = ColumnIn  | Reboiler, Class = ColumnIn  | Reboiler, Class = ColumnIn  | Reboiler, Class = ColumnIn  | Reboiler, Class = ColumnIn                                                                                         |
| Reboiler present flag                    | ReboilerType                |                             |                             | Int                         | 0 - no reboilers 2 - reboiler present                                                                              |
| Thermosiphon reboiler flag               | ThermosiphonRebFlag         |                             |                             | Int                         | 0 (or null) - No thermosiphon reboilers present (could be kettle reboilers, or could                               |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                 | Attribute Name        | Index   | Units   | Type      | Description                                                                                         |
|----------------------------------------------------------|-----------------------|---------|---------|-----------|-----------------------------------------------------------------------------------------------------|
|                                                          |                       |         |         |           | be no reboilers) 1 - Thermosiphon reboilers without baffles 2 - Thermosiphon reboilers with baffles |
| StreamID of thermosiphon reboiler feed                   | ThermoSRebFeed        |         |         | Stream ID |                                                                                                     |
| Thermosiphon reboiler rate specification                 | ThermoSRebRateSpec    |         |         | Real      |                                                                                                     |
| Thermosiphon reboiler rate specification basis           | ThermoSRebRateBasi s  |         |         | Int       | 1 - Molar 2 - Weight 3 - Liquid volume                                                              |
| Thermosiphon reboiler rate estimate on a molar basis     | ThermoSRebRateEst     |         |         | Real      |                                                                                                     |
| StreamID of thermosiphon reboiler vapor product          | ThermoSRebVapProd     |         |         | Stream ID |                                                                                                     |
| Thermosiphon reboiler vapor fraction specification       | ThermoSRebVapFraSp ec |         |         | Real      |                                                                                                     |
| Thermosiphon reboiler vapor fraction specification basis | ThermoSRebVFracBas is |         |         | Int       | 1 - Molar 2 - Weight 3 - Liquid volume                                                              |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                       | Attribute Name                               | Index                                        |                                              | Units                                        | Type                                         |                                              | Description                                  |
|----------------------------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|
| Thermosiphon reboiler vapor fraction estimate on a molar basis | ThermoSRebVapFraEs t                         | ThermoSRebVapFraEs t                         |                                              |                                              | Real                                         | Real                                         |                                              |
| StreamID of thermosiphon reboiler liquid product               | ThermoSRebLiqProd                            | ThermoSRebLiqProd                            |                                              |                                              | Stream ID                                    | Stream ID                                    |                                              |
| Thermosiphon reboiler liquid fraction specification            | ThermoSRebLiqFraS pec                        | ThermoSRebLiqFraS pec                        |                                              |                                              | Real                                         | Real                                         |                                              |
| Thermosiphon reboiler temperature specification                | ThermoSRebTempSpe c                          | ThermoSRebTempSpe c                          |                                              |                                              | Real                                         | Real                                         |                                              |
| Thermosiphon reboiler temperature rise specification           | ThermoSRebDTSpec                             | ThermoSRebDTSpec                             |                                              | TDIF                                         | Real                                         | Real                                         |                                              |
| Heating and Cooling Duties, Class = ColumnIn                   | Heating and Cooling Duties, Class = ColumnIn | Heating and Cooling Duties, Class = ColumnIn | Heating and Cooling Duties, Class = ColumnIn | Heating and Cooling Duties, Class = ColumnIn | Heating and Cooling Duties, Class = ColumnIn | Heating and Cooling Duties, Class = ColumnIn | Heating and Cooling Duties, Class = ColumnIn |
| Number of heating or cooling duties not including heat leak    | NumberOfHeaters                              |                                              |                                              |                                              | Int                                          |                                              |                                              |
| Input duty value (estimate or spec)                            | HeaterDuties                                 | 0 to NH - 1                                  | DUTY                                         |                                              | Real                                         | NH = NumberOfHeaters                         | NH = NumberOfHeaters                         |
| Heater name                                                    | HeaterNames                                  | 0 to NH - 1                                  |                                              |                                              | Char                                         |                                              |                                              |
| Heater number                                                  | HeaterNumber                                 | 0 to NH - 1                                  |                                              |                                              | Int                                          | HeaterNumber = Index + 1                     | HeaterNumber = Index + 1                     |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                  | Attribute Name              | Index                       | Units                       | Type                        | Description                                                                                                                                                                                           |
|-------------------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pumparound number corresponding to heater | HeaterPANumber              | 0 to NH - 1                 |                             | Int                         | 0 - Not attached to a pumparound                                                                                                                                                                      |
| Heater attached to a pumparound flag      | HeaterRegOrPAFla g          | 0 to NH - 1                 |                             | Int                         | 1 - Not attached to a pumparound 2 - Attached to a pumparound                                                                                                                                         |
| Heater tray number                        | HeaterTrayNumber            | 0 to NH - 1                 |                             | Int                         |                                                                                                                                                                                                       |
| Heater fixed or vary flag                 | HeaterVarFixDtyFl ag        | 0 to NH - 1                 |                             | Int                         | 0 - Not varied 1 - Varied                                                                                                                                                                             |
| Heat Leak, Class = ColumnIn               | Heat Leak, Class = ColumnIn | Heat Leak, Class = ColumnIn | Heat Leak, Class = ColumnIn | Heat Leak, Class = ColumnIn | Heat Leak, Class = ColumnIn                                                                                                                                                                           |
| Use heat gain/loss flag.                  | HeatLeakGainFlag            |                             |                             | Int                         | 0 - No heat leak or gain 1 - Heat leak or gain specified                                                                                                                                              |
| User specified heat gain/loss per tray    | HeatLeak                    | 0 1                         | to NT-                      | Real                        | NT = NumberOfTrays Contrary to the variable name, a positive value is heat gain to column. Only the trays with user specified values are populated with real values. The remaining interpolated trays |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                  | Attribute Name                       | Index                         | Units                         | Type                          | Description                                               |
|-----------------------------------------------------------|--------------------------------------|-------------------------------|-------------------------------|-------------------------------|-----------------------------------------------------------|
|                                                           |                                      |                               |                               |                               | are populated with "missing".                             |
| Heat gain/loss in condenser                               | HeatLeakGainCondens er               |                               |                               | Real                          |                                                           |
| Heat gain/loss in column excluding condenser and reboiler | HeatLeakGainColumn                   |                               |                               | Real                          |                                                           |
| Heat gain/loss per tray                                   | HeatLeakGainTray                     |                               |                               | Real                          |                                                           |
| Heat gain/loss in reboiler                                | HeatLeakGainReboiler                 |                               |                               | Real                          |                                                           |
| Pumparounds, Class = ColumnIn                             | Pumparounds, Class = ColumnIn        | Pumparounds, Class = ColumnIn | Pumparounds, Class = ColumnIn | Pumparounds, Class = ColumnIn | Pumparounds, Class = ColumnIn                             |
|                                                           | NumberOfPumparounds                  |                               |                               | Int                           |                                                           |
|                                                           | PumpAroundHeaterNum                  | 0 to PA -1                    |                               | Int                           | PA = NumberOfPump arounds                                 |
| Pumparound from tray number                               | PumpAroundTrayFrom                   | 0 to PA -1                    |                               | Int                           |                                                           |
| Pumparound too tray number                                | PumpAroundTrayTo                     | 0 to PA -1                    |                               | Int                           |                                                           |
| Pumparound draw phase                                     | PumpAroundPhase1 or PumpAroundPhase2 | 0 to PA -1                    |                               | Int                           | Both variables have the same meaning 1 - Vapor 2 - Liquid |
|                                                           | PumpAroundNames                      | 0 to PA                       |                               | Char                          |                                                           |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                          | Attribute Name       | Index      | Units   | Type   | Description                                                                                |
|-------------------------------------------------------------------|----------------------|------------|---------|--------|--------------------------------------------------------------------------------------------|
|                                                                   |                      | -1         |         |        |                                                                                            |
| Return temperature type flag                                      | PumpAroundTdTFlag    | 0 to PA -1 |         | Int    | 1 - Return temperature specified 2 - Temperature drop 3 - Return temperature not specified |
| The value of the specified return temperature or temperature drop | PumpAroundTempOrDT   | 0 to PA -1 |         | Real   |                                                                                            |
| Pumparound liquid fraction                                        | PumpAroundLiqFrac    | 0 to PA -1 |         | Real   |                                                                                            |
| Return stream liquid fraction specification basis                 | PumpAroundLFracBasis | 0 to PA -1 |         | Int    | 0 - Basis not given 1 - Mole 2 - Weight 3 - Liquid volume                                  |
| Pumparound rate                                                   | PumpAroundRate       | 0 to PA -1 |         | Real   |                                                                                            |
| Pumparound rate basis                                             | PumpAroundRateBasis  | 0 to PA -1 |         | Int    | 0 - Basis not given 1 - Mole 2 - Weight 3 - Liquid volume 4 - Gas volume                   |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                            | Attribute Name                      | Index                               | Units                               | Type                                | Description                                                                                         |
|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-----------------------------------------------------------------------------------------------------|
| Pumparound type flag                | PumpAroundType                      | 0 to PA -1                          | 0 to PA -1                          | Int                                 | 1 - Rate, temp/lfrac given 2 - Duty, temp/lfrac given 3 - Rate, duty given 13 - Rate given, no duty |
| Pumparound return pressure          | PumpAroundPressure                  |                                     |                                     | Real                                |                                                                                                     |
| Total pumparound type flag          | PumpAroundTotNormFlg                | 0 to PA -1                          | 0 to PA -1                          |                                     | 0 - Normal pumparound 1 - Total pumparound                                                          |
| Pressure Profile, Class = ColumnIn  | Pressure Profile, Class = ColumnIn  | Pressure Profile, Class = ColumnIn  | Pressure Profile, Class = ColumnIn  | Pressure Profile, Class = ColumnIn  | Pressure Profile, Class = ColumnIn                                                                  |
| Tray pressure                       | TrayPressures                       | 0 to NT -1                          | PRES                                | Real NT = NumberOfTrays             | Real NT = NumberOfTrays                                                                             |
| Top tray pressure                   | TopTrayPressure                     |                                     | PRES                                | Real                                | Real                                                                                                |
| Column pressure drop                | PressureDropPerColu                 |                                     | PDIF                                | Real                                | Real                                                                                                |
| Tray pressure crop                  | PressureDropPerTray                 |                                     | PDIF                                | Real                                | Real                                                                                                |
| Condenser pressure                  | CondenserPressure                   |                                     | PRES                                | Real                                | Real                                                                                                |
| Initial Estimates, Class = ColumnIn | Initial Estimates, Class = ColumnIn | Initial Estimates, Class = ColumnIn | Initial Estimates, Class = ColumnIn | Initial Estimates, Class = ColumnIn | Initial Estimates, Class = ColumnIn                                                                 |
| Estimate Model type                 | InitialEstimModel                   |                                     |                                     | Int                                 | 0 - None/Simple                                                                                     |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                  | Attribute Name      | Index      | Units   | Type   | Description 1 - Conventional 2 - Refining          |
|---------------------------|---------------------|------------|---------|--------|----------------------------------------------------|
| Condenser temperature     | CondenserTempEst    |            | TEMP    | Real   | 3 - Chemical 4 - Electrolyte                       |
| Top tray temperature      | TopTrayTempEst      |            | TEMP    | Real   |                                                    |
| Bottom tray temperature   | BottomTrayTempEst   |            | TEMP    | Real   |                                                    |
| Reboiler temperature      | ReboilerTrayTempEst |            | TEMP    | Real   |                                                    |
| Reflux ratio              | RefluxRatioEst      |            |         | Real   |                                                    |
| Reflux rate               | RefluxRateEst       |            |         | Real   |                                                    |
| Tray temperature          | TrayTempEstimates   | 0 to NT -1 | TEMP    | Real   | NT = NumberOfTrays                                 |
| Tray net vapor rate       | TrayNetVapRateEstim | 0 to NT -1 |         | Real   |                                                    |
| Basis for tray vapor rate | VapEstRateBasis     |            |         | Int    | 1 - Mole 2 - Weight 3 - Liquid volume 4 - Gas vol. |
| Tray net liquid rate      | TrayNetLiqRateEstim | 0 to NT -1 |         | Real   |                                                    |
| Basis for tray liquid     | LiqEstRateBasis     |            |         | Int    | 1 - Mole                                           |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                           | Attribute Name                                                 | Index         | Units   | Type     | Description                               |
|--------------------------------------------------------------------|----------------------------------------------------------------|---------------|---------|----------|-------------------------------------------|
| rate                                                               |                                                                |               |         |          | 2 - Weight 3 - Liquid volume 4 - Gas vol. |
| Number of trays for which vapor composition estimates are supplied | NumCestVTrays                                                  |               |         | Int      |                                           |
| Tray numbers for vapor composition estimates.                      | TrayNumsCestV                                                  | 0 to V - 1    |         | Int      | V=NumCestVTrays                           |
| Component Names                                                    | ComponentIds                                                   | 0 to NOC -    | 1       | Comp Ids | NOC = Number of components in simulation  |
| Mole fraction of component on tray vapor                           | CompDataCestV                                                  | 0 to V*NOC- 1 | FRAC    | Real     | See example below                         |
| Index for component cid on tray i                                  | NOC * j + k where TrayNumsCestV(j) = i and ComponentIds(k)=cid |               |         |          |                                           |

If:

Number of components = 10

NC4 is the 7 th component on the component list

Mole fraction of nC4 on tray 17 = 0.3

Tray 17 is the 4 th tray for which vapor compositions are given

Then:

NOC =10

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                                         | Attribute Name                                                  | Index        | Units   | Type   | Description                              |
|----------------------------------------------------------------------------------|-----------------------------------------------------------------|--------------|---------|--------|------------------------------------------|
| TrayNumsCestV(3) = ComponentIDs(6) = Index = 10 * 3 + 6 = 36 CompDataCestV(36) = | 17 nC4 0.3                                                      |              |         |        |                                          |
| Number of trays for which liquid composition estimates are supplied              | NumCestLTrays                                                   |              |         | Int    |                                          |
| Tray numbers for liquid composition estimates.                                   | TrayNumsCestL                                                   | 0 to L-1     |         | Int    | L=NumCestLTrays                          |
| Mole fraction of component on tray liquid                                        | CompDataCestL                                                   | 0 to L*NOC-1 | FRAC    | Real   | See example below                        |
| Index for component cid on tray i                                                | NOC * j + k where TrayNumsCestL(j) = i and ComponentIds(k)= cid |              |         | Int    | See example for vapor compositions above |
| Number of trays for which liquid(1) composition estimates are supplied           | NumCestL1Trays                                                  |              |         | Int    |                                          |
| Tray numbers for liquid(1) composition estimates.                                | TrayNumsCestL1                                                  | 0 to L'-1    |         | Int    | L'=NumCestL1Trays                        |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                               | Attribute Name                                                   | Index          | Units   | Type   | Description                              |
|------------------------------------------------------------------------|------------------------------------------------------------------|----------------|---------|--------|------------------------------------------|
| Mole fraction of component on tray liquid(1) phase                     | CompDataCestL1                                                   | 0 to L'*NOC- 1 | FRAC    | Real   | See example below                        |
| Index for component cid on tray i                                      | NOC * j + k where TrayNumsCest1L(j) = i and ComponentIds(k)= cid |                |         | Int    | See example for vapor compositions above |
| Number of trays for which liquid(2) composition estimates are supplied | NumCestL2Trays                                                   |                |         | Int    |                                          |
| Tray numbers for liquid(2) composition estimates.                      | TrayNumsCestL2                                                   | 0 to L"-1      |         | Int    | L"=NumCestL2Trays                        |
| Mole fraction of component on tray liquid(2) phase                     | CompDataCestL2                                                   | 0 to L"*NOC- 1 | FRAC    | Real   | See example below                        |
| Index for component cid on tray i                                      | NOC * j + k where TrayNumsCestL2(j) = i and ComponentIds(k)= cid |                |         | Int    | See example for vapor compositions above |
| Estimate of ratio of free water to hydrocarbon on a tray               | RatioFreeWater                                                   | 0 to N-1       |         | Real   | N=NumberOfTrays                          |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

Property Attribute Name Index Units Type Description

## Specifications, Class = ColumnIn

Number of specifications CurrentSpecs Int

Specification names SpecData

0 to NS -

## Specification Values, Class = Spec

Note: See Spec class documentation for complete list of available attributes.

| Value              | SpecValue   |
|--------------------|-------------|
| Absolute tolerance | AbsTol      |
| Relative tolerance | RelTol      |

## Tray Efficiencies, Class = ColumnIn

Efficiency type TrayEfficFlag Int

Efficiency Factor TrayEfficiencyFactor Real

1

Spec ID NS = CurrentSpecs

1 - No tray efficiency calculations

2 - Murphree

3 - Equilibrium

4 - Vaporization

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                             | Attribute Name        | Index         | Units   | Type    | Description                                                                                                    |
|----------------------------------------------------------------------|-----------------------|---------------|---------|---------|----------------------------------------------------------------------------------------------------------------|
| Tray efficiency data provided flag                                   | EfficiencyFlag        |               |         | Int     | 1 - Tray efficiency provided 2 - Component efficiency provided 3 - Both tray and component efficiency provided |
| Tray efficiency                                                      | TrayEfficiency        | 0 to N-1      |         | Real    | N = NumberOfTrays                                                                                              |
| Number of components for which component tray efficiencies are given | NumOfCompEfComps Set1 |               |         | Int     |                                                                                                                |
| Number of trays for which component tray efficiencies are given      | NumOfCompEffTrays1    |               |         | Int     |                                                                                                                |
| Tray numbers for which component tray efficiencies are given         | TrayNumsCEffic1       | 0 to NT - 1   |         | Int     | NT= NumOfCompEffTra ys1                                                                                        |
| Component IDs for which component tray efficiencies are given        | CompIdsCEffic1        | 0 to NC - 1   |         | Comp ID | NC = NumOfCompEfCo mpsSet1                                                                                     |
| Individual component tray efficiencies                               | CompEff1              | 0 to NT*NC -1 |         | Real    | For component Ci and tray Tj, the order of component tray efficiencies is C0T0, C1T0, C2T0… CNC-1TNT-1         |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                                                 | Attribute Name                      | Index                               | Units                               | Type                                | Description                         |
|------------------------------------------------------------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|
| Homotopy, Class = ColumnIn                                                               | Homotopy, Class = ColumnIn          | Homotopy, Class = ColumnIn          | Homotopy, Class = ColumnIn          | Homotopy, Class = ColumnIn          | Homotopy, Class = ColumnIn          |
| Number of specifications with homotopy applied                                           | HCNumSpecs                          |                                     |                                     | Int                                 |                                     |
| Number of iterations or steps the homotopy algorithm will take until it reaches solution | HSpecNumOfSteps                     | 0 to NH - 1                         |                                     | Int                                 | NH=HCNumSpecs                       |
| Spec ID                                                                                  | HSpecID                             | 0 to NH -1                          |                                     | Char                                |                                     |
| Specification number                                                                     | HSpecNum                            | 1 to NS                             |                                     | Int                                 | NS = CurrentSpecs                   |
| Initial specification value                                                              | HSpecInitValue                      | 0 to NH -1                          |                                     | Real                                |                                     |
| Tray Hydraulics, Class = TraySizRat                                                      | Tray Hydraulics, Class = TraySizRat | Tray Hydraulics, Class = TraySizRat | Tray Hydraulics, Class = TraySizRat | Tray Hydraulics, Class = TraySizRat | Tray Hydraulics, Class = TraySizRat |
| Number of tray rating sections                                                           | NumOfTrayRatingSec ts               |                                     |                                     | Int                                 |                                     |
| Tray rating: tray spacing                                                                | RatingTraySpacing                   | 0 to NR - 1                         |                                     | Real                                | NR = NumOfTray RatingSects          |
| Tray rating: cap spacing                                                                 | RatingCapSpacing                    | 0 to NR - 1                         |                                     | Real                                |                                     |
| Tray rating: system factor                                                               | RatingSysFactor                     | 0 to NR - 1                         |                                     | Real                                |                                     |
| Tray rating: tray diameter                                                               | RatingTrayDiamete r                 | 0 to NR - 1                         |                                     | Real                                |                                     |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                   | Attribute Name       | Index       | Units   | Type   | Description   |
|--------------------------------------------|----------------------|-------------|---------|--------|---------------|
| Tray rating: valve, sieve, or cap diameter | RatingVSorCdiam      | 0 to NR - 1 |         | Real   |               |
| Tray rating: tray deck thickness           | RatingTrayDeckTh k   | 0 to NR - 1 |         | Real   |               |
| Tray rating: valve thickness               | RatingValveThk       | 0 to NR - 1 |         | Real   |               |
| Tray rating: sieve hole area, percent      | RatingPctSvHoleAr ea | 0 to NR - 1 |         | Real   |               |
| Tray rating: weir height                   | RatingWeirHeight     | 0 to NR - 1 |         | Real   |               |
| Tray rating: downcomer clearance           | RatingDwncClear      | 0 to NR - 1 |         | Real   |               |
| Tray rating: downcomer width 1             | RatingDwncWidth1     | 0 to NR - 1 |         | Real   |               |
| Tray rating: downcomer width 2             | RatingDwncWidth2     | 0 to NR - 1 |         | Real   |               |
| Tray rating: downcomer width 3             | RatingDwncWidth3     | 0 to NR - 1 |         | Real   |               |
| Tray rating: downcomer width 4             | RatingDwncWidth4     | 0 to NR - 1 |         | Real   |               |
| Tray rating: downcomer width 5             | RatingDwncWidth5     | 0 to NR - 1 |         | Real   |               |
| Tray rating:                               | RatingDwncWidth6     | 0 to NR -   |         | Real   |               |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                      | Attribute Name        | Index       | Units   | Type   | Description                          |
|---------------------------------------------------------------|-----------------------|-------------|---------|--------|--------------------------------------|
| downcomer width 6                                             |                       | 1           |         |        |                                      |
| Tray rating: downcomer width 7                                | RatingDwncWidth7      | 0 to NR - 1 |         | Real   |                                      |
| Tray rating: downcomer width 8                                | RatingDwncWidth8      | 0 to NR - 1 |         | Real   |                                      |
| Tray rating: pressure drop scaling value for calculation time | RatingPressDropS cal  | 0 to NR - 1 |         | Real   |                                      |
| Tray rating: user supplied section number                     | RatingSectionNum ber  | 0 to NR - 1 |         | Real   |                                      |
| Tray rating: first tray in section                            | RatingFirstTray       | 0 to NR - 1 |         | Int    |                                      |
| Tray rating: last tray in section                             | RatingLastTray        | 0 to NR - 1 |         | Int    |                                      |
| Tray rating: tray type,                                       | RatingTrayType        | 0 to NR - 1 |         | Int    | 1 = V1 2 = V4 3 = sieve 4 = cap      |
| Tray rating: number of passes                                 | RatingNumberOfPa sses | 0 to NR - 1 |         | Int    |                                      |
| Tray rating: number of valves or caps                         | RatingNumberOfVa lves | 0 to NR - 1 |         | Int    |                                      |
| Tray rating: valve material :                                 | RatingValveMateria l  | 0 to NR - 1 |         | Int    | 1 = Stainless Steel 2 = Carbon Steel |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                  | Attribute Name        | Index       | Units   | Type   | Description                                                                  |
|-------------------------------------------|-----------------------|-------------|---------|--------|------------------------------------------------------------------------------|
|                                           |                       |             |         |        | 3 = Nickel 4 = Monel 5 =Titanium 6 = Hastalloy 7 =Aluminum 8 =Copper 9 =Lead |
| Number of tray sizing sections            | NumOfTraySizingS ects |             |         | Int    |                                                                              |
| Tray sizing: user supplied section number | SizingSectionNumb er  | 0 to NS - 1 |         | Int    | NS = NumOfTraySizing Sects                                                   |
| Tray sizing: first tray in section        | SizingFirstTray       | 0 to NS - 1 |         | Int    |                                                                              |
| Tray sizing: last tray in section         | SizingLastTray        | 0 to NS - 1 |         | Int    |                                                                              |
| Tray sizing: tray type,                   | SizingTrayType        | 0 to NS - 1 |         | Int    | 1 = valve 2 = sieve 3 = cap                                                  |
| Tray sizing: number of passes             | SizingNumberOfPa sses | 0 to NS - 1 |         | Int    |                                                                              |
| Tray sizing: tray spacing                 | SizingTraySpacing     | 0 to NS - 1 |         | Real   |                                                                              |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                      | Attribute Name                       | Index                                | Units                                | Type                                 | Description                                                                                                                                                                                  |
|---------------------------------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|--------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tray sizing: system factor                                    | SizingSystemFacto r                  | 0 to NS - 1                          |                                      | Real                                 |                                                                                                                                                                                              |
| Tray sizing: flood factor                                     | SizingFloodFactor                    | 0 to NS - 1                          |                                      | Real                                 |                                                                                                                                                                                              |
| Tray sizing: minimum tray diameter                            | SizingMinTrayDiam                    | 0 to NS - 1                          |                                      | Real                                 |                                                                                                                                                                                              |
| Tray sizing: pressure drop scaling value for calculation time | SizingPressDropSc al                 | 0 to NS - 1                          |                                      | Real                                 |                                                                                                                                                                                              |
| Packing Hydraulics, Class = ColumnIn                          | Packing Hydraulics, Class = ColumnIn | Packing Hydraulics, Class = ColumnIn | Packing Hydraulics, Class = ColumnIn | Packing Hydraulics, Class = ColumnIn | Packing Hydraulics, Class = ColumnIn                                                                                                                                                         |
| Total number of packed sections.                              | PckngTotNumSect                      |                                      |                                      | Int                                  |                                                                                                                                                                                              |
| Column section number                                         | PckngSectionNum                      | 0 to NP - 1                          |                                      | Int                                  | NP = PckngTotNumSect Correlates the packed section number to the column section number. Setting PckngSectionNum(2)=4 implies that the 3rd packed section is the 5 th column section overall. |
| Beginning tray number of packed section                       | PckngBeginTray                       | 0 to NP - 1                          |                                      | Int                                  |                                                                                                                                                                                              |
| End tray number of                                            | PckngEndTray                         | 0 to NP -                            |                                      | Int                                  |                                                                                                                                                                                              |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                        | Attribute Name   | Index       | Units   | Type   | Description                                                                                  |
|---------------------------------|------------------|-------------|---------|--------|----------------------------------------------------------------------------------------------|
| packed section                  |                  | 1           |         |        |                                                                                              |
| Max pressure drop flag          | PckngDPSpecOptn  | 0 to NP - 1 |         | Int    | 0 - None selected 1 - Max pressure drop per section given 2 - Max given linear pressure drop |
| Pressure drop correlation flag. | PckngDPMeth      | 0 to NP - 1 |         | Int    | 1 - Tsai 2 - Norton 3 - Sulzer                                                               |
| Packing type flag (Norton packing selected)  | PckngPackngType Optn | 0 to NP - 1 |         | Int    | 1 - IMTP 2 - Hy-Pak (Metal) 3 - Super InTalox #1 Saddles (Ceramic) 4 - Super InTalox #2 Saddles (Ceramic) 5 - Pall Rings (Plastic) 6 - Pall Rings (Metal) 7 - InTalox Saddles (Ceramic) 8 - Raschig Rings (Ceramic) 9 - Raschig Rings (1/32" Metal) 10 - Raschig Rings (1/16" Metal) 11 - Berl Saddles |
| Packing type flag (Sultzer packing selected) | PckngPackngType Optn | 0 to NP - 1 |         | Int    | (Ceramic) 1 - MELLAPAK 125.X 2 - MELLAPAK 125.Y 3 - MELLAPAK 250.X 4 - MELLAPAK 250.Y 5 - MELLAPAK 350.X 6 - MELLAPAK 350.Y 7 - MELLAPAK 500.X 8 - MELLAPAK 500.Y 9 - BX                                                                                                                               |
|                     |                     |             |         |        | 10 - entry missing 11 - CY 12 - KERAPAK 13 - MELLAPAK170.Y 14 - MELLAPAK170.X 15 - M2Y 16 - M2X 17 - M750Y 18 - MG90 19 - MD250Y 20 - MD350Y 21 - MD450Y 22 - MC350Y 23 - BXPFP 24 - M64Y 25 - M64X 26 - MG64 |
| HETP Method         | PckngHETPMeth       | 0 to NP - 1 |         | Int    | 27 - OFC36 1 - Frank 2 - Norton                                                                                                                                                                               |
| CS Calc Design flag | PckngCalcFlgCSDs gn | 0 to NP - 1 |         | Int    | 0 - None 1 - CS Design or Design                                                                                                                                                                              |
| CS Flood flag       | PckngCalcFlgCSFld   | 0 to NP - 1 |         | Int    | 0 - None                                                                                                                                                                                                      |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                              | Attribute Name      | Index       | Units   | Type   | Description                                                                                          |
|---------------------------------------|---------------------|-------------|---------|--------|------------------------------------------------------------------------------------------------------|
|                                       |                     |             |         |        | 1 - CSMax or Flood                                                                                   |
| CS Flood Approach flag (Norton)       | PckngCalcFlgCSFl Ap | 0 to NP - 1 |         | Int    | 0 - None 1 - CS Approach or Flood Approach.                                                          |
| CS Flood Approach flag (Sulzer)       | PckngCalcFlgCSFl Ap | 0 to NP - 1 |         | Int    | 0 - None 1 - Capacity                                                                                |
| Packing Factor flag                   | PckngCalcFlgFacto r | 0 to NP - 1 |         | Int    | 0 - No packing factor provided 1 - Packing factor provided                                           |
| Max delta pressure type               | PckngCalcStatDP     | 0 to NP - 1 |         | Int    | 0 - None 1 - Max DP per section specified 2 - Max linear DP specified 3 - Column diameter specified. |
| HETP calculation flag                 | PckngCalcStatHET P  | 0 to NP - 1 |         | Int    | 0 - None selected 1 - HETP given 2 - Overall height of packed section given 3 - Calculates HETP      |
| Efficent packing or flood method flag | PckngCalcStatMeth   | 0 to NP - 1 |         | Int    | 0 - None 1 - CS Method 2 - Flood Method                                                              |

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                      | Attribute Name      | Index       | Units   | Type   | Description        |
|---------------------------------------------------------------|---------------------|-------------|---------|--------|--------------------|
| Packing size                                                  | PckngPackingCode    | 0 to NP - 1 | FLEN    | Real   |                    |
| Packing factor                                                | PckngPackingFact    |             | LENG    | Real   | Returned in meters |
| Height of packed section                                      | PckngColumnHeigh t  |             | FLEN    | Real   |                    |
| HETP of packed section                                        | PckngSectHETP       |             | FLEN    | Real   | HETP               |
| Diameter of packed section                                    | PckngSectDia        |             |         | Real   | PACKED SECTION DIA |
| Fraction of efficient capacity or fraction of flood capacity. | PckngCapFactRatio   |             |         | Real   |                    |
| Flood value or maximum efficient capacity value.              | PckngMaxCapFact or  |             |         | Real   |                    |
| Design capacity value or efficient design capacity value      | PckngCapFact        |             |         | Real   |                    |
| Maximum allowable pressure drop across the section            | PckngMaxSectDPT otl |             | PDIF    | Real   |                    |
| Maximum allowable linear pressure drop in the section         | PckngMaxSectDPft    |             | PDIF    | Real   |                    |
