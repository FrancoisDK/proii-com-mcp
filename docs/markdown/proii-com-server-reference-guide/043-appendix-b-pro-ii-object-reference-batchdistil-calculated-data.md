# Appendix B: Pro II Object Reference: BatchDistil Calculated Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 411-414. Docling detected 4 table(s) in this section.

## Table B.22B Batch Distillation Unit Operation Calculated Properties

Read an attribute: BatchDistil Object.GetAttribute(AttributeName,Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName,Index)

## Class = BatchDistil

| Property                                            | Attribute Name              | Index                       | Units                       | Type                        | Description                                                                  |
|-----------------------------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|------------------------------------------------------------------------------|
| BatchDistil Calculated Data                         | BatchDistil Calculated Data | BatchDistil Calculated Data | BatchDistil Calculated Data | BatchDistil Calculated Data | BatchDistil Calculated Data                                                  |
| VLE/VLLE FLAG                                       | StageVLLEThermoM eth        |                             |                             | Int vector                  | 1 - VLE 2 - VLLE                                                             |
| Number of liquid phases on tray                     | StageNumLiqPhases           |                             |                             | Int vector                  | 1 - one liquid Phase on tray 2 - two liquid phases on tray                   |
| Thermo method code for each tray                    | StgThermoMethod             |                             |                             | Int vector                  |                                                                              |
| Calculation method                                  | CalculationMethod           |                             |                             | Int scalar                  | 1 - SURE, 2 - FAST, 3 - IO, 4 - EXDIST                                       |
| Index of object containing data for a given summary | SummaryObjInd               |                             |                             | Int vector                  |                                                                              |
| Index in given object for time                      | SummaryIndInObj             |                             |                             | Int vector                  | Index in a given object for the time- slice corresponding to a given summary |
| Total number of summary (snapshot) reports          | NumOfSummaries              |                             |                             | Int scalar                  |                                                                              |

## Table B.22B Batch Distillation Unit Operation Calculated Properties

Read an attribute: BatchDistil Object.GetAttribute(AttributeName,Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName,Index)

## Class = BatchDistil

| Property                                 | Attribute Name    | Index Units   | Type        | Description                            |
|------------------------------------------|-------------------|---------------|-------------|----------------------------------------|
| Index: calculation order to inside order | IndexCalcToInside |               | Int vector  |                                        |
| Index: inside order to calculation order | IndexInsideToCalc |               | Int vector  |                                        |
| Top vapor rate                           | TopVaporRate      |               | Real scalar | current top vapor rate                 |
| Reflux ratio                             | RefluxRatio       |               | Real scalar | current reflux ratio                   |
| Distillate rate                          | DistillateRate    |               | Real scalar | current distillate rate                |
| PrInt Interval                           | PrIntInterval     | TIME          | Real scalar | current prInt Interval                 |
| Actual maximum simulation time           | ActualMaxTime     | TIME          | Real scalar | Actual max. time reached in simulation |
| Condenser Tube passes                    | CondHXTubePass    |               | Int scalar  | Tube Passes of Hx used as Condenser    |
| Condenser Shell passes                   | CondHxShellPass   |               | Int scalar  | Shell Passes of Hx used as Condenser   |
| Condenser area                           | CondHxAreaCalc    | AREA          | Real scalar | Area of Hx used as Condenser           |
| U Value of Hx used as Condenser          | CondHxUvalueCalc  | HTCO          | Real scalar | U Value of Hx used as Condenser        |

## Table B.22B Batch Distillation Unit Operation Calculated Properties

Read an attribute: BatchDistil Object.GetAttribute(AttributeName,Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName,Index)

## Class = BatchDistil

| Property                                  | Attribute Name     | Index Units   | Type        | Description                               |
|-------------------------------------------|--------------------|---------------|-------------|-------------------------------------------|
| Ft Factor of Hx used as Condenser         | CondHxFtFactorCalc |               | Real scalar | Ft Factor of Hx used as Condenser         |
| LMTD OF HX                                | LmtdFactor         | TDIF          | Real scalar | LMTD OF HX                                |
| HX duty                                   | HxDuty             | DUTY          | Real scalar | HX duty                                   |
| Area of Hx used as Reboiler               | ReboilAreaCalc     | AREA          | Real scalar | Area of Hx used as Reboiler               |
| U Value of Hx used as Reboiler            | ReboilHxUvalueCalc | HTCO          | Real scalar | U Value of Hx used as Reboiler            |
| Reboiler LMTD factor                      | ReboilLmtdFactor   |               | Real scalar | Reboiler LMTD factor                      |
| efficiency factor for tray efficiencies   | TrayEffFactCalc    |               | Real scalar | efficiency factor for tray efficiencies   |
| Reboiler HX DUTY                          | ReboilHxDuty       | DUTY          | Real scalar | Reboiler HX DUTY                          |
| Component efficiencies for second methods | TrayCompEffThird   |               | Real vector | Component efficiencies for second methods |
| Secondary tray efficiency                 | TrayEffSecondary   |               | Real vector | Secondary tray efficiency                 |
| Rate of charge                            | ChargeRate         |               | Real vector | Rate of charge                            |

## Table B.22B Batch Distillation Unit Operation Calculated Properties

Read an attribute: BatchDistil Object.GetAttribute(AttributeName,Index)

Write an attribute: BatchDistil Object.PutAttribute(AttributeName,Index)

## Class = BatchDistil

| Property                                | Attribute Name     | Index Units   | Type        | Description                                |
|-----------------------------------------|--------------------|---------------|-------------|--------------------------------------------|
| Charge duration                         | ChargeDuration     | TIME          | Real vector | Charge duration                            |
| Rate of draw                            | DrawRate           |               | Real vector | Rate of draw                               |
| Draw duration                           | DrawDuration       | TIME          | Real vector | Draw duration                              |
| Time for summary report                 | SummaryTime        | TIME          | Real vector | Time for a given summary (snapshot) report |
| Final cumulative amount used for charge | ChargeAmountFinal  |               | Real vector | Final cumulative amount used for charge    |
| Final cumulative amount sent to product | ProductAmountFinal |               | Real vector | Final cumulative amount sent to product    |
| Rate of coolant                         | CoolantRate        |               | Real vector | Rate of coolant                            |
| coolant Pressure drop                   | CoolantPressDp     | PDIF          | Real vector | coolant Pressure drop                      |
| Rate of reboiler utility                | ReboilerRate       |               | Real vector | Rate of reboiler utility                   |
| Reboiler fluid pressure drop            | ReboilerPressDp    | PDIF          | Real vector | Reboiler fluid pressure drop - Input       |
