# Appendix B: Pro II Object Reference: Gibbs Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 370-378. Docling detected 9 table(s) in this section.

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                         | Attribute                   | Index                       | Units                       | Type                        | Description                                           |
|--------------------------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-------------------------------------------------------|
| Class = Gibbs                                    | Class = Gibbs               | Class = Gibbs               | Class = Gibbs               | Class = Gibbs               | Class = Gibbs                                         |
| Gibbs Calculated Properties                      | Gibbs Calculated Properties | Gibbs Calculated Properties | Gibbs Calculated Properties | Gibbs Calculated Properties | Gibbs Calculated Properties                           |
| Calculated reactor outlet pressure               | OutPressCalc                |                             | PRES                        | Real                        |                                                       |
| Calculated reactor pressure drop                 | PressDropCalc               |                             | PDIF                        | Real                        |                                                       |
| Calculated Phase                                 | RXNPhaseFlag Calc           |                             |                             | Real                        |                                                       |
| Phase type                                       | PhaseTypeVect or            | 0 to NPH - 1                |                             | Real                        | NPH = Maximum no of fluid phases 1 - Vapor 2 - Liquid |
| Operating phase flag calculated                  | RXNPhaseFlag Calc           |                             |                             | Int                         |                                                       |
| Guessed phase when phase is unknown (calculated) | GuessPhaseCal c             |                             |                             | Int                         |                                                       |
| Elimination criterion Of a fluid phase           | DropPhaseCalc               |                             |                             | Real                        |                                                       |
| Initial split ratio for phase split trial        | PhaseSplitRatio Est         |                             |                             | Real                        |                                                       |
| Reactor operation flag calculated                | OperFlagCalc                |                             |                             | Int                         |                                                       |

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                            | Attribute           | Index       | Units   | Type   | Description              |
|-----------------------------------------------------|---------------------|-------------|---------|--------|--------------------------|
| Reactor temperature calculated                      | OutTempCalc         |             | TEMP    | Real   |                          |
| Allowed maximum temperature calculated              | MaxTempCalc         |             | TEMP    | Real   |                          |
| Allowed minimum temperature calculated              | MIntempCalc         |             | TEMP    | Real   |                          |
| Global Temperature Approach calculated              | GlobalTempApp rCalc |             | TDIF    | Real   |                          |
| Individual reaction Temperature approach calculated | RxnTempApprC alc    | 0 to NR - 1 | TEMP    | Real   | NR = number of reactions |
| Duty                                                | DutyCalc            |             | DUTY    | Real   |                          |
| Calculated duty                                     | CalcDuty            |             | DUTY    | Real   |                          |
| Merged stream feed temperature                      | FeedTemp            |             | TEMP    | Real   |                          |
| Merged stream feed pressure                         | InletPress          |             | PRES    | Real   |                          |
| Total heat of reaction generated.                   | TotalHOR            |             | DUTY    | Real   |                          |
| Reference state temperature for Heat of reaction    | HORRefTemp          |             | TEMP    | Real   |                          |

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                           | Attribute                   | Index                       | Units                       | Type                        | Description                          |
|----------------------------------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|--------------------------------------|
| Flash tolerance                                    | FlashTolerance              |                             |                             | Real                        |                                      |
| Dimensionless free energy (G/RT)                   | GRT                         |                             |                             | Real                        |                                      |
| Elimination criterion of a fluid phase             | DropPhaseCalc               |                             |                             | Real                        |                                      |
| Initial split ratio for phase split trial          | PhaseSplitRatio Est         |                             |                             | Real                        |                                      |
| Reactor Data, Class = Gibbs                        | Reactor Data, Class = Gibbs | Reactor Data, Class = Gibbs | Reactor Data, Class = Gibbs | Reactor Data, Class = Gibbs | Reactor Data, Class = Gibbs          |
| Unit ID                                            | UnitID                      |                             |                             | Char                        |                                      |
| Maximum iteration allowed                          | MaxIterCalc                 |                             |                             | Int                         |                                      |
| Iteration number before Start of phase split trial | StartTrialCalc              |                             |                             | Int                         |                                      |
| Frequency of phase split trial                     | TrialFreqCalc               |                             |                             | Int                         |                                      |
| Convergence tolerance                              | ConvergeTolerC alc          |                             |                             | Real                        |                                      |
| Convergence tolerance for Fibonacci search         | FibboTolerCalc              |                             |                             | Real                        |                                      |
| Gibbs energy minimization search                   | FibonacciFlag               |                             |                             | Int                         | 0 = "Interval Search" 1 = "Fibonacci |

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                        | Attribute           | Index   | Units   | Type   | Description                                                                                                                                      |
|-------------------------------------------------|---------------------|---------|---------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| method.                                         |                     |         |         |        | Search"                                                                                                                                          |
| Fugacity override flag                          | FugacityOverrid eFg |         |         | Int    |                                                                                                                                                  |
| Product estimate flag                           | ProdEstimFlagC alc  |         |         | Int    | 0 - PRO/II default initial estimate 1 - Average of all feeds 2 - User estimate (use values given by the REACTANTS entry on the ELEMENT statement |
| Physical property Evaluation option             | ThermoUpdateF gCalc |         |         | Int    | 0 - Use values from previous iteration 1 - Reevaluate values at each step of the search                                                          |
| Step change factor for X lambda update          | StepChangeLimi t    |         |         | Real   |                                                                                                                                                  |
| Convergence record (Y) at adiabatic conditions. | YvalueRecord        |         |         | Real   |                                                                                                                                                  |
| Convergence record (X) at adiabatic conditions  | XvalueRecord        |         |         | Real   |                                                                                                                                                  |

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                                                                                                                                                        | Attribute                           | Index                               | Units                               | Type                                | Description                                          |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|------------------------------------------------------|
| Feed stream number at Reference conditions                                                                                                                                      | FeedAtRefer                         |                                     |                                     | Int                                 |                                                      |
| Product stream number at Reference conditions                                                                                                                                   | ProdAtRefer                         |                                     |                                     | Int                                 |                                                      |
| Calculated phase number                                                                                                                                                         | CalcFluidPhase No                   |                                     |                                     | Int                                 |                                                      |
| Reaction Definitions, Class = Gibbs                                                                                                                                             | Reaction Definitions, Class = Gibbs | Reaction Definitions, Class = Gibbs | Reaction Definitions, Class = Gibbs | Reaction Definitions, Class = Gibbs | Reaction Definitions, Class = Gibbs                  |
| Element coefficient matrix. stored as (element group, component ID) Each column stores the value of each element group based on which a participating component is constituted. | ElementMatrixC alc                  | 0 to MSIZE                          |                                     | Real                                | MSIZE = Global component number times element number |
| Individual reaction temperature approach                                                                                                                                        | RxnTempApprC alc                    | 0 to NRXN - 1                       | TEMP                                | Real                                | NRXN - Number of reactions                           |
| Input individual reaction extent                                                                                                                                                | RxnExtentCalc                       | 0 to NRXN - 1                       | MRAT                                | Real                                | NRXN - Number of reactions                           |

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                                                                                  | Attribute           | Index          | Units   | Type   | Description                                        |
|-----------------------------------------------------------------------------------------------------------|---------------------|----------------|---------|--------|----------------------------------------------------|
| Amount of fixed component                                                                                 | FixCompMoleC alc    | 0 to NRXN C -1 | MRAT    | Real   | NRXNC = No of reacting components in each reaction |
| Maximum number of reactants in each reaction (not used). Stored as "1" if no reaction has been specified. | MaxReactant         |                |         | Int    |                                                    |
| Product estimate                                                                                          | ProdRateEstim Calc  | 0 to NRXN C -1 | MRAT    | Real   | NRXNC = No of reacting components in each reaction |
| Fixed-amount component ID                                                                                 | FixMassCompC alc    | 0 to NRXN C-1  |         | Int    | NRXNC = No of reacting components in each reaction |
| Unit flag for fixed- amount components                                                                    | FixedMassUnitC alc  | 0 to NRXN C-1  |         | Int    | NRXNC = No of reacting components in each reaction |
| Component ID for reaction extent specification                                                            | RxnExtentComp Calc  | 0 to NRXN - 1  |         | Int    | NRXN - Number of reactions                         |
| Unit type for reaction extent specification                                                               | RxnExtentBasis Calc | 0 to NRXN - 1  |         | Int    | NRXN - Number of reactions 0 - Weight 1 - Mole     |

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

Property Attribute Index Units Type Description

Unit type for product

flow rate estimate

Stoichiometric

matrix for

Coefficients.

0 to

NRXN

C -1

StoichRxnMatrix 0 to

NRXG

LO -1

Int NRXNC = No of

reacting

components in each

reaction

0 - weight

1 - Mole

Real NRXGLO = Stoich.

matrix size

Stored as data pairs: (Component stoich coefficient, reaction number).

Each column stores the stoichiometric coefficients of each participating component in a particular reaction.

| Holds feed composition              | VECB             | 0 to NRXN C -1   | Real   | NRXNC = No of reacting components in each reaction   |
|-------------------------------------|------------------|------------------|--------|------------------------------------------------------|
| Component order for Gibbs variables | GibbCompOrder    | 0 to NRXN C -1   | Int    | NRXNC = No of reacting components in each reaction   |
| Phase type                          | PhaseTypeVect or | 0 to NUMP HS-1   | Int    | NUMPHS = Max no. of fluid phase 1 = Vapor 2 = Liquid |

ProdEstimBasis

Calc

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                       | Attribute                                                                                                                                                                                                                                                                          | Index                                                                                                                                                                                                                                                                              | Units                                                                                                                                                                                                                                                                              | Type                                                                                                                                                                                                                                                                               | Description                                                                                                                                                                                                                                                                        |
|------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Kvalue method flag                             | FugacityMethod                                                                                                                                                                                                                                                                     | 0 to NRXN C -1                                                                                                                                                                                                                                                                     |                                                                                                                                                                                                                                                                                    | Int                                                                                                                                                                                                                                                                                | NRXNC = No of reacting components in each reaction                                                                                                                                                                                                                                 |
| Number of reactions with Extent specification. | NumOfRxnExte nt                                                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                    | Int                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                    |
| No. of comps with fixed rates                  | NumFixedMass                                                                                                                                                                                                                                                                       |                                                                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                    | Int                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                    |
| Number of fixed components including inerts    | NumFixCompDe riv                                                                                                                                                                                                                                                                   |                                                                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                                                    | Int                                                                                                                                                                                                                                                                                |                                                                                                                                                                                                                                                                                    |
| Derived component reaction flag.               | DerivCompReac tFg                                                                                                                                                                                                                                                                  | 0 to NRXN C-1                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                                                    | Int                                                                                                                                                                                                                                                                                | NRXNC = No of reacting components in each reaction                                                                                                                                                                                                                                 |
|                                                | 1. If Stoich data is specified then flag = 1 for specified components Else flag = 0 2. Else If element reactant is specified then flag = 1 for specified components Else flag = 0 3. Else If element composition is specified then flag = 1 for specified components Else flag = 0 | 1. If Stoich data is specified then flag = 1 for specified components Else flag = 0 2. Else If element reactant is specified then flag = 1 for specified components Else flag = 0 3. Else If element composition is specified then flag = 1 for specified components Else flag = 0 | 1. If Stoich data is specified then flag = 1 for specified components Else flag = 0 2. Else If element reactant is specified then flag = 1 for specified components Else flag = 0 3. Else If element composition is specified then flag = 1 for specified components Else flag = 0 | 1. If Stoich data is specified then flag = 1 for specified components Else flag = 0 2. Else If element reactant is specified then flag = 1 for specified components Else flag = 0 3. Else If element composition is specified then flag = 1 for specified components Else flag = 0 | 1. If Stoich data is specified then flag = 1 for specified components Else flag = 0 2. Else If element reactant is specified then flag = 1 for specified components Else flag = 0 3. Else If element composition is specified then flag = 1 for specified components Else flag = 0 |
| Compact stoichiometry matrix for reactant ID   | StoichRxnID                                                                                                                                                                                                                                                                        | 0 to -1                                                                                                                                                                                                                                                                            | NRXGLO                                                                                                                                                                                                                                                                             | Char                                                                                                                                                                                                                                                                               | NRXGLO - Stoich. matrix size (compact)                                                                                                                                                                                                                                             |
|                                                | Copied from Reaction Data section. Stored as (component ID, reaction). Each column stores the component ID of each                                                                                                                                                                 | Copied from Reaction Data section. Stored as (component ID, reaction). Each column stores the component ID of each                                                                                                                                                                 | Copied from Reaction Data section. Stored as (component ID, reaction). Each column stores the component ID of each                                                                                                                                                                 | Copied from Reaction Data section. Stored as (component ID, reaction). Each column stores the component ID of each                                                                                                                                                                 | Copied from Reaction Data section. Stored as (component ID, reaction). Each column stores the component ID of each                                                                                                                                                                 |

## Table B.20B Gibbs Reactor Unit Operation Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                      | Attribute                                         | Index Units                                       | Type                                              | Description                                       |
|-----------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|
|                                               | participating component in a particular reaction. | participating component in a particular reaction. | participating component in a particular reaction. | participating component in a particular reaction. |
| Adiabatic error flag                          | AdiabaticErrorFla g                               |                                                   | Int                                               |                                                   |
| Phase error flag                              | PhaseErrorFlag                                    |                                                   | Int                                               |                                                   |
| Heat Balance FLAG                             | NoHeatBalanceF lag                                |                                                   | Int                                               |                                                   |
| Merged Streams, Class = Gibbs                 | Merged Streams, Class = Gibbs                     | Merged Streams, Class = Gibbs                     | Merged Streams, Class = Gibbs                     | Merged Streams, Class = Gibbs                     |
| Internal stream containing feed conditions    | MergedFeed                                        | SID                                               | Char                                              |                                                   |
| Internal stream containing product conditions | MergedProduct                                     | SID                                               | Char                                              |                                                   |

## Combined Stream Properties (Internal), Class = Stream

Temperature Temperature TEMP Real

Pressure Pressure PRES Real

Enthalpy TotalMolarEnthal

Entropy py

TotalMolarEntrop

Cp

y

VaporMolarCp ENTH Real

ENTR Real

CP Real

All standard stream properties like Mole Fractions, Weight Fractions of various
