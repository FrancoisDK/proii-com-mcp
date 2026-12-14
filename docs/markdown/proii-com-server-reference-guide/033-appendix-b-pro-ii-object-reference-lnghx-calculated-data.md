# Appendix B: Pro II Object Reference: LNGHX Calculated Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 334-336. Docling detected 3 table(s) in this section.

## Table B.17B LNG Heat Exchanger Output Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                  | Attribute Name                  | Index                           | Units                           | Type                            | Description                     |
|-------------------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|
| LNGHX Calculated Data                     | LNGHX Calculated Data           | LNGHX Calculated Data           | LNGHX Calculated Data           | LNGHX Calculated Data           | LNGHX Calculated Data           |
| Performance data, Class = LngHx           | Performance data, Class = LngHx | Performance data, Class = LngHx | Performance data, Class = LngHx | Performance data, Class = LngHx | Performance data, Class = LngHx |
| Overall exchanger duty                    | OverallCellDuty                 |                                 | DUTY                            | Real                            |                                 |
| Calculated heat duty of cell              | CellDutyCalc                    | 0 to N -1                       | DUTY                            | Real                            | N = TotalCellCount              |
| Calculated outlet temperature             | CellOutletTempCalc              | 0 to N -1                       | TEMP                            | Real                            |                                 |
| Pressure drop used                        | CellPressDropCalc               | 0 to N -1                       | PDIF                            | Real                            |                                 |
| Calculated cell temperature difference    | CellTempDiffCalc                | 0 to N -1                       | TDIFF                           | Real                            |                                 |
| Calculated cell dew temperature offset    | CellDewTempOffsetCal            | 0 to N -1                       | TDIFF                           | Real                            |                                 |
| Calculated cell bubble temperature offset | CellBubTempOffsetCal            | 0 to N -1                       | TDIFF                           | Real                            |                                 |
| Heat leak fraction used by calculations   | HLeakCalc                       |                                 |                                 |                                 |                                 |
| Products, Class = LngHx                   | Products, Class = LngHx         | Products, Class = LngHx         | Products, Class = LngHx         | Products, Class = LngHx         | Products, Class = LngHx         |
| Number of products                        | CurrentProducts                 |                                 |                                 | Int                             |                                 |

## Table B.17B LNG Heat Exchanger Output Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                           |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| LNGHX Calculated Data                                 | LNGHX Calculated Data                                 | LNGHX Calculated Data                                 | LNGHX Calculated Data                                 | LNGHX Calculated Data                                 | LNGHX Calculated Data                                 |
| Product StreamIDs                                     | ProductData                                           | 0 to P -1                                             |                                                       | Strm ID                                               | P=CurrentProduct s                                    |
| Product stream phases                                 | ProductStoreData                                      | 0 to P -1                                             |                                                       | Int                                                   | 1-Vapor 2-Liquid 3-Solid 4-Mixed                      |
| Starting index cell feeds                             | FirstProduct                                          | 0 to N -1                                             |                                                       | Int                                                   |                                                       |
| Ending index cell feeds                               | LastProduct                                           | 0 to N -1                                             |                                                       | Int                                                   |                                                       |
| Merged cell product label                             | MergedProduct                                         | 0 to N -1                                             |                                                       | Strm ID                                               |                                                       |
| Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream |
| Temperature                                           | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |
| Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                       |
| Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                       |
| Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                       |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table 3-1

## Table B.17B LNG Heat Exchanger Output Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                         | Attribute Name                | Index                         | Units                         | Type                          | Description                   |
|--------------------------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| LNGHX Calculated Data                            | LNGHX Calculated Data         | LNGHX Calculated Data         | LNGHX Calculated Data         | LNGHX Calculated Data         | LNGHX Calculated Data         |
| Zones analysis, Class = LngHx                    | Zones analysis, Class = LngHx | Zones analysis, Class = LngHx | Zones analysis, Class = LngHx | Zones analysis, Class = LngHx | Zones analysis, Class = LngHx |
| Overall weighted duty from zones                 | OverallWtZoneDuty             |                               | DUTY                          |                               |                               |
| Overall weighted U*A from zones                  | OverallWtZoneUA               |                               | UA                            |                               |                               |
| Overall weighted LMTD from zones                 | OverallWtZoneLMTD             |                               | TDIF                          |                               |                               |
| Minimum Internal temperature approach from zones | ZoneMITA                      |                               | TDIF                          |                               |                               |
| Actual number of zone poInts calculated.         | ZonePntCalc                   |                               |                               |                               |                               |
| Actual cold side zone poInts                     | ColdZonePntNum                |                               |                               |                               |                               |
| Actual hot side zone poInts                      | HotZonePntNum                 |                               |                               |                               |                               |
| Duties for each zone                             | ZoneDuty                      | 1 to N - 1                    | DUTY                          |                               | N = ZonePntCalc               |
| Number of pinch poInts calculated                | PinchPtCountCalc              |                               |                               |                               |                               |
| Hot side temperatures for each zone              | ZoneHotSideTemp               | 0 to N - 1                    | TEMP                          |                               | 0 - Hot side outlet           |
