# Appendix B: Pro II Object Reference: Optimizer Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 445-446. Docling detected 2 table(s) in this section.

## Table B.27Optimizer Unit Operation

Read an attribute: OptimizerObject.GetAttribute( AttributeName, Index )

Write an attribute: OptimizerObject.PutAttribute( AttributeName, Index )

Property Attribute Name Index Units Type Description

## Class = Optimizer

## Optimizer Input Data

| Descriptive name                   | UnitName            | Char    | 40 char max                                                           |
|------------------------------------|---------------------|---------|-----------------------------------------------------------------------|
| Nc, Maximum cycles                 | MaxCyclesAllow ed   | Integer | Maximum allowed trials to converge (Nc)                               |
| Return Unit ID                     | ReturnUnit          | Char    | 12 characters max Control transfer to this unit op after MVC finishes |
| No Scaling option                  | NoScaleFlag         | Integer | 0 = Apply scaling 1 = Do no scaling                                   |
| Intermediate Variable Print option | IPrintFlag          | Integer | 0 = None 1 = Summary or Final 2 = All                                 |
| Intermediate Deriv. Print option   | DPrintFlag          | Integer | 0 = None 1 = Summary or Final 2 = All                                 |
| Shadow Printout                    | ShadowPrint         | Integer | 0 = None (omit printing) 1 = Brief 2 = All                            |
| Print Derivative analysis          | DerivativeAnalysi s | Integer | 0 = omit deriv. analysis 1 = print the analysis                       |

## Table B.27Optimizer Unit Operation

Read an attribute: OptimizerObject.GetAttribute( AttributeName, Index )

Write an attribute: OptimizerObject.PutAttribute( AttributeName, Index )

| Property                  | Attribute Name    | Index             | Units             | Type              | Description                                                                           |
|---------------------------|-------------------|-------------------|-------------------|-------------------|---------------------------------------------------------------------------------------|
| Class = Optimizer         | Class = Optimizer | Class = Optimizer | Class = Optimizer | Class = Optimizer | Class = Optimizer                                                                     |
| Final Deriv. Print option | OPrintFlag        |                   |                   | Integer           | 0 = History 1 = Brief 2 = All                                                         |
| Plot Option               | PlotFlag          |                   |                   | Integer           | 0 = No plots 1 = generate plots                                                       |
| Copy Option               | CopyFlag          |                   |                   | Integer           | 0 = No copy 1 = Copy entire database at each optimizer base cycle.                    |
| Do Not Stop Option        | NostopFlag        |                   |                   | Integer           | 0 = No Stop not active 1 = No Stop is active                                          |
| Broyden start cycle       | BroydenStartIter  | 0 - Nc            |                   | Integer           | First cycle that performs Broyden updating.                                           |
| Full Step Option          | FullStep          |                   |                   | Integer           | 0 = use any provided variable step sizes 1 = Ignore step sizes, always take full step |
| ELIM option               | Eliminate         | 1 - Nv            |                   | Integer           | 0 = do not eliminate VAR's 1-Nv number of variables to eliminate                      |
