# Appendix B: Pro II Object Reference: Controller Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 441-441. Docling detected 1 table(s) in this section.

## Table B.25Controller Unit Operation

Read an attribute: ControllerObject.GetAttribute(AttributeName, Index)

Write an attribute: ControllerObject.PutAttribute(AttributeName, Index)

| Property                        | Attribute Name                  | Index                           | Units                           | Type                            | Description                                                                  |
|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|------------------------------------------------------------------------------|
| Class = Controller              | Class = Controller              | Class = Controller              | Class = Controller              | Class = Controller              | Class = Controller                                                           |
| Controller Input Data           | Controller Input Data           | Controller Input Data           | Controller Input Data           | Controller Input Data           | Controller Input Data                                                        |
| Descriptive name                | UnitName                        |                                 |                                 | Char                            | 40 char max                                                                  |
| Maximum iterations              | MaxIterations                   |                                 |                                 | Integer                         | Maximum allowed trials to converge                                           |
| Trial printout flag             | PrintTrialFlag                  |                                 |                                 | Integer                         | 0 = do not print 1 = print                                                   |
| Return Unit ID                  | ReturnUnit                      |                                 |                                 | Char                            | 12 characters max Control transfer to this unit op after controller finishes |
| Controller CalculatedProperties | Controller CalculatedProperties | Controller CalculatedProperties | Controller CalculatedProperties | Controller CalculatedProperties | Controller CalculatedProperties                                              |
| Execution counter               | RunFlag                         |                                 |                                 | Integer                         | 0 = never ran >0 = count of executed trials (Nt)                             |
| Final value of VARY             | LastVaryValue                   |                                 | ~                               | Real                            | Last value applied to the VARY statement                                     |
| Spec Values                     | SpecHist                        | 0 to Ns-1                       | ~                               | Real                            | Values of SPEC after each execution                                          |
| Vary values                     | VaryHist                        | 0 to Nv-1                       | ~                               | Real                            | Values of VARY after each execution                                          |
