# Appendix B: Pro II Object Reference: BatReactor Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 415-428. Docling detected 15 table(s) in this section.

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                                     | Attribute Name                               | Index                                        | Units                                        | Type Description                                       |
|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|--------------------------------------------------------|
| Class = BatReactor                           | Class = BatReactor                           | Class = BatReactor                           | Class = BatReactor                           | Class = BatReactor                                     |
| BatReactor Input Data                        | BatReactor Input Data                        | BatReactor Input Data                        | BatReactor Input Data                        | BatReactor Input Data                                  |
| Descriptive name                             | UnitName                                     |                                              |                                              | Char 40 char max                                       |
| Feeds, Class = BatReactor                    | Feeds, Class = BatReactor                    | Feeds, Class = BatReactor                    | Feeds, Class = BatReactor                    | Feeds, Class = BatReactor                              |
| Number of feeds                              | CurrentFeeds                                 |                                              |                                              | Integer                                                |
| Feed StreamIDs                               | FeedData                                     | 0 to NF-1                                    |                                              | StrmID NF=CurrentFeeds                                 |
| Products, Class = BatReactor                 | Products, Class = BatReactor                 | Products, Class = BatReactor                 | Products, Class = BatReactor                 | Products, Class = BatReactor                           |
| Number of products                           | CurrentProducts                              |                                              |                                              | Integer                                                |
| Product StreamIDs                            | ProductData                                  | 0 to NP-1                                    |                                              | StrmID NP=CurrentProduct s                             |
| Product stream phases                        | ProductStoreData                             | 0 to NP-1                                    |                                              | Integer 0-Unspecified 1-Vapor 2-Liquid 3-Solid 4-Mixed |
| Batch Reactor Conditions, Class = BatReactor | Batch Reactor Conditions, Class = BatReactor | Batch Reactor Conditions, Class = BatReactor | Batch Reactor Conditions, Class = BatReactor | Batch Reactor Conditions, Class = BatReactor           |
| Reaction set number                          | RxnSetNumIn                                  |                                              |                                              | Integer                                                |
| Number of reactions                          | NumOfRxn                                     |                                              |                                              | Integer                                                |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                                       | Attribute Name     | Index   | Units   | Type Description                                                              |
|------------------------------------------------|--------------------|---------|---------|-------------------------------------------------------------------------------|
| Kinetics Type                                  | KineticsTypeIn     |         |         | Integer 1 - Power Law Model, 2 - User Added Subroutine, 3 - In-Line Procedure |
| Composition basis for kinetic rate             | BasisForKineticsIn |         |         | Integer 1 - Concentration, 4 - Liquid activity                                |
| Number of utilities specified                  | NumOfUtilities     |         |         | Integer                                                                       |
| Flag for Integration method                    | IntMethodFlag      |         |         | Integer 1 - LSODA                                                             |
| Flag for All components profile                | AllFlagIn          |         |         | Integer 0 - No components, 1 - All components, 2 - Selected components        |
| Basis for concentration profile                | BasisForConcProfIn |         |         | Integer 1 - Mole, 2 - Weight                                                  |
| Flag for policy prInt out                      | PolicyPrIntFlagIn  |         |         | Integer 1 - Partial, 2 - Complete                                             |
| Number of components for concentration profile | NumOfCompPrIntIn   |         |         | Integer                                                                       |
| Number of poInts for profile prIntout          | NumOfPntForProf    |         |         | Integer                                                                       |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                              | Attribute Name   | Index   | Units   | Type           | Description   |
|---------------------------------------|------------------|---------|---------|----------------|---------------|
| Number of policies specified          | NumOfPolicy      |         |         | Integer        |               |
| Local count of number of components   | NumOfComp        |         |         | Integer        |               |
| User added kinetics vec. len. IDATA   | IDATACount       |         |         | Integer        |               |
| User added kinetics vec. len. RDATA   | RDATACount       |         |         | Integer        |               |
| User added kinetics vec. len. SUPPLE  | SuppleCount      |         |         | Integer        |               |
| user-added in-line procedure number   | ProcedureIDIn    |         |         | Integer        |               |
| user-added kinetics subroutine number | USKINIDIn        |         |         | Integer        |               |
| Reaction number                       | RxnNum           |         |         | Integer Vector |               |
| Base component number                 | BaseCompIn       |         |         | Integer Vector |               |
| Index number of component             | IndexNumOfComp   |         |         | Integer Vector |               |
| ID for user added kinectics           | KineticsIDIn     |         |         | Integer Vector |               |
| Utility ID                            | UtilityID        |         |         | Integer Vector |               |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                                           | Attribute Name   | Index   | Units   | Type           | Description                                                        |
|----------------------------------------------------|------------------|---------|---------|----------------|--------------------------------------------------------------------|
| Flag for utility type                              | UtilityTypeFlag  |         |         | Integer Vector | 1 - Water, 2 - Air, 3 - Refrigerant, 4 - Steam, 5 - heating medium |
| Component number for heating medium or refrugerant | UtilityCompNumIn |         |         | Integer Vector |                                                                    |
| IDATA entries for user added kinetics              | UserAddedIDATAIn |         |         | Integer Vector |                                                                    |
| Component number for concentration                 | PrIntCompNumIn   |         |         | Integer Vector |                                                                    |
| Policy ID                                          | PolicyID         |         |         | Integer Vector |                                                                    |
| Policy analysis execution flag                     | PolicyExecFlag   |         |         | Integer Vector | 1 - Single, 2 - Multiple                                           |
| Reactor flag on START statement                    | StartReactorFlag |         |         | Integer Vector |                                                                    |
| Basis for variables on START                       | StartBasisFlagIn |         |         | Integer Vector | 1 - Mole, 2 -Weight, 3 - LV                                        |
| Approach flag on START statement                   | StartApprFlagIn  |         |         | Integer Vector | 1 - Either, 2 - Above, 3 - Below                                   |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                           | Attribute Name     | Index   | Units   | Type           | Description                                                      |
|------------------------------------|--------------------|---------|---------|----------------|------------------------------------------------------------------|
| All/Any flag on START statement    | StartAllAnyFlag    |         |         | Integer Vector | 1 - Any, 2 - All                                                 |
| Starting component numbe           | StartingCompNumIn  |         |         | Integer Vector |                                                                  |
| Ending component number            | EndingCompNumIn    |         |         | Integer Vector |                                                                  |
| Trigger type on START statement    | StartTriggerType   |         |         | Integer Vector | 1 - Time, 2 - Temperature, 3 - Fraction, 4 - Percent, 5 - Amount |
| Flag for RXUNTIL statement         | PolicyRxuntilFlag  |         |         | Integer Vector | 0 - Not specified, 1 - Specified                                 |
| Approach flag on RXUNTIL statement | RxuntilApprFlagIn  |         |         | Integer Vector | 1 - From either above or below. 2 - From above, 3 - From below   |
| Component number                   | RxuntilCompNumIn   |         |         | Integer Vector |                                                                  |
| Basis for variables on RXUNTIL     | RxuntilBasisFlagIn |         |         | Integer Vector | 1 - Mole, 2 - Weight                                             |
| Flag for CHARGE statement          | PolicyChargeFlag   |         |         | Integer Vector | 0 - Not specified, 1 - Specified                                 |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                                                           | Attribute Name                                                     | Index               | Units Type     | Description                                                                         |
|--------------------------------------------------------------------|--------------------------------------------------------------------|---------------------|----------------|-------------------------------------------------------------------------------------|
| StreamID for CHARGE statement                                      | StrmIDForCharge                                                    |                     | Integer Vector |                                                                                     |
| Basis for AMOUNT on CHARGE                                         | ChargeBasisFlagIn                                                  |                     | Integer Vector | 1 - Mole, 2 - Weight, 3 - LV                                                        |
| Basis for RATE on CHARGE                                           | RateBasisFlagIn                                                    |                     | Integer Vector | 1 - Mole, 2 - Weight, 3 - LV                                                        |
| Flag for DISCHARGE statement                                       | Flag for DISCHARGE statement                                       | PolicyDischgFlag    | Integer Vector | 0 - Not specified, 1 - Specified, 2 - Specified with DTIME, 3 - Specified with Rate |
| Basis for RATE on DISCHARGE                                        | Basis for RATE on DISCHARGE                                        | DischgBasisFlagIn   | Integer Vector | 1 - Mole, 2 - Weight, 3 - LV                                                        |
| Flag for HEAT/COOL statement                                       | Flag for HEAT/COOL statement                                       | PolicyHeatCoolFla g | Integer Vector | 0 - Not specified, 1 - Heat specified, 2 - Cool specified                           |
| Utility ID on HEAT/COOL statement                                  | Utility ID on HEAT/COOL statement                                  | HeatCoolUtilityID   | Integer Vector |                                                                                     |
| Number of values specified for FRACTION,PERCENT or AMOUNT on START | Number of values specified for FRACTION,PERCENT or AMOUNT on START | NumOfValIn          | Integer Vector |                                                                                     |
| Preexponential Factor WT UOM                                       | Preexponential Factor WT UOM                                       | PEXPWTUOMIn         | Integer Vector |                                                                                     |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                          | Attribute Name      | Index   | Units   | Type           | Description   |
|-----------------------------------|---------------------|---------|---------|----------------|---------------|
| Preexponential Factor LIQV UOM    | PEXPLIQVUOMIn       |         |         | Integer Vector |               |
| Preexponential Factor PRES UOM    | PEXPPRESUOMIn       |         |         | Integer Vector |               |
| Preexponential Factor TEMP UOM    | PEXPTEMPUOMIn       |         |         | Integer Vector |               |
| Preexponential Factor TIME UOM    | PEXPTIMEUOMIn       |         |         | Integer Vector |               |
| Total cycle time                  | TotalCycleTimeIn    |         | TIME    | Real scalar    |               |
| Average charge time               | AvgChargeTimeIn     |         | TIME    | Real scalar    |               |
| Average heating time              | AvgHeatTimeIn       |         | TIME    | Real scalar    |               |
| Average cooling time              | AvgCoolTimeIn       |         | TIME    | Real scalar    |               |
| Average discharge time            | AvgDischgTimeIn     |         | TIME    | Real scalar    |               |
| Average cleaning time             | AvgCleanTimeIn      |         | TIME    | Real scalar    |               |
| Standard deviation - charge time  | StdDevChargeTimeI n |         | TIME    | Real scalar    |               |
| Standard deviation - heating time | StdDevHeatTimeIn    |         | TIME    | Real scalar    |               |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                            | Attribute Name     | Index   | Units   | Type        | Description   |
|-------------------------------------|--------------------|---------|---------|-------------|---------------|
| Standard deviation - cooling time   | StdDevCoolTimeIn   |         | TIME    | Real scalar |               |
| Standard deviation - discharge time | StdDevDischgTimeIn |         | TIME    | Real scalar |               |
| Standard deviation - clean time     | StdDevCleanTimeIn  |         | TIME    | Real scalar |               |
| Time increment                      | TimeIncrementIn    |         | TIME    | Real scalar |               |
| Step size Runge Kutta method        | RungeStepSizeIn    |         | TIME    | Real scalar |               |
| Tolerance for Gear & LSODA methods  | ToleranceIn        |         |         | Real scalar |               |
| Maximum overall time                | MaximumTimeIn      |         | TIME    | Real scalar |               |
| Maximum process temperature         | MaximumTempIn      |         | TEMP    | Real scalar |               |
| Minimum process temperature         | MinimumTempIn      |         | TEMP    | Real scalar |               |
| Start time for profiles             | StartTimeProfIn    |         | TIME    | Real scalar |               |
| Time increment for profiles         | TimeIncreProfIn    |         | TIME    | Real scalar |               |
| Reactor volume Input                | ReactorVolIn       |         | LIQV    | Real scalar |               |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                             | Attribute Name      | Index   | Units   | Type        | Description                                  |
|--------------------------------------|---------------------|---------|---------|-------------|----------------------------------------------|
| Tolerance for concentration          | ConcToleranceIn     |         | FRAC    | Real scalar |                                              |
| Tolerance for temperature            | TempToleranceIn     |         | TEMP    | Real scalar |                                              |
| Tolerance for pressure               | PresToleranceIn     |         | PRES    | Real scalar |                                              |
| Preexponential factors               | PexpFactorsIn       |         |         | Real vector |                                              |
| Activation energy                    | ActivationEnergyIn  |         | ENTH    | Real vector |                                              |
| Temperature exponent                 | TempExponentIn      |         |         | Real vector |                                              |
| Reaction order                       | RxnOrderIn          |         |         | Real vector | Reaction order of component in each reaction |
| Inlet temperature of utility         | InletTempUtilityIn  |         | TEMP    | Real vector |                                              |
| Outlet temperature of utility        | OutletTempUtilityIn |         | TEMP    | Real vector |                                              |
| Saturation temperature of utility    | SaturationTempIn    |         | TEMP    | Real vector |                                              |
| Saturation pressure of utility       | SaturationPressIn   |         | PRES    | Real vector |                                              |
| RDATA entries for use-added kinetics | UserAddedRDATAIn    |         |         | Real vector |                                              |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                                     | Attribute Name      | Index   | Units   | Type        | Description   |
|----------------------------------------------|---------------------|---------|---------|-------------|---------------|
| Supplemental entries for user added kinetics | UserAddedSuppleIn   |         |         | Real vector |               |
| Time trigger on START statement              | StartTimeIn         |         | TIME    | Real vector |               |
| Temp trigger on START statement              | StartTempIn         |         | TEMP    | Real vector |               |
| Fraction trigger on START statement          | StartFracIn         |         | FRAC    | Real vector |               |
| Percent trigger on START statement           | StartPctIn          |         | PCT     | Real vector |               |
| Amount trigger on START statement            | StartAmountIn       |         |         | Real vector |               |
| Time trigger on RXUNTIL statement            | RxuntilTimeIn       |         | TIME    | Real vector |               |
| Incremental time on RXUNTIL statement        | RxuntilIncrTimeIn   |         | TIME    | Real vector |               |
| Temp trigger on RXUNTIL statement            | RxuntilTempIn       |         | TEMP    | Real vector |               |
| Fraction trigger on RXUNTIL statement        | RxuntilFracIn       |         | FRAC    | Real vector |               |
| Percent trigger on RXUNTIL statement         | RxuntilPctIn        |         | PCT     | Real vector |               |
| Conversion trigger on RXUNTIL                | RxuntilConversionIn |         |         | Real vector |               |

## Table B.23A Batch Reactor Unit Operation Input Data

Read an attribute: BatReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name   | Index   | Units   | Type        | Description   |
|------------------------------------------|------------------|---------|---------|-------------|---------------|
| Amount on CHARGE statement               | ChargeAmountIn   |         |         | Real vector |               |
| Rate on CHARGE statement                 | ChargeRateIn     |         |         | Real vector |               |
| Incremental time on CHARGE statement     | ChargeIncrTimeIn |         | TIME    | Real vector |               |
| Rate on DISCHARGE statement              | DischgRateIn     |         |         | Real vector |               |
| Incremental time on DISCHARGE statement  | DischgIncrTimeIn |         | TIME    | Real vector |               |
| Temperature on HEAT statement            | HeatTempIn       |         | TEMP    | Real vector |               |
| Tempearture difference on HEAT statement | HeatTempDiffIn   |         | TDIF    | Real vector |               |
| Duty on HEAT statement                   | HeatDutyIn       |         | DUTY    | Real vector |               |
| Incremental time on HEAT statement       | HeatIncrTimeIn   |         | TIME    | Real vector |               |

## Table B.23B Batch Reactor Unit Operation Calculated Properties

Read an attribute: BatReactorObject.GetAttribute(AttributeName,Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName,Index)

| Property                           | Attribute Name                   | Index                            | Units                            | Type                             | Description                                |
|------------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|--------------------------------------------|
| Class = BatReactor                 | Class = BatReactor               | Class = BatReactor               | Class = BatReactor               | Class = BatReactor               | Class = BatReactor                         |
| BatReactor Calculated Properties   | BatReactor Calculated Properties | BatReactor Calculated Properties | BatReactor Calculated Properties | BatReactor Calculated Properties | BatReactor Calculated Properties           |
| Number of profile poInts           | NumOfActualPnt                   |                                  |                                  | Integer                          | Number of actual poInts for profile poInts |
| Number of policy executions        | PolicyExecCounter                |                                  |                                  | Integer Vector                   | Number of policy executions                |
| Total heat of reaction             | TotalHeatOfRxn                   |                                  | ENTH                             | Real                             | Total heat of reaction                     |
| Reactor volume                     | ReactorVol                       |                                  | LIQV                             | Real                             | Reactor volume                             |
| Overall rates for each component   | OverallCompRates                 |                                  |                                  | Real Vector                      | Overall rates for each component           |
| The (-E/RT) term for each reaction | ERTs                             |                                  |                                  | Real Vector                      | The (-E/RT) term for each reaction         |
| Flowrate of utility                | FlowRateOfUtility                |                                  | MRAT                             | Real Vector                      | Flowrate of utility                        |
| Concentration profile              | ConcProfile                      |                                  |                                  | Real Vector                      | Concentration profile for all components   |
| Temperature profile                | TempProfile                      |                                  | TEMP                             | Real Vector                      | Temperature profile                        |
| Heat profile                       | HeatProfile                      |                                  | DUTY                             | Real Vector                      | Heat profile                               |

## Table B.23B Batch Reactor Unit Operation Calculated Properties

Read an attribute: BatReactorObject.GetAttribute(AttributeName,Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName,Index)

| Property                      | Attribute Name     | Index              | Units              | Type               | Description                          |
|-------------------------------|--------------------|--------------------|--------------------|--------------------|--------------------------------------|
| Class = BatReactor            | Class = BatReactor | Class = BatReactor | Class = BatReactor | Class = BatReactor | Class = BatReactor                   |
| Volume profile                | VolProfile         |                    | LIQV               | Real Vector        | Volume profile (liquid phase)        |
| Moles of components in feed   | FeedCompMoles      |                    |                    | Real Vector        | Moles of components in feed          |
| Moles of component reacted    | CompMolesReacted   |                    |                    | Real Vector        | Moles of component reacted           |
| Moles of component in product | ProdCompMoles      |                    |                    | Real Vector        | Moles of component in product        |
| Start time for an action      | ActionStartTime    |                    | TIME               | Real Vector        | Start time for an action             |
| End time for an action        | ActionEndTime      |                    | TIME               | Real Vector        | End time for an action               |
| Time for profile poInts       | TimeProfile        |                    | TIME               | Real Vector        | Time for profile poInts              |
| Total volume profile          | TotalVolProfile    |                    |                    | Real Vector        | Total volume profile                 |
| Amount of feed stream         | AmtOfFeedUsed      |                    |                    | Real Vector        | Amount of feed stream fed to reactor |
| Vapor volume profile          | VaporVolProfile    |                    |                    | Real Vector        | Vapor volume profile                 |

## Table B.23B Batch Reactor Unit Operation Calculated Properties

Read an attribute: BatReactorObject.GetAttribute(AttributeName,Index)

Write an attribute: BatReactorObject.PutAttribute(AttributeName,Index)

Property Attribute Name Index Units Type Description

## Class = BatReactor

Pressure profile PressureProfile PRES Real

## Merged Streams, Class = BatReactor

| Internal stream containing feed conditions    | MergedFeed    | SID   | Char   |
|-----------------------------------------------|---------------|-------|--------|
| Feed stream enthalpy                          | FeedEnthalpy  | DUTY  | Real   |
| Internal stream containing product conditions | MergedProduct | SID   | Char   |
| Product stream enthalpy                       | ProdEnthalpy  | DUTY  | Real   |

## Combined Stream Properties (Internal), Class = Stream

| Temperature   | Temperature        | TEMP   | Real   |
|---------------|--------------------|--------|--------|
| Pressure      | Pressure           | PRES   | Real   |
| Enthalpy      | TotalMolarEnthalpy | ENTH   | Real   |
| Entropy       | TotalMolarEntropy  | ENTR   | Real   |
| Cp            | VaporMolarCp       | CP     | Real   |

Vector Pressure profile

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1
