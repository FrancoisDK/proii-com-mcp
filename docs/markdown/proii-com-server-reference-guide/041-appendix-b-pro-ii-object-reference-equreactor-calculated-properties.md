# Appendix B: Pro II Object Reference: EquReactor Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 384-386. Docling detected 5 table(s) in this section.

## Table B.21B Equilibrium Reactor Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)


## Class = EquReactor

## EquReactor Calculated Properties

## Thermal Conditions

| Inlet temperature            | RxIntemp             | TEMP   | Real   |                                                                 |
|------------------------------|----------------------|--------|--------|-----------------------------------------------------------------|
| Outlet temperature           | OutTempCalc          | TEMP   | Real   |                                                                 |
| Inlet pressure               | RxInPres             | PRES   | Real   |                                                                 |
| Outlet pressure              | OutPresCalc          | PRES   | Real   |                                                                 |
| Calculated pressure drop     | ReactorPresDropC alc | PDIF   | Real   |                                                                 |
| Duty                         | AdiaDutyCalc         | DUTY   | Real   |                                                                 |
| Total heat of reaction       | HeatOfReaction       | ENTH   | Real   |                                                                 |
| Negative component rate flag | NegCompFlag          |        | Int    | 0 - No negative components 1 - Negative component rate detected |

## Reference Conditions, Class = EquReactor

| Reference conditions temperature for heat of reaction calcultations   | RefTemp      | TEMP   | REAL   |                      |
|-----------------------------------------------------------------------|--------------|--------|--------|----------------------|
| Reference conditions phase                                            | RefPhaseFlag |        | Int    | 1 - vapor 2 - liquid |

## Table B.21B Equilibrium Reactor Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

| Property                                   | Attribute Name                     | Index                              | Units                              | Type                               | Description                        |
|--------------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|
| Class = EquReactor                         | Class = EquReactor                 | Class = EquReactor                 | Class = EquReactor                 | Class = EquReactor                 | Class = EquReactor                 |
| Feed reference conditions stream           | RefFeedISN                         |                                    | SID                                | Char                               |                                    |
| Feed reference condition pressure          | RefFeedPres                        |                                    | PRES                               | Real                               |                                    |
| Feed reference condition enthalpy          | RefFeedEnthalpy                    |                                    | ENTH                               | Real                               |                                    |
| Product reference conditions stream        | RefProdISN                         |                                    | SID                                | Char                               |                                    |
| Product reference condition pressure       | RefProdPres                        |                                    | PRES                               | Real                               |                                    |
| Product reference condition enthalpy       | RefProdEnthalpy                    |                                    | ENTH                               | Real                               |                                    |
| Base component for heat of reaction        | HeatOfRxnBaseCo mp                 | 0 to NR - 1                        |                                    | Int                                | NR = NumberOfReactions             |
| Reference temperature for heat of reaction | HeatOfRxnRefTem p                  | 0 to NR - 1                        |                                    | Real                               |                                    |
| Merged Streams, Class = EquReactor         | Merged Streams, Class = EquReactor | Merged Streams, Class = EquReactor | Merged Streams, Class = EquReactor | Merged Streams, Class = EquReactor | Merged Streams, Class = EquReactor |
| Internal stream containing feed conditions | MergedFeed                         |                                    | SID                                | Char                               |                                    |
| Feed stream enthalpy                       | FeedEnthalpy                       |                                    | ENTH                               | Real                               |                                    |

## Table B.21B Equilibrium Reactor Calculated Properties

Read an attribute: ReactorObject.GetAttribute(AttributeName, Index)

Write an attribute: ReactorObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## Class = EquReactor

Internal stream containing product conditions

Product stream enthalpy MergedProduct SID Char

ProdEnthalpy ENTH Real

## Combined Stream Properties (Internal), Class = Stream

Temperature Temperature TEMP Real

Pressure Pressure PRES Real

Enthalpy TotalMolarEnthalpy ENTH Real

Entropy TotalMolarEntropy ENTH Real

Cp VaporMolarCp CP Real

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1

| Number of reactions    | NumberOfReaction s   |             |     | Int   |                        |
|------------------------|----------------------|-------------|-----|-------|------------------------|
| Calculated conversions | CalcConversions      | 0 to NR - 1 |     | Real  | NR = NumberOfReactions |
| Base component number  | BaseCompNumber s     | 0 to NR - 1 |     | Int   |                        |
| Base component name    | BaseCompID           | 0 to NR - 1 | SID | Char  |                        |
