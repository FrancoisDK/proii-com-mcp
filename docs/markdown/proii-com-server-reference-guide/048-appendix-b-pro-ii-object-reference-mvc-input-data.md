# Appendix B: Pro II Object Reference: MVC Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 442-442. Docling detected 1 table(s) in this section.

## Table B.26Multi-variable Controller Unit Operation

Read an attribute: MVCObject.GetAttribute(AttributeName, Index)

Write an attribute: MVCObject.PutAttribute(AttributeName, Index)

| Property          | Attribute Name   | Index          | Units          | Type           | Description                                                           |
|-------------------|------------------|----------------|----------------|----------------|-----------------------------------------------------------------------|
| Class = MVC       | Class = MVC      | Class = MVC    | Class = MVC    | Class = MVC    | Class = MVC                                                           |
| MVC Input Data    | MVC Input Data   | MVC Input Data | MVC Input Data | MVC Input Data | MVC Input Data                                                        |
| Descriptive name  | UnitName         |                |                | Char           | 40 characters maximum                                                 |
| Return Unit ID    | ReturnUnit       |                |                | Char           | 12 characters max Control transfer to this unit op after MVC finishes |
| Ns, No. of SPEC's | CurrentSpecs     |                |                | Integer        | Ns (1 or more)                                                        |
| Nv, No. of VARY's | NumOfVars        |                |                | Integer        | Nv (1 or more, must = Ns)                                             |
| Maximum cycles    | MaxCycles        |                |                | Integer        | Maximum allowed number of calculation cycles                          |
| Print option      | PrintFlag        |                |                | Integer        | 0 = None 1 = Summary or Partial 2 = Full                              |
| Plot Option       | PlotFlag         |                |                | Integer        | 0 = No plots 1 = generate plots                                       |
| SPEC values input | SpecValsIn       | 0 to Ns-1      | ~              | Real           |                                                                       |
