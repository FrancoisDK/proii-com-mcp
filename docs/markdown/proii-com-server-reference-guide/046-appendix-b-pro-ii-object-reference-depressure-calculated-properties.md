# Appendix B: Pro II Object Reference: Depressure Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 437-440. Docling detected 4 table(s) in this section.

## Table B.24B Depressure Unit Op Calculated Properties

Read an attribute: Depressure Object.GetAttribute(AttributeName, Index)

Write an attribute: Depressure Object.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## Class = Depressure

## Depressure Calculated Properties

| Vessel volume          | VessVolumeCalc    | LIQV   | Real   | Calculated vessel volume          |
|------------------------|-------------------|--------|--------|-----------------------------------|
| Vessel vertical height | VessVertHtCalc    | LENG   | Real   | Calculated vessel vertical height |
| Vessel diameter        | VessDiamCalc      | LENG   | Real   | Calculated vessel diameter        |
| Vessel weight          | VessWtCalc        | WT     | Real   | Calculated vessel weight          |
| Vessel Density         | VessDensityCalc   | DENS   | Real   | Vessel wall density               |
| Vessel Thicness        | VessThicknessCalc | LENG   | Real   | Vessel wall thicness              |
| Vessel volume factor   | VessVolFacCalc    |        | Real   | Calculated vessel volume factor   |
| Depressuring time      | FinalDeprTimeCalc | TIME   | Real   | Calculated depressuring time      |
| Time step              | TimeStepCalc      | TIME   | Real   | Calculated time step              |
| Relief time            | ReliefTimeCalc    | TIME   | Real   | Calculated relief time            |
| Valve constant         | ValveConstCalc    |        | Real   | Calculated valve constant         |
| Valve Cv               | ValveCVCalc       |        | Real   | Calculated Valve Cv               |

## Table B.24B Depressure Unit Op Calculated Properties

Read an attribute: Depressure Object.GetAttribute(AttributeName, Index)

| Property                                     | Attribute Name                    | Units                                   | Type               | Description                                             |
|----------------------------------------------|-----------------------------------|-----------------------------------------|--------------------|---------------------------------------------------------|
| Class = Depressure                           | Class = Depressure                | Class = Depressure                      | Class = Depressure | Class = Depressure                                      |
| Write an attribute: Downstream Pipe Diameter | Depressure Index DownSPipeDiaCalc | Object.PutAttribute(AttributeName, LENG | Real               | Index) Downstream pipe diameter                         |
| Fire wetted area                             | FireWetAreaCalc                   | AREA                                    | Real               | Calculated fire wetted area                             |
| Lagging factor                               | LagFactCalc                       |                                         | Real               | Calculated lagging factor                               |
| Gas blowdown heat transfer coefficient       | HtTrnArFactCoefCalc               | HTCO                                    | Real               | Calculated gas blowdown heat transfer coefficient       |
| Gas blowdown vapor heat transfer coefficient | VaporHTCCalc                      | HTCO                                    | Real               | Calculated gas blowdown vapor heat transfer coefficient |
| User heat model A coefficient                | HeatModelCoefACal c               |                                         | Real               | Calculated user heat model A coefficient                |
| User heat model C coefficient                | HeatModelCoefCCal c               |                                         | Real               | Calculated user heat model C coefficient                |
| Temperature                                  | TemperatureCalc                   | TEMP                                    | Real               | Calculated temperature in VAT                           |
| Vessel holdup                                | VessHoldupCalc                    | LIQV                                    | Real               | Calculated vessel holdup                                |
| Vessel horizontal length                     | VessHoraLnCalc                    | LENG                                    | Real               | Calculated vessel horizontal length                     |

## Table B.24B Depressure Unit Op Calculated Properties

Read an attribute: Depressure Object.GetAttribute(AttributeName, Index)

Write an attribute: Depressure Object.PutAttribute(AttributeName, Index)

| Property                  | Attribute Name        | Index              | Units              | Type               | Description                                       |
|---------------------------|-----------------------|--------------------|--------------------|--------------------|---------------------------------------------------|
| Class = Depressure        | Class = Depressure    | Class = Depressure | Class = Depressure | Class = Depressure | Class = Depressure                                |
| Vessel liquid height      | VessLiqHtCalc         |                    | LENG               | Real               | Calculated vessel liquid height                   |
| Vessel specific heat      | VessCpCalc            |                    | CP                 | Real               | Calculated vessel specific heat                   |
| Final pressure            | FinalPresCalc         |                    | PRES               | Real               | Calculated final pressure                         |
| Final time                | FinalTimeCalc         |                    | TIME               | Real               | Calculated final time                             |
| Isentropic efficiency     | IsenEffCalc           |                    | PCT                | Real               | Calculated isentropic eficiency                   |
| Relief pressure           | ReliefPresCalc        |                    | PRES               | Real               | Calculated relief pressure                        |
| Valve back pressure       | ValveBackPresCalc     |                    | PRES               | Real               | Calculated valve back pressure                    |
| Valve CF                  | ValveCFCalc           |                    |                    | Real               | Calculated valve CF                               |
| Fire wetted area factor   | FireWetAreaFacC       |                    |                    | Real               | Calculated fire wetted area factor                |
| Heat transfer area        | HeatTranAreaCalc      |                    | AREA               | Real               | Calculated gas blowdown heat transfer area        |
| Heat transfer area factor | HeatTranAreaFactCa lc |                    |                    | Real               | Calculated gas blowdown heat transfer area factor |
| Gas blowdown liquid HTC   | LiquidHTCCalc         |                    | HTCO               | Real               | Calculated gas blowdown liquid htc                |

## Table B.24B Depressure Unit Op Calculated Properties

| Read an attribute: Depressure Object.GetAttribute(AttributeName, Index) Write an attribute: Depressure Object.PutAttribute(AttributeName, Index) - Property   | Read an attribute: Depressure Object.GetAttribute(AttributeName, Index) Write an attribute: Depressure Object.PutAttribute(AttributeName, Index) - Attribute Name   | Read an attribute: Depressure Object.GetAttribute(AttributeName, Index) Write an attribute: Depressure Object.PutAttribute(AttributeName, Index) - Index   | Read an attribute: Depressure Object.GetAttribute(AttributeName, Index) Write an attribute: Depressure Object.PutAttribute(AttributeName, Index) - Units Type   | Read an attribute: Depressure Object.GetAttribute(AttributeName, Index) Write an attribute: Depressure Object.PutAttribute(AttributeName, Index) - Description   |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Class = Depressure                                                                                                                                            | Class = Depressure                                                                                                                                                  | Class = Depressure                                                                                                                                         | Class = Depressure                                                                                                                                              | Class = Depressure                                                                                                                                               |
| Heat model B coefficient                                                                                                                                      | HeatModelCoefBCal c                                                                                                                                                 |                                                                                                                                                            | Real                                                                                                                                                            | Calculated user heat model B coefficient                                                                                                                         |
| Heat model D coefficient                                                                                                                                      | HeatModelCoefDCal c                                                                                                                                                 |                                                                                                                                                            | Real                                                                                                                                                            | Calculated user heat model D coefficient                                                                                                                         |
| Heat model E coefficient                                                                                                                                      | HeatModelCoefECal c                                                                                                                                                 |                                                                                                                                                            | Real                                                                                                                                                            | Calculated user heat model E coefficient                                                                                                                         |
| Duty                                                                                                                                                          | DutyCalc                                                                                                                                                            |                                                                                                                                                            | DUTY Real                                                                                                                                                       | Calculated duty                                                                                                                                                  |
| Valve rate                                                                                                                                                    | RateCalc                                                                                                                                                            |                                                                                                                                                            | MRAT Real                                                                                                                                                       | Calculated valve rate                                                                                                                                            |
| Valve constant for constant                                                                                                                                   | ConValveConCalc                                                                                                                                                     |                                                                                                                                                            | Real                                                                                                                                                            | Calculated valve constant for constant                                                                                                                           |
