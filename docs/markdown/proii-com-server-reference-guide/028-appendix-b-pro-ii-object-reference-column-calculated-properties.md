# Appendix B: Pro II Object Reference: Column Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 279-292. Docling detected 14 table(s) in this section.

## Table B.14A Column Unit Operation Input Data

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                    | Attribute Name              | Index                       | Units                       | Type Description            | Type Description            |
|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| Tolerance, Class = ColumnIn | Tolerance, Class = ColumnIn | Tolerance, Class = ColumnIn | Tolerance, Class = ColumnIn | Tolerance, Class = ColumnIn | Tolerance, Class = ColumnIn |
| K-value tolerance           | KvalueTolerance             |                             |                             | Real                        | For IO                      |
| Component tolerance         | MassbalTolerance            |                             |                             | Real                        | For Sure and Chemdist       |
| Equilibrium tolerance       | BubblePntTolerance          |                             |                             | Real                        |                             |
| Enthalpy tolerance          | EnthalpyBalTolerance        |                             |                             | Real                        |                             |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

Property Attribute Name Index Units Type Description

Column Calculated Properties

Documentation, Class = Column

Descriptive name UnitName Char 40 char max

Parameter, Class = Column

Side or main ColumnType Int 0 - Main Column

Number of trays NumberOfTrays Int

3 - Side Column

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                     | Attribute Name               | Index                        | Units                        | Type                         | Description                                                      |
|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------------------------------------------|
| Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties                                     |
| Feeds, Class = Column        | Feeds, Class = Column        | Feeds, Class = Column        | Feeds, Class = Column        | Feeds, Class = Column        | Feeds, Class = Column                                            |
| Number of feeds              | CurrentFeeds                 |                              |                              | Int                          | Number of feeds, including returns from side columns.            |
| Feed StreamIDs               | FeedData                     | 0 to NF - 1                  |                              | STre amID                    | NF = CurrentFeeds                                                |
| Feed tray numbers            | FeedTrays                    | 0 to NF - 1                  |                              | InT                          |                                                                  |
| Products, Class = Column     | Products, Class = Column     | Products, Class = Column     | Products, Class = Column     | Products, Class = Column     | Products, Class = Column                                         |
| Number of products           | CurrentProducts              |                              |                              | Int                          |                                                                  |
| Product StreamIDs            | ProductData                  | 0 to NP - 1                  |                              | Strm ID                      | NP = CurrentProducts                                             |
| Number of pseudo- products   | NumberOfTflowStrea ms        |                              |                              |                              | Does not include pseudostreams related to thermosiphon reboilers |
| Pseudo-products ids          | TFlowStreamIDs               | 0 to NPs- 1                  |                              | Strm ID                      | NPs = NumberOfTflowStre ams                                      |
| Condenser, Class = Column    | Condenser, Class = Column    | Condenser, Class = Column    | Condenser, Class = Column    | Condenser, Class = Column    | Condenser, Class = Column                                        |
| Condenser Water Dew Point    | CondDewWaterTe mp            |                              | TEMP                         | Real                         |                                                                  |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                       | Attribute Name               | Index                        | Units                        | Type                         | Description                                                                                                                                                                              |
|------------------------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Column Calculated Properties                   | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties                                                                                                                                                             |
| Reboiler, Class = Column                       | Reboiler, Class = Column     | Reboiler, Class = Column     | Reboiler, Class = Column     | Reboiler, Class = Column     | Reboiler, Class = Column                                                                                                                                                                 |
| Reboiler present flag                          | ReboilerType                 |                              |                              | Int                          | 0 - no reboilers 2 - reboiler present                                                                                                                                                    |
| Thermosiphon reboiler flag                     | ThermosiphonRebFla g         |                              |                              | Int                          | 0 (or null) - No thermosiphon reboilers present (could be kettle reboilers, or could be no reboilers) 1 - Thermosiphon reboilers without baffles 2 - Thermosiphon reboilers with baffles |
| StreamID of thermosiphon reboiler feed         | ThermoSRebFeed               |                              |                              | Strm ID                      |                                                                                                                                                                                          |
| Thermosiphon reboiler rate specification       | ThermoSRebRateSpe c          |                              |                              | Real                         |                                                                                                                                                                                          |
| Thermosiphon reboiler rate specification basis | ThermoSRebRateBasi s         |                              |                              | Int                          | 1 - Molar 2 - Weight 3 - Liquid volume                                                                                                                                                   |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                       | Attribute Name               | Index                        | Units                        | Type                         | Description                            |
|----------------------------------------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|----------------------------------------|
| Column Calculated Properties                                   | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties           |
| Thermosiphon reboiler rate estimate on a molar basis           | ThermoSRebRateEst            |                              |                              | Real                         |                                        |
| StreamID of thermosiphon reboiler vapor product                | ThermoSRebVapProd            |                              |                              | Strm ID                      |                                        |
| Thermosiphon reboiler vapor fraction specification             | ThermoSRebVapFraS pec        |                              |                              | Real                         |                                        |
| Thermosiphon reboiler vapor fraction specification basis       | ThermoSRebVFracBa sis        |                              |                              | Int                          | 1 - Molar 2 - Weight 3 - Liquid volume |
| Thermosiphon reboiler vapor fraction estimate on a molar basis | ThermoSRebVapFraE st         |                              |                              | Real                         |                                        |
| StreamID of thermosiphon reboiler liquid product               | ThermoSRebLiqProd            |                              |                              | Strm ID                      |                                        |
| Thermosiphon reboiler liquid fraction specification            | ThermoSRebLiqFra Spec        |                              |                              | Real                         |                                        |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                             | Attribute Name                  | Index                           | Units                           | Type                            | Description                     |
|------------------------------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|
| Column Calculated Properties                         | Column Calculated Properties    | Column Calculated Properties    | Column Calculated Properties    | Column Calculated Properties    | Column Calculated Properties    |
| Thermosiphon reboiler temperature specification      | ThermoSRebTempSp ec             |                                 |                                 | Real                            |                                 |
| Thermosiphon reboiler temperature rise specification | ThermoSRebDTSpec                |                                 | TDIF                            | Real                            |                                 |
| Column Profiles, Class = Column                      | Column Profiles, Class = Column | Column Profiles, Class = Column | Column Profiles, Class = Column | Column Profiles, Class = Column | Column Profiles, Class = Column |
| Number of trays                                      | NumberOfTrays                   |                                 |                                 |                                 |                                 |
| Tray temperautures                                   | TrayTemperatures                | 0 to NT - 1                     | TEMP                            | Real                            | NT = NumberOfTrays              |
| Tray pressures                                       | TrayPressures                   | 0 to NT - 1                     | PRES                            | Real                            |                                 |
| Liquid molar rates from tray to tray below           | TrayNetLiqRates                 | 0 to NT - 1                     | MRAT                            | Real                            |                                 |
| Total liquid molar flow from tray                    | TrayTotalLiqRates               | 0 to NT - 1                     | MRAT                            | Real                            |                                 |
| Vapor molar rates from tray                          | TrayNetVapRates                 | 0 to NT - 1                     | MRAT                            | Real                            |                                 |
| Total vapor molar flow from tray                     | TrayTotalVaporRate s            | 0 to NT - 1                     | MRAT                            | Real                            |                                 |
| Compressibility calculated from K- value EOS         | TrayVaporEOSZ                   | 0 to NT - 1                     |                                 |                                 |                                 |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                                                                                        | Attribute Name                                                                                                  | Index                                                                                                           | Units                                                                                                           | Type                                                                                                            | Description                                                                                                     |
|-----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| Column Calculated Properties                                                                                    | Column Calculated Properties                                                                                    | Column Calculated Properties                                                                                    | Column Calculated Properties                                                                                    | Column Calculated Properties                                                                                    | Column Calculated Properties                                                                                    |
| Number of components                                                                                            | NumComps                                                                                                        |                                                                                                                 |                                                                                                                 |                                                                                                                 |                                                                                                                 |
| Component mole fraction of tray liquid                                                                          | TrayLiquidMoleFrac s                                                                                            | 0 to NT*NC-1                                                                                                    | FRAC                                                                                                            | Real                                                                                                            | NC = NumComps NT = Number of trays For component i on tray j, index = i + NC * ( j -1) - 1                      |
| Component mole fraction of tray vapor                                                                           | TrayVaporMoleFrac s                                                                                             | 0 to NT*NC-1                                                                                                    | FRAC                                                                                                            | Real                                                                                                            |                                                                                                                 |
| VLE K-value                                                                                                     | TrayVleKValue                                                                                                   | 0 to NT*NC-1                                                                                                    |                                                                                                                 | Real                                                                                                            |                                                                                                                 |
| Flood approach                                                                                                  | FloodApproach                                                                                                   | 0 to NT -1                                                                                                      |                                                                                                                 |                                                                                                                 |                                                                                                                 |
| Specifications, Class = Column                                                                                  | Specifications, Class = Column                                                                                  | Specifications, Class = Column                                                                                  | Specifications, Class = Column                                                                                  | Specifications, Class = Column                                                                                  | Specifications, Class = Column                                                                                  |
| Number of specifications                                                                                        | CurrentSpecs                                                                                                    |                                                                                                                 |                                                                                                                 | InT                                                                                                             |                                                                                                                 |
| Specification names                                                                                             | SpecData                                                                                                        | 0 to NS - 1                                                                                                     |                                                                                                                 | Spec ID                                                                                                         | NS = CurrentSpecs                                                                                               |
| SpecificationValues, Class = Spec Note: See Spec class documentation for complete list of available attributes. | SpecificationValues, Class = Spec Note: See Spec class documentation for complete list of available attributes. | SpecificationValues, Class = Spec Note: See Spec class documentation for complete list of available attributes. | SpecificationValues, Class = Spec Note: See Spec class documentation for complete list of available attributes. | SpecificationValues, Class = Spec Note: See Spec class documentation for complete list of available attributes. | SpecificationValues, Class = Spec Note: See Spec class documentation for complete list of available attributes. |
| Specified value                                                                                                 | SpecValue                                                                                                       |                                                                                                                 |                                                                                                                 |                                                                                                                 |                                                                                                                 |
| Calculated value                                                                                                | SpecValueCalc                                                                                                   |                                                                                                                 |                                                                                                                 |                                                                                                                 |                                                                                                                 |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                    | Attribute Name                              | Index                                       | Units                                       | Type                                        | Description                                 |
|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|---------------------------------------------|
| Column Calculated Properties                | Column Calculated Properties                | Column Calculated Properties                | Column Calculated Properties                | Column Calculated Properties                | Column Calculated Properties                |
| Absolute tolerance                          | AbsTol                                      |                                             |                                             |                                             |                                             |
| Relative tolerance                          | RelTol                                      |                                             |                                             |                                             |                                             |
| Heaters, Coolers, Heat Leak, Class = Column | Heaters, Coolers, Heat Leak, Class = Column | Heaters, Coolers, Heat Leak, Class = Column | Heaters, Coolers, Heat Leak, Class = Column | Heaters, Coolers, Heat Leak, Class = Column | Heaters, Coolers, Heat Leak, Class = Column |
| Number of heater/coolers                    | NumberOfHeaters                             |                                             |                                             | InT                                         |                                             |
| Heater/cooler duty                          | HeaterDuties                                | 0 to NH - 1                                 | DUTY                                        | Real                                        | NH = NumberOfheaters                        |
| Heater/cooler names                         | HeaterNames                                 | 0 to NH - 1                                 |                                             | HID                                         |                                             |
| Regular or Pumparound heater flag           | HeaterRegOrPAFlag                           | 0 to NH - 1                                 |                                             | InT                                         | 1 - Regular Heater 2 - Pumparound heater    |
| Heat leak per tray                          | HeatLeak                                    | 0 to NT - 1                                 |                                             | Real                                        |                                             |
| Total heat leakage in column                | HeatLeakGainColTot                          |                                             |                                             | Real                                        |                                             |
| Pumparounds, Class = Column                 | Pumparounds, Class = Column                 | Pumparounds, Class = Column                 | Pumparounds, Class = Column                 | Pumparounds, Class = Column                 | Pumparounds, Class = Column                 |
| Number of pumparounds                       | NumberOf Pumparounds                        |                                             |                                             |                                             |                                             |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                   | Attribute Name               | Index                        | Units                        | Type                         | Description                                         |
|--------------------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|-----------------------------------------------------|
| Column Calculated Properties               | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties                        |
| Pumparound name                            | PumparoundNames              | 0 to NP - 1                  |                              |                              | Where NP = NumberOfPumpar ounds                     |
| Pumparound draw phase                      | PumpAroundPhase1             | 0 to NP - 1                  |                              |                              |                                                     |
| Pumparound tray draw location              | PumpAroundTrayFro m          | 0 to NP - 1                  |                              |                              |                                                     |
| Pumparound return tray                     | PumpAroundTrayTo             | 0 to NP - 1                  |                              |                              |                                                     |
| Heater number corresponding to pumparound. | PumpAroundHeaterN um         | 0 to NP - 1                  |                              |                              |                                                     |
| Mole rate of pumparound circulation        | PumpAroundMolRate            | 0 to NP - 1                  |                              |                              |                                                     |
| Return stream liquid fraction basis        | PumpAroundLFracBa sis        | 0 to NP - 1                  |                              | InT                          | 0 - Not given 1 - Mole 2 - Weight 3 - Liquid volume |
| Return stream liquid fraction              | PumpAroundLiqFrac            | 0 to NP - 1                  |                              | Real                         | Using PumpAroundLFra c Basis                        |
| Pumparound return pressure                 | PumpAroundPressure           | 0 to NP - 1                  | PDIF                         | Real                         |                                                     |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                        | Attribute Name                  | Index                           | Units                           | Type                            | Description                                                                                    |
|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|------------------------------------------------------------------------------------------------|
| Column Calculated Properties    | Column Calculated Properties    | Column Calculated Properties    | Column Calculated Properties    | Column Calculated Properties    | Column Calculated Properties                                                                   |
|                                 | PumpAroundEnthalpy              | 0 to NP - 1                     |                                 |                                 |                                                                                                |
| Flag for exit Temp or DT        | PumpAroundTdTFlag               | 0 to NP - 1                     |                                 | InT                             | 0 - Neither spec given 1 - Return spec given 2 - Temperature drop spec given                   |
| Exit temperature or delta T.    | PumpAroundTempOr DT             | 0 to NP - 1                     |                                 | Real                            | Outlet temperature if PumpAroundTdT Flag = 0 or 1. Temperature drop if PumparoundTdT Flag = 2. |
| Tray Hydraulics, Class = Column | Tray Hydraulics, Class = Column | Tray Hydraulics, Class = Column | Tray Hydraulics, Class = Column | Tray Hydraulics, Class = Column | Tray Hydraulics, Class = Column                                                                |
| Total number of packed sections | PckngTotNumSect                 |                                 |                                 | Int                             |                                                                                                |
| Packing calculation method      | PckngCalcStatMeth               |                                 |                                 | Int                             | 0 - None 1 - CS Method 2 - Flooding method                                                     |
| Packing factor units of measure | PckngCalcFactorUOM              |                                 |                                 | Int                             | 1 - Ft 2 /Ft 3 2 - M 2 /M 3                                                                    |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                            | Attribute Name               | Index                        | Units                        | Type                         | Description                  |
|-------------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|
| Column Calculated Properties        | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties |
| Column diameter at theoretical tray | TrayDiameters                | 0 to NT -1                   | FLEN                         | Real                         |                              |
| Theoretical tray pressure drop      | PckngTrayDp                  | 0 to NT -1                   | PDIF                         | Real                         |                              |
| Packing HETP                        | PckngTrayHETP                | 0 to NT -1                   | FLEN                         | Real                         |                              |
| Flood factor                        | PckngTrayFloodFact           | 0 to NT -1                   |                              | Real                         |                              |
| Flooding approach                   | FloodApproach                | 0 to NT -1                   |                              | Real                         |                              |
| CS Approach                         | CSApproach                   | 0 to NT -1                   |                              | Real                         |                              |
| Capacity factor                     | PckngTrayCapFact             | 0 to NT -1                   |                              | Real                         |                              |
| CS Max                              | PckngTrayMaxCapFa c          | 0 to NT -1                   |                              | Real                         |                              |
| Sultzer packing F factor            | PckngSulzerFFactor           | 0 to NT -1                   |                              | Real                         |                              |
| Sultzer packing liquid load         | PckngSulzerLiqLoad           | 0 to NT -1                   |                              | Real                         |                              |
| Downcomer backup                    | TrayDCBackup                 | 0 to NT -1                   | FLEN                         | Real                         |                              |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                              | Attribute Name                    | Index                             | Units                             | Type                              | Description                       |
|---------------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|-----------------------------------|
| Column Calculated Properties          | Column Calculated Properties      | Column Calculated Properties      | Column Calculated Properties      | Column Calculated Properties      | Column Calculated Properties      |
| Flooding factor on tray               | TrayFloodFactors                  | 0 to NT -1                        |                                   | Real                              | As a percent                      |
| Tray Properties, Class = TrayProp     | Tray Properties, Class = TrayProp | Tray Properties, Class = TrayProp | Tray Properties, Class = TrayProp | Tray Properties, Class = TrayProp | Tray Properties, Class = TrayProp |
| Total Tray Compressibility            | TotCompres                        | 0 to NT-1                         |                                   | Real                              |                                   |
| Dry Vapor Standard Specific Gravity   | DryVapStdSG                       | 0 to NT-1                         |                                   | Real                              |                                   |
| Dry Vapor Standard API Gravity        | DryVapStdAPI                      | 0 to NT-1                         |                                   | Real                              |                                   |
| Dry Vapor Molecular Weight            | DryVapMW                          | 0 to NT-1                         |                                   | Real                              |                                   |
| Dry Vapor UOPK                        | DryVapUOPK                        | 0 to NT-1                         |                                   | Real                              |                                   |
| Dry Vapor Critical Temperature        | DryVapCritTemp                    | 0 to NT-1                         | TEMP                              | Real                              |                                   |
| Dry Vapor Critical Pressure           | DryVapCritPres                    | 0 to NT-1                         | PRES                              | Real                              |                                   |
| Dry Vapor Critical Compressibility    | DryVapCritCompres                 | 0 to NT-1                         |                                   | Real                              |                                   |
| Dry Vapor Molar Average Boiling Point | DryVapAvgBoilPoint                | 0 to NT-1                         | TEMP                              | Real                              |                                   |

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                                   | Attribute Name               | Index                        | Units                        | Type                         | Description                  |
|--------------------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|
| Column Calculated Properties               | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties |
| Dry Vapor Acentric Factor                  | DryVapAcenFact               | 0 to NT-1                    |                              | Real                         |                              |
| Dry Vapor C2+ Flow                         | DryVapC2Plus                 | 0 to NT-1                    | FRAC                         | Real                         |                              |
| Dry Vapor C3+ Flow                         | DryVapC3Plus                 | 0 to NT-1                    | FRAC                         | Real                         |                              |
| Dry Vapor Molar Lower Heating Value        | DryVapMolarLowerHe at        | 0 to NT-1                    | ENTH                         | Real                         |                              |
| Dry Vapor Standard Gas Lower Heating Value | DryVapStdLowerHeat           | 0 to NT-1                    | ENTH                         | Real                         |                              |
| Dry Vapor Wobbe Index                      | DryVapWobbeIndex             | 0 to NT-1                    |                              | Real                         |                              |
| Dry Liquid Standard Specific Gravity       | DryLiqStdSG                  | 0 to NT-1                    |                              | Real                         |                              |
| Dry Liquid Standard API Gravity            | DryLiqStdAPI                 | 0 to NT-1                    |                              | Real                         |                              |
| Dry Liquid Molecular Weight                | DryLiqMW                     | 0 to NT-1                    |                              | Real                         |                              |
| Dry Liquid UOPK                            | DryLiqUOPK                   | 0 to NT-1                    |                              | Real                         |                              |
| Dry Liquid Critical Temperature            | DryLiqCritTemp               | 0 to NT-1                    | TEMP                         | Real                         |                              |
| Column Calculated Properties           | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties |
| Dry Liquid Critical Pressure           | DryLiqCritPres               | 0 to NT-1                    | PRES                         | Real                         |                              |
| Dry Liquid Critical Compressibility    | DryLiqCritCompres            | 0 to NT-1                    |                              | Real                         |                              |
| Dry Liquid Molar Average Boiling Point | DryLiqAvgBoilPoint           | 0 to NT-1                    | TEMP                         | Real                         |                              |
| Dry Liquid Acentric Factor             | DryLiqAcenFact               | 0 to NT-1                    |                              | Real                         |                              |
| Wet Vapor Standard Specific Gravity    | WetVapStdSG                  | 0 to NT-1                    |                              | Real                         |                              |
| Wet Vapor Standard API Gravity         | WetVapStdAPI                 | 0 to NT-1                    |                              | Real                         |                              |
| Wet Vapor Molecular Weight             | WetVapMW                     | 0 to NT-1                    |                              | Real                         |                              |
| Wet Vapor Standard Volumetric Flowrate | WetVapStdVolumeFlo w         | 0 to NT-1                    | GVRA                         | Real                         |                              |
| Wet Vapor Actual Volumetric Flowrate   | WetVapActVolumeFlo w         | 0 to NT-1                    | GVRA                         | Real                         |                              |
| Wet Vapor Standard Density             | WetVapStdDensity             | 0 to NT-1                    | VDEN                         | Real                         |                              |
| Column Calculated Properties            | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties |
| Wet Vapor Actual Density                | WetVapActDensity             | 0 to NT-1                    | VDEN                         | Real                         |                              |
| Wet Vapor Viscosity                     | WetVapViscosity              | 0 to NT-1                    | VISC                         | Real                         |                              |
| Wet Vapor Thermal Conductivity          | WetVapThermCond              | 0 to NT-1                    | COND                         | Real                         |                              |
| Wet Vapor Entropy                       | WetVapEntropy                | 0 to NT-1                    | ENTR                         | Real                         |                              |
| Wet Liquid Standard Specific Gravity    | WetLiqStdSG                  | 0 to NT-1                    |                              | Real                         |                              |
| Wet Liquid Standard API Gravity         | WetLiqStdAPI                 | 0 to NT-1                    |                              | Real                         |                              |
| Wet Liquid Molecular Weight             | WetLiqMW                     | 0 to NT-1                    |                              | Real                         |                              |
| Wet Liquid Standard Volumetric Flowrate | WetLiqStdVolumeFlo w         | 0 to NT-1                    | LVRA                         | Real                         |                              |
| Wet Liquid Actual Volumetric Flowrate   | WetLiqActVolumeFlow          | 0 to NT-1                    | LVRA                         | Real                         |                              |
| Wet Liquid Standard Density             | WetLiqStdDensity             | 0 to NT-1                    | LDEN                         | Real                         |                              |
| Wet Liquid Actual Density               | WetLiqActDensity             | 0 to NT-1                    | LDEN                         | Real                         |                              |
