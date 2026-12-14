# Appendix B: Pro II Object Reference: HX Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 293-303. Docling detected 11 table(s) in this section.

## Table B.14B Column Unit Operation Calculated Properties

Read an attribute: Value=ColumnObject.GetAttribute(AttributeName, Index)

Write an attribute: ColumnObject.PutAttribute(Value,AttributeName, Index)

| Property                        | Attribute Name               | Index                        | Units                        | Type                         | Description                  |
|---------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|
| Column Calculated Properties    | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties | Column Calculated Properties |
| Wet Liquid Viscosity            | WetLiqViscosity              | 0 to NT-1                    | VISC                         | Real                         |                              |
| Wet Liquid Thermal Conductivity | WetLiqThermCond              | 0 to NT-1                    | COND                         | Real                         |                              |
| Wet Liquid Entropy              | WetLiqEntropy                | 0 to NT-1                    | ENTR                         | Real                         |                              |
| Wet Liquid Surface Tension      | WetLiqSurfTens               | 0 to NT-1                    | SURF                         | Real                         |                              |

## Table B.15A Simple Heat Exchanger Unit Operation Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

Property Attribute Name Index Units Type Description

## HX Input Data

## Documentation, Class = Hx

Descriptive UnitName Char 40 char max

name

## Configuration, Class = Hx

Flow configuration CoCounterFlag InT

## Table B.15A Simple Heat Exchanger Unit Operation Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                       | Attribute Name             | Index                      | Units                      | Type                       | Description                |
|------------------------------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|
| Number of tube passes                          | TubePasses                 |                            |                            | InT                        |                            |
| Number of shell passes                         | ShellPasses                |                            |                            | InT                        |                            |
| LMTD correction factor (FT)                    | LmtdFactorIn               |                            |                            | Real                       |                            |
| Specifications, Class = Hx                     | Specifications, Class = Hx | Specifications, Class = Hx | Specifications, Class = Hx | Specifications, Class = Hx | Specifications, Class = Hx |
| Specification type                             | SpecTypeFlag               |                            |                            | InT                        |                            |
| Hot side product temperature                   | HotProdTempIn              |                            | TEMP                       | Real                       | SpecTypeFlag = 0           |
| Hot side product molar liquid fraction         | HotLiqFracIn               |                            |                            | Real                       | SpecTypeFlag = 1           |
| Hot side temperature below bubble point        | HotBubbleIn                |                            | TDIF                       | Real                       | SpecTypeFlag = 2           |
| Hot side temp. rise above dew point            | HotDewIn                   |                            | TDIF                       | Real                       | SpecTypeFlag = 3           |
| Cold side product temperature                  | ColdProdTempIn             |                            | TEMP                       | Real                       | SpecTypeFlag = 4           |
| Cold side product molar liquid fraction        | ColdLiqFracIn              |                            |                            | Real                       | SpecTypeFlag = 5           |
| Cold side temperature. drop below bubble point | ColdBubbleIn               |                            | TDIF                       | Real                       | SpecTypeFlag = 6           |

## Table B.15A Simple Heat Exchanger Unit Operation Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                | Attribute Name   | Index   | Units   | Type   | Description       |
|-----------------------------------------|------------------|---------|---------|--------|-------------------|
| Cold side temp. rise above dew point    | ColdDewIn        |         | TDIF    | Real   | SpecTypeFlag = 7  |
| Duty                                    | DutyIn           |         | DUTY    | Real   | SpecTypeFlag = 8  |
| Hot out - cold in temperature approach  | HociIn           |         | TDIF    | Real   | SpecTypeFlag = 9  |
| Hot in - cold out temperature approach  | HicoIn           |         | TDIF    | Real   | SpecTypeFlag = 10 |
| Hot out - cold out temperature approach | HocoIn           |         | TDIF    | Real   | SpecTypeFlag = 11 |
| Minimum of HOCI or HICO                 | MiniIn           |         | TDIF    | Real   | SpecTypeFlag = 12 |
| Minimum Internal temperature approach   | MitaIn           |         | TDIF    | Real   | SpecTypeFlag = 13 |
| Overall UA specification                | UaIn             |         | UA      | Real   | SpecTypeFlag = 14 |
| U value                                 | UvalueIn         |         | HTCO    | Real   |                   |
| Area                                    | AreaIn           |         | AREA    | Real   |                   |
| UA maximum value                        | UaMaxIn          |         | UA      | Real   |                   |

## Table B.15A Simple Heat Exchanger Unit Operation Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                       | Attribute Name    | Index             | Units             | Type              | Description           |
|------------------------------------------------|-------------------|-------------------|-------------------|-------------------|-----------------------|
| Relative convergence tolerance for spec. value | ConvTolIn         |                   |                   | Real              |                       |
| Hot side pressure drop                         | HotPressDropIn    |                   | PDIF              | Real              | dP = Pin - Pout       |
| Cold side pressure drop                        | ColdPressDropIn   |                   | PDIF              | Real              | dP = Pin - Pout       |
| Feeds, Class = Hx                              | Feeds, Class = Hx | Feeds, Class = Hx | Feeds, Class = Hx | Feeds, Class = Hx | Feeds, Class = Hx     |
| Number of feeds                                | CurrentFeeds      |                   |                   | Int               |                       |
| Feed StreamIDs                                 | FeedData          | 0 to N- 1         |                   | Strm ID           | N=CurrentFeeds        |
| Starting index hot side feeds                  | FirstFeed         | 0                 |                   | Int               | Always has value of 1 |
| Ending index hot side feeds                    | LastFeed          | 0                 |                   | Int               |                       |
| Starting index of cold side feed               | FirstFeed         | 1                 |                   | Int               |                       |
| Ending index cold side feeds                   | LastFeed          | 1                 |                   | Int               | Always has value of N |
| Hot side thermo method set                     | MethodData        | 0                 |                   | Meth ID           |                       |

## Table B.15A Simple Heat Exchanger Unit Operation Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                            | Attribute Name       | Index                | Units                | Type                 | Description                      |
|-------------------------------------|----------------------|----------------------|----------------------|----------------------|----------------------------------|
| Cold side thermo method set         | MethodData           | 1                    |                      | Meth ID              |                                  |
| Products, Class = Hx                | Products, Class = Hx | Products, Class = Hx | Products, Class = Hx | Products, Class = Hx | Products, Class = Hx             |
| Number of products                  | CurrentProduct s     |                      |                      | Int                  |                                  |
| Product StreamIDs                   | ProductData          | 0 to N- 1            |                      | Strm ID              | N=CurrentProduct s               |
| Product stream phases               | ProductStoreD ata    | 0 to N- 1            |                      | InT                  | 1-Vapor 2-Liquid 3-Solid 4-Mixed |
| Starting index hot side products    | FirstProduct         | 0                    |                      | Int                  | Always has value of 1            |
| Ending index hot side products      | LastProduct          | 0                    |                      | Int                  |                                  |
| Starting index of cold side product | FirstProduct         | 1                    |                      | Int                  |                                  |
| Ending index cold side products     | LastProduct          | 1                    |                      | Int                  | Always has value of N            |

## Table B.15A Simple Heat Exchanger Unit Operation Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                                  | Attribute Name        | Index                 | Units                 | Type                  | Description                                                             |
|-----------------------------------------------------------|-----------------------|-----------------------|-----------------------|-----------------------|-------------------------------------------------------------------------|
| Utilities, Class = Hx                                     | Utilities, Class = Hx | Utilities, Class = Hx | Utilities, Class = Hx | Utilities, Class = Hx | Utilities, Class = Hx                                                   |
| Use of utility stream flag                                | UtilitySideFlag       |                       |                       | Int                   | 0 - No utility 1 - Hot side utility 2 - cold side utility               |
| Utility fluid type                                        | UtilityFluidFlag      |                       |                       | Int                   | 0 - None 1 - Water 2 - Air 3 - Steam 4 - Refrigerant 5 - Heating medium |
| Heating medium/Refrigerant component                      | Hx_UtilCompID         |                       |                       | Comp ID               |                                                                         |
| Inlet/Outlet temperatures for water, air                  |                       |                       |                       |                       |                                                                         |
| - Inlet temperature                                       | UtilityTempIn         |                       | TEMP                  | Real                  |                                                                         |
| - Outlet temperature                                      | UtilityTempOut        |                       | TEMP                  | Real                  |                                                                         |
| Saturation options for steam, heating medium, refrigerant |                       |                       |                       |                       |                                                                         |

## Table B.15A Simple Heat Exchanger Unit Operation Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                  | Attribute Name                            | Index                                     | Units                                     | Type                                      | Description                                                    |
|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|----------------------------------------------------------------|
| - Option                                  | UtilSatrnOption                           |                                           |                                           | Int                                       | 1 - Pressure 2 - Temperature                                   |
| - Saturation temp.                        | UtilityTempIn                             |                                           | TEMP                                      | Real                                      |                                                                |
| - Saturation pressure                     | UtilityPresIn                             |                                           | PRES                                      | Real                                      |                                                                |
| Zones Analysis, Class = Hx                | Zones Analysis, Class = Hx                | Zones Analysis, Class = Hx                | Zones Analysis, Class = Hx                | Zones Analysis, Class = Hx                | Zones Analysis, Class = Hx                                     |
| Calculation option                        | ZoneAnalysisFlag                          |                                           |                                           | Int                                       | 0 - No zones analysis 1 - During calculation 2 - During output |
| Number of zones                           | ZonesIn                                   |                                           |                                           | Int                                       |                                                                |
| Attached Column Configuration, Class = Hx | Attached Column Configuration, Class = Hx | Attached Column Configuration, Class = Hx | Attached Column Configuration, Class = Hx | Attached Column Configuration, Class = Hx | Attached Column Configuration, Class = Hx                      |
| Attachment present                        | AttachedSideFlag                          |                                           |                                           | Int                                       | 0 - Not attached 1 - Hot side attached 2 - Cold side attached  |
| Attached column ID                        | AttachedUnit                              |                                           |                                           | Unit ID                                   |                                                                |

## Table B.15A Simple Heat Exchanger Unit Operation Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                             | Attribute Name   | Index   | Units   | Type   | Description                                                                                     |
|--------------------------------------|------------------|---------|---------|--------|-------------------------------------------------------------------------------------------------|
| Attachment heater type               | AttachedTypeFlag |         |         | Int    | 0 - Not attached 1 - Condenser 2 - Reboiler 3 - Pumparound heater/cooler 4 - Side heater/cooler |
| Column side heater name              | ColuHeaterName   |         |         | Char   |                                                                                                 |
| Column pumparound heater/cooler name | ColuPAName       |         |         | Char   |                                                                                                 |
| Attached column tray number          | AttTrayNumber    |         |         | Int    |                                                                                                 |
| Phase of feed to attached HX         | AttFeedPhase     |         |         | Int    |                                                                                                 |
| Feed rate to attached heater/cooler  | AttachedFeedRate |         | MRAT    | Real   |                                                                                                 |

## Table B.15B Simple Heat Exchanger Unit Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                | Attribute Name           | Index                    | Units                    | Type                     | Description              |
|-----------------------------------------|--------------------------|--------------------------|--------------------------|--------------------------|--------------------------|
| HX Calculated Properties                | HX Calculated Properties | HX Calculated Properties | HX Calculated Properties | HX Calculated Properties | HX Calculated Properties |
| Parameters, Class = Hx                  | Parameters, Class = Hx   | Parameters, Class = Hx   | Parameters, Class = Hx   | Parameters, Class = Hx   | Parameters, Class = Hx   |
| Hot side product temperature            | HotProdTempCalc          |                          | TEMP                     | Real                     |                          |
| Hot side product molar liquid fraction  | HotLiqFracCalc           |                          |                          | Real                     |                          |
| Hot side temp. below bubble poInt       | HotBubbleCalc            |                          | TDIF                     | Real                     |                          |
| Hot side temp. rise above dew poInt     | HotDewCalc               |                          | TDIF                     | Real                     |                          |
| Cold side product temperature           | ColdProdTempCalc         |                          | TEMP                     | Real                     |                          |
| Cold side product molar liquid fraction | ColdLiqFracCalc          |                          |                          | Real                     |                          |
| Cold side temp.drop below bubble poInt  | ColdBubbleCalc           |                          | TDIF                     | Real                     |                          |
| Cold side temp. rise above dew poInt    | ColdDewCalc              |                          | TDIF                     | Real                     |                          |
| Duty                                    | DutyCalc                 |                          | DUTY                     | Real                     |                          |
| Hot out - cold in temperature approach  | HociCalc                 |                          | TDIF                     | Real                     |                          |
| Hot in - cold out temperature approach         | HicoCalc         |         | TDIF    | Real   |               |
| Hot out - cold out temperature approach        | HocoCalc         |         | TDIF    | Real   |               |
| Minimum of HOCI or HICO                        | MiniCalc         |         | TDIF    | Real   |               |
| Minimum Internal temperature approach          | MitaCalc         |         | TDIF    | Real   |               |
| Overall UA specification                       | UaCalc           |         | UA      | Real   |               |
| U value                                        | UvalueCalc       |         | HTCO    | Real   |               |
| Area                                           | AreaCalc         |         | AREA    | Real   |               |
| UA maximum value                               | UaMaxCalc        |         | UA      | Real   |               |
| Relative convergence tolerance for spec. value | ConvTolCalc      |         |         | Real   |               |
| LMTD correction factor (FT)                    | LmtdFactorCalc   |         |         |        |               |
| Overall exchanger Mean Temp. Difference (MTD)  | LmtdCalc         |         | TDIF    |        |               |
| Temperature crossover                   | ZoneLmtdCalc                            |                                         |                                         |                                         |                                         |
| Hot side pressure drop                  | HotPressDropCalc                        |                                         | PDIF                                    | Real                                    | dP = Pin - Pout                         |
| Cold side pressure drop                 | ColdPressDropCalc                       |                                         | PDIF                                    | Real                                    | dP = Pin - Pout                         |
| Utilities, Class = Hx                   | Utilities, Class = Hx                   | Utilities, Class = Hx                   | Utilities, Class = Hx                   | Utilities, Class = Hx                   | Utilities, Class = Hx                   |
| Inlet utility temperature               | UtilityTempCalc                         |                                         | TEMP                                    | Real                                    |                                         |
| Outlet utility temperature              | UtilityTempOutCalc                      |                                         | TEMP                                    | Real                                    |                                         |
| Utility saturation pressure             | UtilityPresCalc                         |                                         | PRES                                    | Real                                    |                                         |
| Utility flowrate                        | UtilityFlowRate                         |                                         | MRAT                                    | Real                                    |                                         |
| Utility Cp or heat value                | UtilityHeatValue                        |                                         | SPHE                                    | Real                                    |                                         |
| Combined Streams (Internal), Class = Hx | Combined Streams (Internal), Class = Hx | Combined Streams (Internal), Class = Hx | Combined Streams (Internal), Class = Hx | Combined Streams (Internal), Class = Hx | Combined Streams (Internal), Class = Hx |
| Hot side Internal feed StreamID         | MergedFeed                              | 0                                       |                                         | Strm ID                                 |                                         |
| Hot side Internal product StreamID      | MergedProduct                           | 0                                       |                                         | Strm ID                                 |                                         |
| Cold side Internal feed StreamID        | MergedFeed                              | 1                                       |                                         | Strm ID                                 |                                         |
