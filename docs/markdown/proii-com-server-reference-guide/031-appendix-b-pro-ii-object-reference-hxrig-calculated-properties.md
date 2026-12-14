# Appendix B: Pro II Object Reference: HXRIG Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 319-327. Docling detected 10 table(s) in this section.

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                             | Attribute Name   | Index            | Units            | Type             | Description      |
|--------------------------------------|------------------|------------------|------------------|------------------|------------------|
| HXRIG Input Data                     | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data |
|                                      |                  |                  |                  |                  | heater/cooler    |
| Column side heater name              | ColuHeaterName   |                  |                  | Char             |                  |
| Column pumparound heater/cooler name | ColuPAName       |                  |                  | Char             |                  |
| Attached column tray number          | AttTrayNumber    |                  |                  | Int              |                  |
| Phase of feed to attached HX         | AttFeedPhase     |                  |                  | Int              |                  |
| Feed rate to attached heater/cooler  | AttachedFeedRate |                  | MRAT             | Real             |                  |

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

Property Attribute Name Index Units Type Description

HXRIG Calculated Properties

Operating Conditions, Class = HxRig

Duty ExchngHtDuty DUTY Real

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                              | Attribute Name    | Index   | Units   | Type   | Description   |
|---------------------------------------|-------------------|---------|---------|--------|---------------|
| LMTD                                  | LogMeanTempDiff   |         | TDIF    | Real   |               |
| LMTD Correction factor (Ft)           | FTFct             |         |         | Real   |               |
| MTD (Ft * LMTD)                       | MeanTempDiff      |         | TDIF    | Real   |               |
| Overall heat transfer coefficient (U) | UValFoul          |         | HTCO    | Real   |               |
| Exchanger area (A)                    | AreaUsingUDirty   |         | AREA    | Real   |               |
| U*A                                   | UAVal             |         |         |        |               |
| Overall heat transfer coefficient     | UValFoul          |         | HTCO    | Real   |               |
| Clean heat transfer coefficient       | UValNoFoul        |         | HTCO    | Real   |               |
| Number of tubes per shell             | NumOfTubes        |         |         | InT    |               |
| Tube side product temperature         | TubeTempOut       |         | TEMP    | Real   |               |
| Tube side pressure drop per shell     | TubePressDropCalc |         | PDIF    | Real   |               |
| Tube side velocity                    | TubeVel           |         | VELO    | Real   |               |
| Tube side fouling factor              | TubeFoulFct       |         | FOUL    | Real   |               |

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                        | Attribute Name   | Index   | Units   | Type   | Description                                    |
|---------------------------------|------------------|---------|---------|--------|------------------------------------------------|
| Tube side design pressure       | TubeDsgnPresAct  |         |         |        |                                                |
| Tube thickness type flag        | TubeThckFlag     |         |         |        | 1 - Inside Diameter 2 - Wall thickness 3 - BWG |
| Inside diameter                 | TubeID           |         | FLEN    | Real   |                                                |
| Tube wall thickness             | TubeThck         |         | FLEN    | Real   |                                                |
| Tube BWG                        | TubeBWG          |         |         | Int    |                                                |
| Tube length                     | TubeLen          |         |         | Real   |                                                |
| Tube outside diameter           | TubeOD           |         | FLEN    | Real   |                                                |
| Tube pitch                      | TubePitch        |         |         | Real   |                                                |
| Tube pitch pattern              | PitchPattern     |         |         | Int    | 1 = 30 2 = 90 3 = 60 4 = 45                    |
| Number of tube passes per shell | NumOfTubePasses  |         |         | Int    |                                                |
| Tubesheet thickness             | TubeSheetThck    |         |         | Real   |                                                |

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                                | Attribute Name      | Index   | Units   | Type   | Description                                                              |
|---------------------------------------------------------|---------------------|---------|---------|--------|--------------------------------------------------------------------------|
| Fin area calc flag                                      | FinExistFlag        |         |         | Int    | 1 - No finned tubes 2 - Area from fin data 3 - Area per ft tube supplied |
| Surface area                                            | FinArea             |         |         | Real   |                                                                          |
| Fins per inch                                           | FinsPerInch         |         |         | Real   |                                                                          |
| Fin thickness                                           | FInthck             |         |         | Real   |                                                                          |
| Fin height about root                                   | FinHgt              |         |         | Real   |                                                                          |
| Fin root diameter                                       | FinRootDia          |         |         | Real   |                                                                          |
| Tube side Reynolds number                               | TubeReyNum          |         |         | Real   |                                                                          |
| Tube side Prandtl number                                | TubePrnNum          |         |         | Real   |                                                                          |
| Shell side Prandtl number                               | ShellPrnNum         |         |         | Real   |                                                                          |
| Tube side film heat transfer coefficient                | TubeFilmCoeff       |         | HTCO    | Real   |                                                                          |
| Tube side film heat transfer coefficient scaling factor | TubeFilmCoeffSclFct |         |         | Real   |                                                                          |
| Tube side fouling layer thickness                       | TubeFoulLayerThck   |         | DFLT    | Real   |                                                                          |

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                  | Attribute Name            | Index                     | Units                     | Type                      | Description               |
|-------------------------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|
| Shell data, Class = HxRig                 | Shell data, Class = HxRig | Shell data, Class = HxRig | Shell data, Class = HxRig | Shell data, Class = HxRig | Shell data, Class = HxRig |
| Shell side product temperature            | ShellTempOut              |                           | TEMP                      | Real                      |                           |
| Shell side pressure drop per shell        | ShellPressDropCalc        |                           | PDIF                      | Real                      |                           |
| Shell side velocity                       | ShellVel                  |                           | VELO                      | Real                      |                           |
| Shell side fouling factor                 | ShellFoulFct              |                           | FOUL                      | Real                      |                           |
| Shell side design pressure                | ShellDsgnPresAct          |                           |                           |                           |                           |
| Area per shell                            | UnitAreaPerShell          |                           | AREA                      | Real                      |                           |
| Shell Inside diameter                     | ShellID                   |                           | DFLT                      | Real                      |                           |
| Number of shells in series                | NumOfSerShells            |                           |                           | Int                       |                           |
| Number of shells in parallel              | NumOfParShells            |                           |                           | Int                       |                           |
| Shell inlet nozzle ρv 2                   | ShellInletNozRhoV2        |                           |                           | Real                      |                           |
| Shell side Reynolds number                | ShellReyNum               |                           |                           | Real                      |                           |
| Shell side film heat transfer coefficient | ShellFilmCoeff            |                           | HTCO                      | Real                      |                           |

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                                 | Attribute Name             | Index                      | Units                      | Type                       | Description                                                         |
|----------------------------------------------------------|----------------------------|----------------------------|----------------------------|----------------------------|---------------------------------------------------------------------|
| Shell side film heat transfer coefficient scaling factor | ShellFilmCoeffSclFct       |                            |                            | Real                       |                                                                     |
| Shell side fouling layer thickness                       | ShellFoulLayerThck         |                            | DFLT                       | Real                       |                                                                     |
| Weight data, Class = HxRig                               | Weight data, Class = HxRig | Weight data, Class = HxRig | Weight data, Class = HxRig | Weight data, Class = HxRig | Weight data, Class = HxRig                                          |
| Tube bundle weight                                       | TubeBundleWt               |                            | WT                         | Real                       |                                                                     |
| Empty shell weight                                       | ShellEmptyWt               |                            | WT                         | Real                       |                                                                     |
| Shell weight full with water                             | ShellWetWt                 |                            | WT                         | Real                       |                                                                     |
| Baffle data, Class = HxRig                               | Baffle data, Class = HxRig | Baffle data, Class = HxRig | Baffle data, Class = HxRig | Baffle data, Class = HxRig | Baffle data, Class = HxRig                                          |
| Baffle type                                              | BaffleType                 |                            |                            | Int                        | 1 - Single 2 - Double 5 - No baffles (3 and 4 not in use in PRO/II) |
| Number of baffles                                        | NumOfBaffles               |                            |                            | Int                        |                                                                     |
| Tubes in baffle windows                                  | TubesExistFlag             |                            |                            | Int                        | 0 - Normal 1 - No tubes in windows                                  |
| Baffle geometry type                                     | BaffleGeometryFlag         |                            |                            | Int                        | 1 - Based on baffle cut 2 - Based on Net free area ratio            |

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                           |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| Baffle cut fraction                                   | BaffleCutFrac                                         |                                                       |                                                       | Real                                                  |                                                       |
| Baffle net free area ratio                            | NetFreeAreaRatio                                      |                                                       |                                                       | Real                                                  |                                                       |
| Center spacing                                        | BaffleSpc                                             |                                                       | DFLT                                                  | Real                                                  |                                                       |
| Inlet spacing                                         | InletBaffleSpc                                        |                                                       | DFLT                                                  | Real                                                  |                                                       |
| Outlet spacing                                        | OutletBaffleSpc                                       |                                                       | DFLT                                                  | Real                                                  |                                                       |
| Baffle thickness                                      | BaffleThck                                            |                                                       | DFLT                                                  | Real                                                  |                                                       |
| Number of pairs of sealing strips                     | NumOfSealStripPairs                                   |                                                       |                                                       | Int                                                   |                                                       |
| Combined Streams (Internal), Class = HxRig            | Combined Streams (Internal), Class = HxRig            | Combined Streams (Internal), Class = HxRig            | Combined Streams (Internal), Class = HxRig            | Combined Streams (Internal), Class = HxRig            | Combined Streams (Internal), Class = HxRig            |
| Tube side Internal feed StreamID                      | MergedFeed                                            | 0                                                     |                                                       | Strm ID                                               |                                                       |
| Tube side Internal product StreamID                   | MergedProduct                                         | 0                                                     |                                                       | Strm ID                                               |                                                       |
| Shell side Internal feed StreamID                     | MergedFeed                                            | 1                                                     |                                                       | Strm ID                                               |                                                       |
| Shell side Internal product StreamID                  | MergedProduct                                         | 1                                                     |                                                       | Strm ID                                               |                                                       |
| Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream |
| Temperature                                           | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property   | Attribute Name     | Index   | Units   | Type   | Description   |
|------------|--------------------|---------|---------|--------|---------------|
| Enthalpy   | TotalMolarEnthalpy |         | ENTH    | Real   |               |
| Entropy    | TotalMolarEntropy  |         | ENTR    | Real   |               |
| Cp         | VaporMolarCp       |         | CP      | Real   |               |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1

## Zones Analysis, Class = HxRig

| Number of zones for zones analysis   | NumOfHtTrZones   |          |      | Int   |                                                     |
|--------------------------------------|------------------|----------|------|-------|-----------------------------------------------------|
| Zones report prInt flag              | ZonesPrIntFlag   |          |      | Int   | 1 - Do not prInt zones report 2- PrInt zones report |
| Zones report plot flag               | PlotFlag         |          |      | Int   | 0 - PrInt zones plot 1 - Do not prInt zones plot    |
| Heat transfer per zone               | ZoneHeatDuty     | 1 to N   |      | Real  | N = NumOfHtTrZones                                  |
| Hot side temperatures                | ZoneHotTemp      | 1 to N+1 | TEMP | Real  |                                                     |
| Cold side temperatures               | ZoneColdTemp     | 1 to N+1 | TEMP | Real  |                                                     |
| Zone LMTD                            | ZoneMeanTempDiff | 1 to N   |      | Real  |                                                     |

## Table B.16B Rigorous Heat Exchanger Calculated Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                         | Attribute Name     | Index     | Units   | Type   | Description   |
|----------------------------------|--------------------|-----------|---------|--------|---------------|
| Hot side pressures               | ZoneHotPress       | 1 to N+1  | PRES    | Real   |               |
| Cold side pressures              | ZoneColdPress      | 0 to N    | PRES    | Real   |               |
| Area per zone                    | ZoneArea           | 1 to N    |         | Real   |               |
| Zone LMTD correction factor      | ZoneFT             | 1 to N    |         | Real   |               |
| Zone U value                     | ZoneUVal           | 0 to N- 1 |         | Real   |               |
| Zone tube side film coefficient  | ZoneTubeFilmCoeff  | 1 to N    |         | Real   |               |
| Zone shell side film coefficient | ZoneShellFilmCoeff | 1 to N    |         | Real   |               |
