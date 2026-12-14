# Appendix B: Pro II Object Reference: LNGHX Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 328-333. Docling detected 6 table(s) in this section.

## Table B.17A LNG Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                       | Attribute Name               | Index                        | Units                        | Type                         | Description                              |
|------------------------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------------------|
| LNGHX Input Data                               | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data                         |
| Documentation, Class = LngHx                   | Documentation, Class = LngHx | Documentation, Class = LngHx | Documentation, Class = LngHx | Documentation, Class = LngHx | Documentation, Class = LngHx             |
| Descriptive name                               | UnitName                     |                              |                              | Char                         | 40 char max                              |
| Configuration, Class = LngHx                   | Configuration, Class = LngHx | Configuration, Class = LngHx | Configuration, Class = LngHx | Configuration, Class = LngHx | Configuration, Class = LngHx             |
| Total cells in LNG heat exchanger              | TotalCellCount               |                              |                              | InT                          |                                          |
| Total number of cold cells                     | ColdCellCount                |                              |                              | Int                          |                                          |
| Total number of hot cells                      | HotCellCount                 |                              |                              | Int                          |                                          |
| Total number of cells with specifications      | TotalSpecCellCount           |                              |                              | Int                          |                                          |
| Total number of cold cells with specifications | ColdSpecCellCount            |                              |                              | Int                          |                                          |
| Total number of hot cells with specifications  | HotSpecCellCount             |                              |                              | Int                          |                                          |
| Cell name                                      | CellName                     | 0 to N -1                    |                              | Cell ID                      | N = TotalCellCount                       |
| Cell hot/cold type                             | CellType                     | 0 to N -1                    |                              | Int                          | 0 - Undefined 1 - Hot side 2 - Cold side |

## Table B.17A LNG Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                              | Attribute Name   | Index            | Units            | Type             | Description                                                                                                                                 |
|---------------------------------------|------------------|------------------|------------------|------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| LNGHX Input Data                      | LNGHX Input Data | LNGHX Input Data | LNGHX Input Data | LNGHX Input Data | LNGHX Input Data                                                                                                                            |
| Cell specification type               | CellSpecFlag     | 0 to N -1        |                  | Int              | 0 - No spec 1 - Outlet temperature 2 - Duty 3 - Temperature Difference 4 - Dew Point Temperature offset 5 - Bubble Point Temperature offset |
| Specified cell duty                   | CellDuty         | 0 to N -1        | DUTY             | Real             |                                                                                                                                             |
| Specified cell outlet temperature     | CellOutletTemp   | 0 to N -1        | TEMP             | Real             |                                                                                                                                             |
| Specified cell pressure drop          | CellPressDrop    | 0 to N -1        | PDIF             | Real             |                                                                                                                                             |
| Specified cell temperature difference | CellTempDiff     | 0 to N -1        | TDIFF            | Real             |                                                                                                                                             |

## Table B.17A LNG Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                 | Attribute Name      | Index            | Units            | Type             | Description                                   |
|------------------------------------------|---------------------|------------------|------------------|------------------|-----------------------------------------------|
| LNGHX Input Data                         | LNGHX Input Data    | LNGHX Input Data | LNGHX Input Data | LNGHX Input Data | LNGHX Input Data                              |
| Specified cell dew temperature offset    | CellDewTempOffset   | 0 to N -1        | TDIFF            | Real             |                                               |
| Specified cell bubble temperature offset | CellBubTempOffset   | 0 to N -1        | TDIFF            | Real             |                                               |
| Exchanger specification type             | ExchangerSpecFlag   |                  |                  | Int              | 0 - No spec 1 - Duty 2 - UA 3 - LMTD 4 - MITA |
| Overall weighted duty from zones         | OverallWtZoneDutyIn |                  | DUTY             | Real             |                                               |
| Overall weighted LMTD from zones         | OverallWtZoneLMTDIn |                  | TDIFF            | Real             |                                               |
| Overall weighted U*A from zones          | OverallWtZoneUAIn   |                  | UA               | Real             |                                               |
| MITA from zones                          | ZoneMITAIn          |                  | TDIFF            | Real             |                                               |
| LNG thermo method set                    | MethodData          | 0 to N -1        |                  | Meth ID          | Method used                                   |

## Table B.17A LNG Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                     | Attribute Name          | Index                   | Units                   | Type                    | Description                      |
|------------------------------|-------------------------|-------------------------|-------------------------|-------------------------|----------------------------------|
| LNGHX Input Data             | LNGHX Input Data        | LNGHX Input Data        | LNGHX Input Data        | LNGHX Input Data        | LNGHX Input Data                 |
| Specified heat leak fraction | HLeakIn                 |                         |                         | Real                    |                                  |
| Feeds, Class = LngHx         | Feeds, Class = LngHx    | Feeds, Class = LngHx    | Feeds, Class = LngHx    | Feeds, Class = LngHx    | Feeds, Class = LngHx             |
| Number of feeds              | CurrentFeeds            |                         |                         | Int                     |                                  |
| Feed StreamIDs               |                         | FeedData                | 0 to F -1               | Strm ID                 | F = CurrentFeeds                 |
| Starting index cell feeds    |                         | FirstFeed               | 0 to N -1               | Int                     | N = TotalCellCount               |
| Ending index cell feeds      |                         | LastFeed                | 0 to N -1               | Int                     |                                  |
| Merged cell feed label       | MergedFeed              | 0 to N -1               |                         | Strm ID                 |                                  |
| Products, Class = LngHx      | Products, Class = LngHx | Products, Class = LngHx | Products, Class = LngHx | Products, Class = LngHx | Products, Class = LngHx          |
| Number of products           | CurrentProduct s        |                         |                         | Int                     |                                  |
| Product StreamIDs            |                         | ProductData             | 0 to P -1               | Strm ID                 | P=CurrentProduct s               |
| Product stream phases        | ProductStoreD ata       | 0 to                    | P -1                    | Int                     | 1-Vapor 2-Liquid 3-Solid 4-Mixed |

## Table B.17A LNG Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                          | Attribute Name               | Index                        | Units                        | Type                         | Description                                                      |
|-----------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------------------------------------------|
| LNGHX Input Data                  | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data                                                 |
| Starting index cell feeds         | FirstProduct                 | 0 to N -1                    |                              | Int                          |                                                                  |
| Ending index cell feeds           | LastProduct                  | 0 to N -1                    |                              | Int                          |                                                                  |
| Merged cell product label         | MergedProduct                | 0 to N -1                    |                              | Strm ID                      |                                                                  |
| PrInt Options, Class = LngHx      | PrInt Options, Class = LngHx | PrInt Options, Class = LngHx | PrInt Options, Class = LngHx | PrInt Options, Class = LngHx | PrInt Options, Class = LngHx                                     |
| Include plots flag                | PlotOption                   |                              |                              | Int                          | 1 - No plots in output report 2 - Include plots in output report |
| Include temperature vs. duty plot | TempDutyPlot                 |                              |                              | Int                          | 0 - Do not include plot 1 - Include plot                         |
| Include UA vs. duty plot          | DutyUAPlot                   |                              |                              | Int                          | 0 - Do not include plot 1 - Include plot                         |
| Include UA vs. delta temp         | TempDiffUAPlot               |                              |                              | Int                          | 0 - Do not include plot 1 - Include plot                         |
| Include delta temp. vs temp.      | TempTempDiffPlot             |                              |                              | Int                          | 0 - Do not include plot 1 - Include plot                         |

## Table B.17A LNG Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                          | Attribute Name               | Index                        | Units                        | Type                         | Description                                                                                                   |
|-----------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|---------------------------------------------------------------------------------------------------------------|
| LNGHX Input Data                  | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data             | LNGHX Input Data                                                                                              |
| Include delta temp. vs duty       | DutyTempDiffPlot             |                              |                              | Int                          | 0 - Do not include plot 1 - Include plot                                                                      |
| Include duty vs. temperature plot | DutyTempPlot                 |                              |                              | Int                          | 0 - Do not include plot 1 - Include plot                                                                      |
| Zones Options, Class = LngHx      | Zones Options, Class = LngHx | Zones Options, Class = LngHx | Zones Options, Class = LngHx | Zones Options, Class = LngHx | Zones Options, Class = LngHx                                                                                  |
| Use zones analysis flag           | ZoneFlag                     |                              |                              | Int                          | 0 - Zones not used 1 - Zones calculated during flowsheet simulation 2 - Zones calculated during output report |
| Specified number of zones         | NumZones                     |                              |                              | Int                          |                                                                                                               |
