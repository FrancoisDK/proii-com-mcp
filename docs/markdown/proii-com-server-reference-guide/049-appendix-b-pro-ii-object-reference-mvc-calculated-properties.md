# Appendix B: Pro II Object Reference: MVC Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 443-444. Docling detected 2 table(s) in this section.

## Table B.26Multi-variable Controller Unit Operation

Read an attribute: MVCObject.GetAttribute(AttributeName, Index)

Write an attribute: MVCObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## MVC Calculated Properties

| Property             | Attribute Name     | Index   | Units   | Type    | Description                                             |
|----------------------|--------------------|---------|---------|---------|---------------------------------------------------------|
| Execution flag       | RunFlag            |         |         | Integer | 0 = never executed 1 = ran at least once                |
| Nc, Current cycle    | CurrCycle          |         |         | Integer | Current cycle number                                    |
| Do Not Stop Option   | NostopFlagCalc     |         |         | Integer | 0 = No Stop not active 1 = No Stop is active            |
| Solved flag          | SoluFlag           |         |         | Integer | 0 = never executed 1 = solved 2 or more = failed, error |
| Total cycles solved  | TotNumOfCyclesR un |         |         | Integer | Count of completed cycles                               |
| Number of best cycle | CycleWithSmSqdE rr |         |         | Integer | Cycle having smallest err                               |
| Print option         | PrintFlagCalc      |         |         | Integer | 0 = None 1 = Summary or Partial 2 = Full                |
| Plot Option          | PlotFlagCalc       |         |         | Integer | 0 = No plots 1 = generate plots                         |

## Table B.26Multi-variable Controller Unit Operation

Read an attribute: MVCObject.GetAttribute(AttributeName, Index)

Write an attribute: MVCObject.PutAttribute(AttributeName, Index)

| Property                         | Attribute Name   | Index     | Units   | Type    | Description                                              |
|----------------------------------|------------------|-----------|---------|---------|----------------------------------------------------------|
| UOM classes for SPEC's           | SpecUnitClasses  | 0 to Ns-1 |         | Integer | Class of UOM used by each SPEC (App. A)                  |
| SPEC Max Error, scaled           | ScaledMaxErrCalc |           | ~       | Real    | The single maximum SPEC error, scaled                    |
| SPEC Relative errors, calculated | SpecRelErrs      | 0 to Ns-1 | ~       | Real    | Error found. See above for UOM classes                   |
| SPEC values, calculated          | SpecVals         | 0 to Ns-1 | ~       | Real    | Computed values for each SPEC. See above for UOM classes |
| UOM classes for VARY's           | VarUnitClasses   | 0 to Ns-1 |         | Integer | Class of UOM used by each SPEC (App. A)                  |
| VARY values, most recently used  | VarValsLastUsed  | 0 to Nv-1 | ~       |         | VARY values See class of UOM above.                      |
| Step sizes for VARY's            | VarStepVals      | 0 to Nv-1 | ~       |         | Increment applied to each VARY. See class of UOM above.  |
