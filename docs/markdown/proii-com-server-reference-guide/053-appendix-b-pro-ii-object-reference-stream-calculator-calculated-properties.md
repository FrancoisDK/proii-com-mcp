# Appendix B: Pro II Object Reference: Stream Calculator Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 455-464. Docling detected 10 table(s) in this section.

## Table B.28Stream Calculator Unit Operation

| Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index) Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index) - Property   | Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index) Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index) - Attribute Name   | Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index) Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index) - Index   | Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index) Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index) - Units   | Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index) Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index) - Type   | Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index) Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index) - Description   |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Class = StreamCalc                                                                                                                                          | Class = StreamCalc                                                                                                                                                | Class = StreamCalc                                                                                                                                       | Class = StreamCalc                                                                                                                                       | Class = StreamCalc                                                                                                                                      | Class = StreamCalc                                                                                                                                             |
| Feeds                                                                                                                                                       | Feeds                                                                                                                                                             | Feeds                                                                                                                                                    | Feeds                                                                                                                                                    | Feeds                                                                                                                                                   | Feeds                                                                                                                                                          |
| Number of feeds                                                                                                                                             | CurrentFeeds                                                                                                                                                      |                                                                                                                                                          |                                                                                                                                                          | Intege r                                                                                                                                                | Nf = Feed count                                                                                                                                                |
| Feed streamID's                                                                                                                                             | FeedData                                                                                                                                                          | 0 to Nf-1                                                                                                                                                |                                                                                                                                                          | Strm ID                                                                                                                                                 | Nf=Feed count                                                                                                                                                  |
| Products                                                                                                                                                    | Products                                                                                                                                                          | Products                                                                                                                                                 | Products                                                                                                                                                 | Products                                                                                                                                                | Products                                                                                                                                                       |
| Number of products                                                                                                                                          | CurrentProducts                                                                                                                                                   |                                                                                                                                                          |                                                                                                                                                          | Integ er                                                                                                                                                | Np = Product count                                                                                                                                             |
| Product stream ID's                                                                                                                                         | ProductData                                                                                                                                                       | 0 toNp- 1                                                                                                                                                |                                                                                                                                                          | Strm ID                                                                                                                                                 | Np = Product count                                                                                                                                             |
| Product phases                                                                                                                                              | ProductStoreData                                                                                                                                                  | 0 to Np-1                                                                                                                                                |                                                                                                                                                          | Integ er                                                                                                                                                | Np = Product count 1=Vapor 2=Liquid 3=Solid 4=Mixed 5=H2O (decant)                                                                                             |
| Stream Calculator Calculated Properties                                                                                                                     | Stream Calculator Calculated Properties                                                                                                                           | Stream Calculator Calculated Properties                                                                                                                  | Stream Calculator Calculated Properties                                                                                                                  | Stream Calculator Calculated Properties                                                                                                                 | Stream Calculator Calculated Properties                                                                                                                        |
| Feed scaling factors                                                                                                                                        | FeedScaleFact                                                                                                                                                     | 0 to Nfsf-1                                                                                                                                              | ~                                                                                                                                                        | Real                                                                                                                                                    | Dimensionless                                                                                                                                                  |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

| Property                         | Attribute Name     | Index              | Units              | Type               | Description                                                                                                      |
|----------------------------------|--------------------|--------------------|--------------------|--------------------|------------------------------------------------------------------------------------------------------------------|
| Class = StreamCalc               | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc                                                                                               |
| Error Count                      | ErrCountFlag       |                    |                    | Integer            | 0 = no errors                                                                                                    |
| STOP option                      | ErrHandlingFlag    |                    |                    | Integer            | Negative flow handling 1 = set to zero, continue 2 = set to absolute value and continue 3 = fail on negative val |
| Duty value                       | Duty               |                    | DUTY               | Real               | Internal PRO/II UOM                                                                                              |
| OVHD Temperature option = TempOp | OvhdTempFlag       |                    |                    | Integer            | TempOp 0 = undefined by input 1 = DT 2 = TEMP 3 = DTBB 4 = DTAD 5 = BUBT 6 = DEWT                                |
| OVHD Temperature                 | OvhdTemp           |                    |                    | Real               | Internal PRO/II UOM                                                                                              |
| OVHD DT                          | OvhdDT             |                    | TDIF               | Real               | Internal PRO/II UOM                                                                                              |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

| Property                      | Attribute Name     | Index              | Units              | Type               | Description                                                                                  |
|-------------------------------|--------------------|--------------------|--------------------|--------------------|----------------------------------------------------------------------------------------------|
| Class = StreamCalc            | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc                                                                           |
| OVHD DTBUBB                   | OvhdDTBubblePt     |                    | TDIF               | Real               | Internal PRO/II UOM                                                                          |
| OVHD DTDEW                    | OvhdDTDewPoint     |                    | TDIF               | Real               | Internal PRO/II UOM                                                                          |
| OVHD Testimate                | OvhdTempEst        |                    | TEMP               | Real               | Internal PRO/II UOM                                                                          |
| OVHD pressure option = PresOp | OvhdPressFlag      |                    |                    | Integer            | PresOp 0 = undefined by input 1 = DP below Feed P (DP=0.0 is default) 2 = Pressure was input |
| OVHD Pressure                 | OvhdPress          |                    | PRES               | Real               | Internal PRO/II UOM                                                                          |
| OVHD Pressure Drop            | OvhdDPln           |                    | PDIF               | Real               | Internal PRO/II UOM                                                                          |
| BTMS temperature option       | BtmsTempFlag       |                    |                    | Integer            | See TempOp for values                                                                        |
| BTMS temperature              | BtmsTemp           |                    | TEMP               | Real               | Internal PRO/II UOM                                                                          |
| BTMS DT                       | BtmsDT             |                    | TDIF               | Real               | Internal PRO/II UOM                                                                          |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

| Property                             | Attribute Name                       | Index Units        | Type               | Description           |
|--------------------------------------|--------------------------------------|--------------------|--------------------|-----------------------|
| Class = StreamCalc                   | Class = StreamCalc                   | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc    |
| BTMS DTBUBB                          | BtmsDTBubblePt                       | TDIF               | Real               | Internal PRO/II UOM   |
| BTMS DTDEW Pt                        | BtmsDTDewPoint                       | TDIF               | Real               | Internal PRO/II UOM   |
| BTMS Testimate                       | BtmsTempEst                          | TEMP               | Real               | Internal PRO/II UOM   |
| BTMS pressure option                 | BtmsPressFlag                        |                    | Integer            | See PresOp for values |
| BTMS Pressure                        | BtmsPress                            | PRES               | Real               | Internal PRO/II UOM   |
| BTMS Pressure Drop                   | BtmsDPln                             | PDIF               | Real               | Internal PRO/II UOM   |
| PROD temperature option ProdTempFlag | PROD temperature option ProdTempFlag |                    | Integ er           | See TempOp for values |
| PROD temperature ProdTemp            | PROD temperature ProdTemp            | TEMP               | Real               | Internal PRO/II UOM   |
| PROD DT ProdDT                       | PROD DT ProdDT                       | TDIF               | Real               | Internal PRO/II UOM   |
| PROD DTBUBB ProdDTBubblePt           | PROD DTBUBB ProdDTBubblePt           | TDIF               | Real               | Internal PRO/II UOM   |
| PROD DTDEW Pt BtmsDTDewPoin t        | PROD DTDEW Pt BtmsDTDewPoin t        | TDIF               | Real               | Internal PRO/II UOM   |
| PROD Testimate ProdTempEst           | PROD Testimate ProdTempEst           | TEMP               | Real               | Internal PRO/II UOM   |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## Class = StreamCalc

| PROD pressure option   | ProdPressFlag     |            |      | Integ er   | See PresOp for values                                                                |
|------------------------|-------------------|------------|------|------------|--------------------------------------------------------------------------------------|
| PROD Pressure          | ProdPress         |            | PRES | Real       | Internal PRO/II UOM                                                                  |
| PROD Pressure Drop     | ProdDP            |            | PDIF | Real       | Internal PRO/II UOM                                                                  |
| Operation Mode         | OperationMode     |            |      |            | 1 = Separator only 2 = Builder + feeds 3 = Builder, no feeds 4 = Separator + Builder |
| FOVH first compon.     | OvhdRecovBeg Comp | 0 to Nof-1 |      | Integ er   |                                                                                      |
| FOVH last compon.      | OvhdRecovEnd Comp | 0 to Nof-1 |      | Integ er   |                                                                                      |
| FOVH Basis             | OvhdRecovBasis    | 0 to Nof-1 |      | Integ er   | RecBasis: 1 = mole, 2 = weight 3 = liqVol, 4 = vapVol                                |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

| Property           | Attribute Name     | Index              | Units              | Type               | Description                     |
|--------------------|--------------------|--------------------|--------------------|--------------------|---------------------------------|
| Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc              |
| FOVHD Values       | OvhdRecov          | 0 to Nof-1         |                    | Real               | Dimensionless fraction          |
| FOVHd Names        | OvhdRecovSpec Name | 0 to Nof-1         |                    | Char               | 12 char max                     |
| ROVHD first comp.  | OvhdRateBegCo mp   | 0 to Nor-1         |                    | Integ er           | Internal component order number |
| ROVHD last comp.   | OvhdRateEndCo mp   | 0 toNor- 1         |                    | Integ er           | Internal component order number |
| ROVHD Basis        | OvhdRateBasis      | 0 toNor- 1         |                    | Integ er           | See RecBasis                    |
| ROVHD UOM          | OvhdRateSpecU OM   | 0 toNor- 1         |                    | Integ er           | Rate unit of measure            |
| ROVHD Values       | OvhdRate           | 0 to Nof-1         | RATE               | Real               | Overhead rates                  |
| ROVH Names         | OvhdRateSpecN ame  | 0 to Nor-1         |                    | Char               | 12 char max                     |
| XOVHD first comp.  | OvhdCompBegC omp   | 0 to Nox-1         |                    | Integ er           | Internal component order number |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

| Property           | Attribute Name     | Index              | Units              | Type               | Description                     |
|--------------------|--------------------|--------------------|--------------------|--------------------|---------------------------------|
| Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc              |
| XOVHD last comp.   | OvhdCompEndC omp   | 0 to Nox-1         |                    | Integ er           | Internal component order number |
| XOVHD Basis        | OvhdCompBasis      | 0 to Nox-1         |                    | Integ er           | See RecBasis                    |
| XOVHD Values       | OvhdComp           | 0 to Nof-1         | RATE               | Real               | Component fraction              |
| XOVHD Names        | OvhdCompSpec Name  | 0 toNox- 1         |                    | Char               | 12 char max                     |
| FBTM first compon. | BtmsRecovBegC omp  | 0 to Nbf-1         |                    | Integ er           | Internal component order number |
| FBTM last compon.  | BtmsRecovEndC omp  | 0 to Nbf-1         |                    | Integ er           | Internal component order number |
| FBTM Basis         | BtmsRecovBasis     | 0 to Nbf-1         |                    | Integ er           | See RecBasis                    |
| FBTM Values        | BtmsRecov          | 0 to Nbf-1         | ~                  | Real               | Dimensionless fraction          |
| FBTM Names         | BtmsRecovSpec Name | 0 to Nbf-1         |                    | Char               | 12 char max                     |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

| Property           | Attribute Name     | Index              | Units              | Type               | Description                     |
|--------------------|--------------------|--------------------|--------------------|--------------------|---------------------------------|
| Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc              |
| RBTM first compon. | BtmsRateBegCo mp   | 0 to Nbr-1         |                    | Integ er           | Internal component order number |
| RBTM last compon.  | BtmsRateEndCo mp   | 0 to Nbr-1         |                    | Integ er           | Internal component order number |
| RBTM Basis         | BtmsRateBasis      | 0 to Nbr-1         |                    | Integ er           | See RecBasis                    |
| RBTM UOM           | BtmsRateSpecU OM   | 0 to Nbr-1         |                    | Integ er           | Rate unit of measure            |
| RBTM Values        | BtmsRate           | 0 to Nbr-1         | RATE               | Real               | Rate values                     |
| RBTM Names         | BtmsRateSpecN ame  | 0 to Nbr-1         |                    | Char               | 12 char max                     |
| XBTM first compon. | BtmsCompBegC omp   | 0 to Nbx-1         |                    | Integ er           | Internal component order number |
| XBTM last compon.  | BtmsCompEndC omp   | 0 to Nbx-1         |                    | Integ er           | Internal component order number |
| XBTM Basis         | BtmsCompBasis      | 0 to Nbx-1         |                    | Integ er           | See RecBasis                    |
| XBTM Values        | BtmsComp           | 0 to Nbx-1         | RATE               | Real               | Component fractions             |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

| Property           | Attribute Name     | Index              | Units              | Type               | Description                     |
|--------------------|--------------------|--------------------|--------------------|--------------------|---------------------------------|
| Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc              |
| XBTM Names         | BtmsCompSpec Name  | 0 to Nbx-1         |                    | Char               | 12 char max                     |
| FPROD first comp.  | ProdRecovBegC omp  | 0 to Nof-1         |                    | Integ er           | Internal component order number |
| FPROD last comp.   | ProdRecovEndC omp  | 0 to Npf-1         |                    | Integ er           | Internal component order number |
| FPROD Basis        | ProdRecovBasis     | 0 to Npf-1         |                    | Integ er           | See RecBasis                    |
| FPROD Values       | ProdRecov          | 0 to Npf-1         |                    | Real               | Dimensionless fraction          |
| FPROD Names        | ProdRecovSpec Name | 0 to Npf-1         |                    | Char               | 12 char max                     |
| RPROD first comp.  | ProdRateBegCo mp   | 0 to Npr-1         |                    | Integ er           | Internal component order number |
| RPROD last comp.   | ProdRateEndCo mp   | 0 to Npr-1         |                    | Integ er           | Internal component order number |
| RPROD Basis        | ProdRateBasis      | 0 to Npr-1         |                    | Integ er           | See RecBasis                    |
| RPROD UOM          | ProdRateSpecU OM   | 0 to Npr-1         |                    | Integ er           | Rate unit of measure            |

## Table B.28Stream Calculator Unit Operation

Read an attribute: StreamCalcObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamCalcObject.PutAttribute(AttributeName, Index)

| Property           | Attribute Name     | Index              | Units              | Type               | Description                     |
|--------------------|--------------------|--------------------|--------------------|--------------------|---------------------------------|
| Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc | Class = StreamCalc              |
| RPROD Values       | ProdRate           | 0 to Npr-1         | RATE               | Real               | Product rates                   |
| RPROD Names        | ProdRateSpecN ame  | 0 to Npr-1         |                    | Char               | 12 char max                     |
| XPROD first comp.  | ProdCompBegC omp   | 0 to Npx-1         |                    | Integ er           | Internal component order number |
| XPROD last comp.   | ProdCompEndC omp   | 0 to Npx-1         |                    | Integ er           | Internal component order number |
| XPROD Basis        | ProdCompBasis      | 0 to Npx-1         |                    | Integ er           | See RecBasis                    |
| XPROD Values       | ProdComp           | 0 0 to Npx-1       |                    | Real               | component fraction              |
| XPROD Names        | ProdCompSpec Name  | 0 to Npx-1         |                    | Char               | 12 char max                     |
