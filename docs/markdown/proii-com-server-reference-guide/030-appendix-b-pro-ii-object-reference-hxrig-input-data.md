# Appendix B: Pro II Object Reference: HXRIG Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 304-318. Docling detected 16 table(s) in this section.

## Table B.15B Simple Heat Exchanger Unit Properties

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                           |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| Cold side Internal product StreamID                   | MergedProduct                                         | 1                                                     |                                                       | Strm ID                                               |                                                       |
| Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream | Combined Stream Properties (Internal), Class = Stream |
| Temperature                                           | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |
| Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                       |
| Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                       |
| Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                       |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table 3-1

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                        | Attribute Name           | Index            | Units            | Type             | Description      |
|---------------------------------|--------------------------|------------------|------------------|------------------|------------------|
| HXRIG Input Data                | HXRIG Input Data         | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data |
| Documentation, Descriptive name | Class = HxRigIn UnitName |                  |                  | Char             | 40 char max      |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                              | Attribute Name            | Index                     | Units                     | Type                      | Description               |
|---------------------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|
| HXRIG Input Data                      | HXRIG Input Data          | HXRIG Input Data          | HXRIG Input Data          | HXRIG Input Data          | HXRIG Input Data          |
| Feeds, Class = HxRigIn                | Feeds, Class = HxRigIn    | Feeds, Class = HxRigIn    | Feeds, Class = HxRigIn    | Feeds, Class = HxRigIn    | Feeds, Class = HxRigIn    |
| Number of feeds                       | CurrentFeeds              |                           |                           | Int                       |                           |
| Feed StreamIDs                        | FeedData                  | 0 to N-1                  |                           | Strm ID                   | N=CurrentFeeds            |
| Starting index shell side feeds       | FirstFeed                 | 0                         |                           | Int                       | Always has value of 1     |
| Ending index shell side feeds         | LastFeed                  | 0                         |                           | Int                       |                           |
| Starting index of tube cold side feed | FirstFeed                 | 1                         |                           | Int                       |                           |
| Ending index tube side feeds          | LastFeed                  | 1                         |                           | Int                       | Always has value of N     |
| Shell-side thermo method set          | MethodData                | 0                         |                           | Meth ID                   |                           |
| Tube-side thermo method set           | MethodData                | 1                         |                           | Meth ID                   |                           |
| Products, Class = HxRigIn             | Products, Class = HxRigIn | Products, Class = HxRigIn | Products, Class = HxRigIn | Products, Class = HxRigIn | Products, Class = HxRigIn |
| Number of products                    | CurrentProducts           |                           |                           | Int                       |                           |
| Product StreamIDs                     | ProductData               | 0 to N-1                  |                           | Strm ID                   | N=CurrentProdu cts        |
| HXRIG Input Data                    | HXRIG Input Data               | HXRIG Input Data               | HXRIG Input Data               | HXRIG Input Data               | HXRIG Input Data                                                                                  |
| Product stream phases               | ProductStoreData               | 0 to N-1                       |                                | Int                            | 1-Vapor 2-Liquid 3-Solid 4-Mixed                                                                  |
| Starting index shell side products  | FirstProduct                   | 0                              |                                | Int                            | Always has value of 1                                                                             |
| Ending index shell side products    | LastProduct                    | 0                              |                                | Int                            |                                                                                                   |
| Starting index of tube side product | FirstProduct                   | 1                              |                                | Int                            |                                                                                                   |
| Ending index tube side products     | LastProduct                    | 1                              |                                | Int                            | Always has value of N                                                                             |
| Configuration, Class = HxRigIn      | Configuration, Class = HxRigIn | Configuration, Class = HxRigIn | Configuration, Class = HxRigIn | Configuration, Class = HxRigIn | Configuration, Class = HxRigIn                                                                    |
| Calculation Type                    | SpecType                       |                                |                                | Int                            | 0 - Rating mode 1 - Shell temperature specified 2 - Tube temperature specified 3 - Duty specified |
| Number of tubes                     | NumOfTubes                     |                                |                                | Int                            |                                                                                                   |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                        | Attribute Name        | Index Units      | Type             | Description                      |
|---------------------------------|-----------------------|------------------|------------------|----------------------------------|
| HXRIG Input Data                | HXRIG Input Data      | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data                 |
| per shell                       | per shell             |                  |                  |                                  |
| Area per shell                  | UnitAreaPerShellIn    | AREA             | Real             |                                  |
| Shell Inside diameter           | ShellID               | DFLT             | Real             |                                  |
| Number of shells in series      | NumOfSerShells        |                  | Int              |                                  |
| Number of shells in parallel    | NumOfParShells        |                  | Int              |                                  |
| Number of tube passes per shell | NumOfTubePasses       |                  | Int              |                                  |
| Orientation                     | PositionType          |                  | Int              | 1 - Horizontal 2 - Vertical      |
| Flow configuration              | FlowTypeFlag          |                  | Int              | 0 - Countercurrent 1 - Cocurrent |
| TEMA Types - IJK                | TEMA Types - IJK      | TEMA Types - IJK | TEMA Types - IJK | TEMA Types - IJK                 |
| Front type "I"                  | TEMATypeFrontEndF lag |                  | Int              | 0 UNDEF 1 A 2 B 3 C 4 N          |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                              | Attribute Name       | Index            | Units            | Type             | Description                         |
|---------------------------------------|----------------------|------------------|------------------|------------------|-------------------------------------|
| HXRIG Input Data                      | HXRIG Input Data     | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data                    |
|                                       |                      |                  |                  |                  | 5 D 7 F                             |
| Shell type "J"                        | TEMATypeShellFlag    |                  |                  | Int              | 0 UNDEF 1 E 2 F 3 G 4 H 5 J 6 K 7 X |
| Rear type "K"                         | TEMATypeRearEndFl ag |                  |                  | Int              | 0 UNDEF 1 S 2 T 3 U 4 L 5 M 6 N 7 P |
| Character Representation of TEMA Type | TEMATypeChar         |                  |                  | Char             | 8 W i.e., "AES"                     |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                   | Attribute Name             | Index                      | Units                      | Type                       | Description                                    |
|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|------------------------------------------------|
| HXRIG Input Data           | HXRIG Input Data           | HXRIG Input Data           | HXRIG Input Data           | HXRIG Input Data           | HXRIG Input Data                               |
| Tube Data, Class = HxRigIn | Tube Data, Class = HxRigIn | Tube Data, Class = HxRigIn | Tube Data, Class = HxRigIn | Tube Data, Class = HxRigIn | Tube Data, Class = HxRigIn                     |
| Tube thickness type flag   | TubeThckFlag               |                            |                            | Int                        | 1 - Inside Diameter 2 - Wall thickness 3 - BWG |
| Inside diameter            | TubeID                     |                            | FLEN                       | Real                       |                                                |
| Tube wall thickness        | TubeThck                   |                            | FLEN                       | Real                       |                                                |
| Tube BWG                   | TubeBWG                    |                            |                            | Int                        |                                                |
| Tube length                | TubeLen                    |                            | LENG                       | Real                       |                                                |
| Tube outside diameter      | TubeOD                     |                            | FLEN                       | Real                       |                                                |
| Tube pitch                 | TubePitch                  |                            | FLEN                       | Real                       |                                                |
| Tube pitch pattern         | PitchPattern               |                            |                            | Int                        | 1 = 30 2 = 90 3 = 60 4 = 45                    |
| Tubesheet thickness        | TubeSheetThck              |                            | FLEN                       | Real                       |                                                |
| Fin area calc flag         | FinExistFlag               |                            |                            | Int                        | 1 - No finned tubes                            |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                     | Attribute Name               | Index                        | Units                        | Type                         | Description                                                         |
|------------------------------|------------------------------|------------------------------|------------------------------|------------------------------|---------------------------------------------------------------------|
| HXRIG Input Data             | HXRIG Input Data             | HXRIG Input Data             | HXRIG Input Data             | HXRIG Input Data             | HXRIG Input Data                                                    |
|                              |                              |                              |                              |                              | 2 - Area from fin data 3 - Area per ft tube supplied                |
| Surface area                 | FinArea                      |                              | AREA                         | Real                         |                                                                     |
| Fins per inch                | FinsPerInch                  |                              |                              | Real                         |                                                                     |
| Fin thickness                | FInthck                      |                              | FLEN                         | Real                         |                                                                     |
| Fin height about root        | FinHgt                       |                              | FLEN                         | Real                         |                                                                     |
| Fin root diameter            | FinRootDia                   |                              | FLEN                         | Real                         |                                                                     |
| Baffle Data, Class = HxRigIn | Baffle Data, Class = HxRigIn | Baffle Data, Class = HxRigIn | Baffle Data, Class = HxRigIn | Baffle Data, Class = HxRigIn | Baffle Data, Class = HxRigIn                                        |
| Baffle type                  | BaffleType                   |                              |                              | Int                          | 1 - Single 2 - Double 5 - No baffles (3 and 4 not in use in PRO/II) |
| Tubes in baffle windows      | TubesExistFlag               |                              |                              | Int                          | 0 - Normal 1 - No tubes in windows                                  |
| Baffle geometry type         | BaffleGeometryFlag           |                              |                              | Int                          | 1 - Based on baffle cut 2 - Based on Net                            |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                               | Attribute Name                         | Index                                  | Units                                  | Type                                   | Description                                   |
|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|-----------------------------------------------|
| HXRIG Input Data                       | HXRIG Input Data                       | HXRIG Input Data                       | HXRIG Input Data                       | HXRIG Input Data                       | HXRIG Input Data                              |
|                                        |                                        |                                        |                                        |                                        | free area ratio                               |
| Baffle cut fraction                    | BaffleCutFrac                          |                                        |                                        | Real                                   |                                               |
| Baffle net free area ratio             | NetFreeAreaRatio                       |                                        |                                        | Real                                   |                                               |
| Center spacing                         | BaffleSpc                              |                                        | DFLT                                   | Real                                   |                                               |
| Inlet spacing                          | InletBaffleSpc                         |                                        | DFLT                                   | Real                                   |                                               |
| Outlet spacing                         | OutletBaffleSpc                        |                                        | DFLT                                   | Real                                   |                                               |
| Baffle thickness                       | BaffleThck                             |                                        | DFLT                                   | Real                                   |                                               |
| Number of pairs of sealing strips      | NumOfSealStripPairs                    |                                        |                                        | Int                                    |                                               |
| Film Coefficient Data, Class = HxRigIn | Film Coefficient Data, Class = HxRigIn | Film Coefficient Data, Class = HxRigIn | Film Coefficient Data, Class = HxRigIn | Film Coefficient Data, Class = HxRigIn | Film Coefficient Data, Class = HxRigIn        |
| Overall U-value estimate               | UValEstIn                              |                                        |                                        | Real                                   |                                               |
| Overall U-value scale factor           | USclFct                                |                                        |                                        | Real                                   |                                               |
| Tube-side film coefficient method      | TubeFilmOption                         |                                        |                                        | Int                                    | 1 - Use scale factor 2 - Use film coefficient |
| Tube-side film coefficient             | TubeFilmCoeff                          |                                        |                                        | Real                                   |                                               |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                            | Attribute Name                      | Index                               | Units                               | Type                                | Description                                              |
|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|----------------------------------------------------------|
| HXRIG Input Data                    | HXRIG Input Data                    | HXRIG Input Data                    | HXRIG Input Data                    | HXRIG Input Data                    | HXRIG Input Data                                         |
| Tube-side scale factor              | TubeFilmCoeffSclFct                 |                                     |                                     | Real                                |                                                          |
| Tube-side fouling resistance        | TubeFoulFct                         |                                     |                                     | Real                                |                                                          |
| Tube-side fouling thickness         | TubeFoulLayerThck                   |                                     |                                     | Real                                |                                                          |
| Shell-side film coefficient method  | ShellFilmOption                     |                                     |                                     | Int                                 | 1 - Use scale factor 2 - Use film coefficient            |
| Shell-side film coefficient         | ShellFilmCoeff                      |                                     |                                     | Real                                |                                                          |
| Shell-side scale factor             | ShellFilmCoeffSclFct                |                                     |                                     | Real                                |                                                          |
| Shell-side fouling resistance       | ShellFoulFct                        |                                     |                                     | Real                                |                                                          |
| Shell-side fouling thickness        | ShellFoulLayerThck                  |                                     |                                     | Real                                |                                                          |
| Pressure Drop Data, Class = HxRigIn | Pressure Drop Data, Class = HxRigIn | Pressure Drop Data, Class = HxRigIn | Pressure Drop Data, Class = HxRigIn | Pressure Drop Data, Class = HxRigIn | Pressure Drop Data, Class = HxRigIn                      |
| Tube-side pressure drop type flag   | TubePressDropFlag                   |                                     |                                     | Int                                 | 1 - Use DP scale factor 2 - Use DP/shell 3 - Use DP/Unit |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                    | Attribute Name                 | Index Units                      | Type                             | Description                                                    |
|---------------------------------------------|--------------------------------|----------------------------------|----------------------------------|----------------------------------------------------------------|
| HXRIG Input Data                            | HXRIG Input Data               | HXRIG Input Data                 | HXRIG Input Data                 | HXRIG Input Data                                               |
| Tube-side pressure drop scale factor        | TubePressDropSclFct            | PDIF                             | Real                             |                                                                |
| Tube-side pressure drop per shell           | TubePressDropShell             | PDIF                             | Real                             |                                                                |
| Tube-side pressure drop per unit            | TubePressDropUnit              | PDIF                             | Real                             |                                                                |
| Shell-side pressure drop type flag          | ShellPressDropFlag             |                                  | Real                             | 1 - Use DP scale factor 2 - Use DP/shell 3 - Use DP/Unit       |
| Shell-side pressure drop scale factor       | ShellPressDropSclFct           | PDIF                             | Real                             |                                                                |
| Shell-side pressure drop per shell          | ShellPressDropShell            | PDIF                             | Real                             |                                                                |
| Shell-side pressure drop per unit           | ShellPressDropUnit             |                                  | Real                             |                                                                |
| Shell-side pressure drop calculation method | ShellDPCorrMeth                |                                  | Int                              | 0 - Use Bell method 1 - Use stream method (Wills and Johnston) |
| Material Data, Class = HxRigIn              | Material Data, Class = HxRigIn | Material Data, Class = HxRigIn   | Material Data, Class = HxRigIn   | Material Data, Class = HxRigIn                                 |
| Tube material                               | TubeMatCode                    | 1 - "Carbon - Steel"2 - "Carbon- | 1 - "Carbon - Steel"2 - "Carbon- | 1 - "Carbon - Steel"2 - "Carbon-                               |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property         | Attribute Name   | Index            | Units                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Type                                       | Description                |
|------------------|------------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|----------------------------|
| HXRIG Input Data | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | HXRIG Input Data                           | HXRIG Input Data           |
| Shell material   | ShellMatCode     |                  | moly - Steel" 3 - "Chrome-moly - Steel" 4 - "Low - Chrome - Steel" 5 - "Medium - Chrome - Steel" 6 - "Straight - Chrome - Steel" 7 - "304 - Stainless - Steel" 8 - "310 - Stainless - Steel" 9 - "316 - Stainless - Steel" 10 - "321 - Stainless - Steel" 20 - "Aluminum - 1060-H14" 21 - "Aluminum - 1100 - Annealed" 22 - "Aluminum - 3003 - H14 - Annealed" 23 - "Aluminum - 3003 - H25 - Annealed" 24 - "Aluminum - 6061 - T4 - Annealed" 25 - "Aluminum - 6061 - T6 - Annealed" 30 - "Copper" 31 - "Arsenical - Copper" 32 - 33 - 34 - "Copper | "Copper - Nickel "Copper - Nickel - Nickel | - 90/10" - 80/20" - 70/30" |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                           | Attribute Name   | Index            | Units                                                                                                                                                                                                                                                                                                                                                                                                           | Type                                                                                                                                                                                                                                                                                                                                                                                                            | Description                                                                                                                                                                                                                                                                                                                                                                                                     |
|------------------------------------|------------------|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| HXRIG Input Data                   | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data                                                                                                                                                                                                                                                                                                                                                                                                | HXRIG Input Data                                                                                                                                                                                                                                                                                                                                                                                                | HXRIG Input Data                                                                                                                                                                                                                                                                                                                                                                                                |
|                                    |                  |                  | 35 - "Copper - Nickel - 60/40" 40 - "Red - Brass - 85 Cr, 15 Zn" 41 - "Admirality - 71 Cu, 28 Zn, 1Sn" 42 - "Commercia - Brass - 55 Cu, 34 Zn" 43 - "Muntz - Metal - 60 Cu, 40 Zn" 44 - "Aluminum - Bronze - 93 Cu, 5 Al" 45 - "Aluminum - Brass - 78 Cu, 2 Al" 50 - "Nickel - Annealed" 51 - "Low - Carbon - Nickel - Annealed" 52 - "Monel - Nickel - 70 Ni, 30 Cu" 53 - "Inconel - 600 - 76 Ni, 16 Cr, 8 Fe" | 35 - "Copper - Nickel - 60/40" 40 - "Red - Brass - 85 Cr, 15 Zn" 41 - "Admirality - 71 Cu, 28 Zn, 1Sn" 42 - "Commercia - Brass - 55 Cu, 34 Zn" 43 - "Muntz - Metal - 60 Cu, 40 Zn" 44 - "Aluminum - Bronze - 93 Cu, 5 Al" 45 - "Aluminum - Brass - 78 Cu, 2 Al" 50 - "Nickel - Annealed" 51 - "Low - Carbon - Nickel - Annealed" 52 - "Monel - Nickel - 70 Ni, 30 Cu" 53 - "Inconel - 600 - 76 Ni, 16 Cr, 8 Fe" | 35 - "Copper - Nickel - 60/40" 40 - "Red - Brass - 85 Cr, 15 Zn" 41 - "Admirality - 71 Cu, 28 Zn, 1Sn" 42 - "Commercia - Brass - 55 Cu, 34 Zn" 43 - "Muntz - Metal - 60 Cu, 40 Zn" 44 - "Aluminum - Bronze - 93 Cu, 5 Al" 45 - "Aluminum - Brass - 78 Cu, 2 Al" 50 - "Nickel - Annealed" 51 - "Low - Carbon - Nickel - Annealed" 52 - "Monel - Nickel - 70 Ni, 30 Cu" 53 - "Inconel - 600 - 76 Ni, 16 Cr, 8 Fe" |
| Tube material user- supplied name  | TubeMatName      |                  | 60 - CHAR                                                                                                                                                                                                                                                                                                                                                                                                       | "Titanium - Grade Char                                                                                                                                                                                                                                                                                                                                                                                          | 2"                                                                                                                                                                                                                                                                                                                                                                                                              |
| Tube material density              | TubeDens         |                  | DENS                                                                                                                                                                                                                                                                                                                                                                                                            | Real                                                                                                                                                                                                                                                                                                                                                                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                 |
| Tube material thermal conductivity | TubeThermCond    |                  | TCON                                                                                                                                                                                                                                                                                                                                                                                                            | Real                                                                                                                                                                                                                                                                                                                                                                                                            |                                                                                                                                                                                                                                                                                                                                                                                                                 |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                           | Attribute Name                  | Index                           | Units                           | Type                            | Description                                                              |
|------------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|--------------------------------------------------------------------------|
| HXRIG Input Data                   | HXRIG Input Data                | HXRIG Input Data                | HXRIG Input Data                | HXRIG Input Data                | HXRIG Input Data                                                         |
| Shell material user- supplied name | ShellMatName                    |                                 | CHAR                            | Char                            |                                                                          |
| Shell material density             | ShellDens                       |                                 | DENS                            | Real                            |                                                                          |
| PrInt Options, Class = HxRigIn     | PrInt Options, Class = HxRigIn  | PrInt Options, Class = HxRigIn  | PrInt Options, Class = HxRigIn  | PrInt Options, Class = HxRigIn  | PrInt Options, Class = HxRigIn                                           |
| Extended TEMA sheet prIntout flag  | ExtendedPrIntFlag               |                                 |                                 | Int                             | 1 - Do not prInt extended report 2 - PrInt extended report               |
| Zones analysis flag                | ZonesPrIntFlag                  |                                 |                                 | Int                             | 1 - Do not run zones analysis 2 - Run zones report                       |
| Plot zones analysis flag           | PlotFlag                        |                                 |                                 | Int                             | 0 - No zones plot 1 - Generate zones plot                                |
| Nozzle Options, Class = HxRigIn    | Nozzle Options, Class = HxRigIn | Nozzle Options, Class = HxRigIn | Nozzle Options, Class = HxRigIn | Nozzle Options, Class = HxRigIn | Nozzle Options, Class = HxRigIn                                          |
| Use tube-side nozzles flag         | TubeNozzleType                  |                                 |                                 | Int                             | 0 - No nozzle 1 - Program sized 2 - User supplied tube-side nozzle sizes |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                 | Attribute Name      | Index Units      | Type             | Description                                                                                        |
|------------------------------------------|---------------------|------------------|------------------|----------------------------------------------------------------------------------------------------|
| HXRIG Input Data                         | HXRIG Input Data    | HXRIG Input Data | HXRIG Input Data | HXRIG Input Data                                                                                   |
| Tube-side inlet nozzle inside diameter   | TubeNozzleInletID   | FLEN             |                  |                                                                                                    |
| Tube-side outlet nozzle inside diameter  | TubeNozzleOutletID  | FLEN             |                  |                                                                                                    |
| Use Shell-side nozzles flag              | ShellNozzleType     |                  | Int              | 0 - No nozzle 1 - Program sized 2 - User supplied shell-side nozzle sizes 3 - Annular, user sized. |
| Shell-side inlet nozzle inside diameter  | ShellNozzleInletID  | FLEN             | Real             |                                                                                                    |
| Shell-side outlet nozzle inside diameter | ShellNozzleOutletID | FLEN             | Real             |                                                                                                    |
| Annular inlet nozzle wall clearance      | AnnInletClr         | FLEN             | Real             |                                                                                                    |
| Annular inlet nozzle groove area         | AnnInletLen         | FLEN             | Real             |                                                                                                    |

## Table B.16A Rigorous Heat Exchanger Input Data

Read an attribute: Value=HXObject.GetAttribute(AttributeName, Index)

Write an attribute: HXObject.PutAttribute(Value,AttributeName, Index)

| Property                                       | Attribute Name                                 | Index Units                                    | Type                                           | Description                                                                       |
|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|-----------------------------------------------------------------------------------|
| HXRIG Input Data                               | HXRIG Input Data                               | HXRIG Input Data                               | HXRIG Input Data                               | HXRIG Input Data                                                                  |
| Annular inlet nozzle length                    | AnnInletArea                                   | FARE                                           | Real                                           |                                                                                   |
| Annular outlet nozzle wall clearance           | AnnOutletClr                                   | FLEN                                           | Real                                           |                                                                                   |
| Annular outlet nozzle groove area              | AnnOutletArea                                  | FLEN                                           | Real                                           |                                                                                   |
| Annular outlet nozzle length                   | AnnOutletLen                                   | FARE                                           | Real                                           |                                                                                   |
| Attached Column Configuration, Class = HxRigIn | Attached Column Configuration, Class = HxRigIn | Attached Column Configuration, Class = HxRigIn | Attached Column Configuration, Class = HxRigIn | Attached Column Configuration, Class = HxRigIn                                    |
| Attachment present                             | AttachedSideFlag                               |                                                | Int                                            | 0 - Not attached 1 - Hot side attached 2 - Cold side attached                     |
| Attached column ID                             | AttachedUnit                                   |                                                | Unit ID                                        |                                                                                   |
| Attachment heater type                         | AttachedTypeFlag                               |                                                | Int                                            | 0 - Not attached 1 - Condenser 2 - Reboiler 3 - Pumparound heater/cooler 4 - Side |
