# Appendix B: Pro II Object Reference: Compressor Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 235-238. Docling detected 5 table(s) in this section.

## Table B.10B Compressor Unit Operation Calculated Properties

Read an attribute: CompressorObject.GetAttribute(AttributeName, Index)

Write an attribute: CompressorObject.PutAttribute(AttributeName, Index)

| Property                                  | Attribute Name                            | Index Units                               | Type                                      | Description                               |
|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|
| Compressor Calculated Properties          | Compressor Calculated Properties          | Compressor Calculated Properties          | Compressor Calculated Properties          | Compressor Calculated Properties          |
| Compressor Conditions, Class = Compressor | Compressor Conditions, Class = Compressor | Compressor Conditions, Class = Compressor | Compressor Conditions, Class = Compressor | Compressor Conditions, Class = Compressor |
| Temperature                               | TempCalc                                  | TEMP                                      | Real                                      |                                           |
| Pressure                                  | PressCalc                                 | PRES                                      | Real                                      |                                           |
| Pressure gain                             | PressGainCalc                             | PDIF                                      | Real                                      |                                           |
| Pressure ratio                            | PressRatioCalc                            |                                           | Real                                      |                                           |
| Actual volumetric flowrate at inlet       | ActVolVapFlow                             | GVRA                                      | Real                                      |                                           |
| CV                                        |                                           |                                           |                                           |                                           |
| - at inlet                                | CVFrmAdiaFlshFd                           | CP                                        | Real                                      |                                           |
| - at outlet                               | CVFrmAdiaFlshPrd                          | CP                                        | Real                                      |                                           |
| Compressibility Factor                    |                                           |                                           |                                           |                                           |
| - at inlet                                | CompressFactIn                            |                                           | Real                                      |                                           |
| - at outlet                               | CompressFactOut                           |                                           | Real                                      |                                           |
| Operating speed                           | RPMCalc                                   |                                           | Real                                      |                                           |
| Reference operating speed                 | RefRPMCalc                                |                                           | Real                                      |                                           |

## Table B.10B Compressor Unit Operation Calculated Properties

Read an attribute: CompressorObject.GetAttribute(AttributeName, Index)

Write an attribute: CompressorObject.PutAttribute(AttributeName, Index)

| Property                  | Attribute Name   | Index   | Units   | Type   | Description   |
|---------------------------|------------------|---------|---------|--------|---------------|
| Fan Law exponent - eff    | EffExpoCalc      |         |         | Real   |               |
| Fan Law exponent - head   | HeadExpoCalc     |         |         | Real   |               |
| Efficiency                |                  |         |         |        |               |
| - adiabatic               | EffAdiaCalc      |         |         | Real   |               |
| - polytropic              | EffPolyCalc      |         |         | Real   |               |
| Head                      |                  |         |         |        |               |
| - adiabatic               | AdiabaticHead    |         | LENG    | Real   |               |
| - polytropic              | PolytropicHead   |         | LENG    | Real   |               |
| - actual                  | HeadCalc         |         | LENG    | Real   |               |
| Work                      |                  |         |         |        |               |
| - theoretical             | WorkTheoCalc     |         | WORK    | Real   |               |
| - polytropic              | WorkPolyCalc     |         | WORK    | Real   |               |
| - actual                  | WorkActualCalc   |         | WORK    | Real   |               |
| Isentropic coefficient, K | IsenCoeffCalc    |         |         | Real   |               |
| Polytropic coefficient, N | PolyCoeffCalc    |         |         | Real   |               |

## Table B.10B Compressor Unit Operation Calculated Properties

Read an attribute: CompressorObject.GetAttribute(AttributeName, Index)

Write an attribute: CompressorObject.PutAttribute(AttributeName, Index)

| Property             | Attribute Name   | Index   | Units   | Type   | Description   |
|----------------------|------------------|---------|---------|--------|---------------|
| ASME "F" factor      | FValForAsmeOpt   |         |         | Real   |               |
| Aftercooler          |                  |         |         |        |               |
| - duty               | AcDutyCalc       |         | DUTY    | Real   |               |
| - outlet temperature | AcTempCalc       |         | TEMP    | Real   |               |
| - pressure drop      | AcPressDropCalc  |         | PDIF    | Real   |               |

## Combined Streams (InTernal), Class = Compressor

| InTernal feed StreamID                                 | MergedFeed     | Strm ID   |
|--------------------------------------------------------|----------------|-----------|
| Adiabatic flash result at compressor outlet pressure   | FeedAdiaStrmID | Strm ID   |
| Isentropic flash result at compressor outlet pressure  | FeedIsenStrmID | Strm ID   |
| Product from compressor, before aftercooler if present | ProdAdiaStrmID | Strm ID   |
| Aftercooler product                                    | AcStrmID       | Strm ID   |

## Table B.10B Compressor Unit Operation Calculated Properties

Read an attribute: CompressorObject.GetAttribute(AttributeName, Index)

Write an attribute: CompressorObject.PutAttribute(AttributeName, Index)

| Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                           | Description                                                                                         |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| InTernal product StreamID                             | MergedProduct                                         |                                                       |                                                       | Strm ID                                               | Strm ID                                               | Will yield same results as ProdAdiaStrmI D if no aftercooler, or AcStrmID if aftercooler is present |
| Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream                                               |
| Temperature                                           | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |                                                                                                     |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |                                                                                                     |
| Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                       |                                                                                                     |
| Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                       |                                                                                                     |
| Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                       |                                                                                                     |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1
