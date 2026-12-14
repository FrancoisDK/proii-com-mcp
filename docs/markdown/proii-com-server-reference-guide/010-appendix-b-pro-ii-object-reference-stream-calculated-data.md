# Appendix B: Pro II Object Reference: Stream Calculated Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 167-192. Docling detected 30 table(s) in this section.

## TableB.3A Stream Input Data

Read an attribute:StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                      | Attribute Name    | Index             | Units Type        | Description                                                           |
|-------------------------------|-------------------|-------------------|-------------------|-----------------------------------------------------------------------|
| Stream Input Data             | Stream Input Data | Stream Input Data | Stream Input Data | Stream Input Data                                                     |
|                               |                   | 1                 | ID                |                                                                       |
| Starting value index          | GenStart          |                   | Int               |                                                                       |
| Ending value index            | GenEnd            |                   | Int               |                                                                       |
| Value                         | GenData           |                   | Real              | Values between GenStart[i] and GenEnd[i] indices belong to GenComp[i] |
| Number of non- zero cuts data | NumGenNonZ        |                   | InT               | Number of non-zero cuts for general                                   |

The names of the general attributes are defined in CompGen object. The data supplied in streams are the values for these general attribute names.

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                       | Attribute Name                                 | Index                                          | Units                                          | Type                                           | Description                                    |
|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|------------------------------------------------|
| Stream Calculated Data                         | Stream Calculated Data                         | Stream Calculated Data                         | Stream Calculated Data                         | Stream Calculated Data                         | Stream Calculated Data                         |
| Calculated Stream Properties, Class = CompCalc | Calculated Stream Properties, Class = CompCalc | Calculated Stream Properties, Class = CompCalc | Calculated Stream Properties, Class = CompCalc | Calculated Stream Properties, Class = CompCalc | Calculated Stream Properties, Class = CompCalc |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                     | Attribute Name                               | Index                                        | Units                                        | Type                                         | Description                                  |
|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|
| Component ID                                 | ComponentId                                  | 0 to NOC -1                                  |                                              | Com p. ID                                    |                                              |
| Calculated Stream Properties, Class = Stream | Calculated Stream Properties, Class = Stream | Calculated Stream Properties, Class = Stream | Calculated Stream Properties, Class = Stream | Calculated Stream Properties, Class = Stream | Calculated Stream Properties, Class = Stream |
| Component mole fractions                     | TotalComposition                             | 0 to NOC -1                                  |                                              | Real                                         |                                              |
| Vapor phase compositions                     | VaporCompositio n                            | 0 to NOC -1                                  |                                              | Real                                         |                                              |
| Liquid phase compositions                    | LiquidCompositio n                           | 0 to NOC -1                                  |                                              | Real                                         |                                              |
| Solid phase compositions                     | SolidComposition                             | 0 to NOC -1                                  |                                              | Real                                         |                                              |
| Temperature                                  | Temperature                                  |                                              | TEMP                                         | Real                                         |                                              |
| Pressure                                     | Pressure                                     |                                              | PRES                                         | Real                                         |                                              |
| Mole flow rate                               | TotalMolarRate                               |                                              | MRAT                                         | Real                                         |                                              |
| Mole fraction vapor                          | VaporFraction                                |                                              |                                              | Real                                         |                                              |
| Mole fraction total liquid                   | LiquidFraction                               |                                              |                                              | Real                                         |                                              |
| Mole fraction water or L2 liquid             | WaterFraction                                |                                              |                                              | Real                                         |                                              |
| Inert weight rate                            | InertWeightRate                              |                                              | WTRA                                         | Real                                         |                                              |
| Weight fraction solids                       | SolidFraction                                |                                              |                                              | Real                                         |                                              |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                  | Attribute Name      | Index   | Units   | Type   | Description   |
|---------------------------|---------------------|---------|---------|--------|---------------|
| Molar enthalpy            | TotalMolarEnthal py |         | ENTH    | Real   |               |
| Molar entropy             | TotalMolarEntrop y  |         | ENTR    | Real   |               |
| Critical Temperature      | CritTempFmKVal      |         | TABS    | Real   |               |
| True Critical Temperature | TrueCriticalTemp    |         | TABS    | Real   |               |
| True Critical Pressure    | TrueCriticalPres    |         | PABS    | Real   |               |
| True Critical Volume      | TrueCriticalVolu me |         | LIQV    | Real   |               |

## Bulk Total Stream Properties, Class = SrBulkProp

| Molecular weight                       | BulkMwOfPhase   |      | Real   |
|----------------------------------------|-----------------|------|--------|
| Acentric factor                        | BulkAccenFactor |      | Real   |
| Tc                                     | BulkCritTemp    | TABS | Real   |
| Pc                                     | BulkCritPres    | PABS | Real   |
| Vc                                     | BulkCritVolume  | LIQV | Real   |
| Zc                                     | BulkCritZFactor |      | Real   |
| Density, Actual conditions             | BulkDensityAct  | DENS | Real   |
| Density (Sp. Gravity), Std. Conditions | BulkDensityStd  | DENS | Real   |
| Thermal conductivity                   | BulkThermalCon  | COND | Real   |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name    | Index   | Units   | Type   | Description   |
|------------------------------------------|-------------------|---------|---------|--------|---------------|
|                                          | d                 |         |         |        |               |
| Viscosity                                | BulkViscosity     |         | VISC    | Real   |               |
| Surface Tension                          | BulkSurfTension   |         | SURF    | Real   |               |
| Normal boiling point, molar composition  | BulkNBPMole       |         | TEMP    | Real   |               |
| Normal boiling point, weight composition | BulkNBPWt         |         | TEMP    | Real   |               |
| Normal boiling point, Volume composition | BulkNBPVol        |         | TEMP    | Real   |               |
| UOP K-value                              | BulkUOPKvalue     |         |         | Real   |               |
| True vapor pressure                      | BulkTrueVapPres   |         | PRES    | Real   |               |
| Reid vapor pressure (API NAPHTHA)        | BulkReidVapPres N |         |         | Real   |               |
| Reid vapor pressure (API CRUDE)          | BulkReidVapPres C |         |         | Real   |               |
| Reid vapor pressure (ASTM D323-73)       | BulkReidVapPres 3 |         |         | Real   |               |
| Reid vapor pressure (ASTM D323-94)       | BulkReidVapPres 4 |         |         | Real   |               |
| Reid vapor pressure (ASTM D4953-91)      | BulkReidVapPres 5 |         |         | Real   |               |
| Reid vapor pressure (ASTM D5191-91)      | BulkReidVapPres 6 |         |         | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                          | Attribute Name                                    | Index                                             | Units                                             | Type                                              | Description                                       |
|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|
| Reid vapor pressure (IDL Method)                  | BulkReidVapPres 7                                 |                                                   |                                                   | Real                                              |                                                   |
| Reid Vapor Pressure (ASTM D323-82)                | BulkReidVapPres 78                                |                                                   |                                                   | Real                                              |                                                   |
| Gross heating value                               | BulkGrossHeatV alue                               |                                                   | HVAL                                              | Real                                              |                                                   |
| Lower heating value                               | BulkLowerHeatV alue                               |                                                   | HVAL                                              | Real                                              |                                                   |
| Gas Wobbe index                                   | BulkWobbeIndex                                    |                                                   |                                                   | Real                                              |                                                   |
| Rate of flow of C2+                               | BulkC2Plus                                        |                                                   |                                                   | Real                                              |                                                   |
| Rate of flow of C3+                               | BulkC3Plus                                        |                                                   |                                                   | Real                                              |                                                   |
| Heat capacity, constant pressure                  | BulkCP                                            |                                                   | CP                                                | Real                                              |                                                   |
| Cp/Cv Ratio                                       | BulkCPCVRatio                                     |                                                   |                                                   | Real                                              |                                                   |
| pH value                                          | BulkPH                                            |                                                   |                                                   | Real                                              |                                                   |
| Ionic Strength                                    | BulkIonicStrengt h                                |                                                   |                                                   | Real                                              |                                                   |
| BulkTemperature                                   | BulkTemp                                          |                                                   | TABS                                              | Real                                              |                                                   |
| Refinery Inspection Properties, Class = SrRefProp | Refinery Inspection Properties, Class = SrRefProp | Refinery Inspection Properties, Class = SrRefProp | Refinery Inspection Properties, Class = SrRefProp | Refinery Inspection Properties, Class = SrRefProp | Refinery Inspection Properties, Class = SrRefProp |
| Kinematic viscosity                               | BulkKinematicVis c                                |                                                   | KVIS                                              | Real                                              |                                                   |
| Cloud point                                       | BulkCloudPoint                                    |                                                   | TEMP                                              | Real                                              |                                                   |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                 | Attribute Name       | Index   | Units   | Type   | Description   |
|--------------------------|----------------------|---------|---------|--------|---------------|
| Pour point               | BulkPourPoint        |         | TEMP    | Real   |               |
| Flash point (Close cup)  | BulkFlashPointC Cup  |         | TEMP    | Real   |               |
| Sulfur content           | BulkSulfurConten t   |         | PCT     | Real   |               |
| Cetane number            | BulkCetaneNumb er    |         |         | Real   |               |
| Smoke point              | BulkSmokePoint       |         |         | Real   |               |
| Total aromatics content  | BulkTotalAromati cs  |         | PCT     | Real   |               |
| Naphthene content        | BulkNaphthene        |         | PCT     | Real   |               |
| Total paraffin content   | BulkTotalParaffin    |         | PCT     | Real   |               |
| Hydrogen content         | BulkHydrogenCo ntent |         | PCT     | Real   |               |
| Carbon content           | BulkCarbonConte nt   |         | PCT     | Real   |               |
| Vanadium content         | BulkVanadiumCo ntent |         | PPM     | Real   |               |
| Nickel content           | BulkNickelConten t   |         | PPM     | Real   |               |
| Oxygen content           | BulkOxygenCont ent   |         | PPM     | Real   |               |
| Nitrogen content (Total) | BulkTotalNitroge n   |         | PCT     | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                      | Attribute Name        | Index   | Units   | Type   | Description   |
|-------------------------------|-----------------------|---------|---------|--------|---------------|
| Nitrogen content (Basic)      | BulkBasicNitroge n    |         | PCT     | Real   |               |
| Nitrogen content (Non- basic) | BulkNonBasicNitr ogen |         | PCT     | Real   |               |
| Asphaltene content (C5)       | BulkAsphalteneC 5     |         | PPM     | Real   |               |
| Asphaltene content (C7)       | BulkAsphalteneC 7     |         | PPM     | Real   |               |
| Penetration index             | BulkPenetrationIn dex |         |         | Real   |               |
| Freeze point temperature      | BulkFreezePoint       |         | TEMP    | Real   |               |
| Conradson carbon residue      | BulkConradsonC Resid  |         | PCT     | Real   |               |
| Carbon-Hydrogen ratio         | BulkCToHRatio         |         |         | Real   |               |
| Wax content                   | BulkWaxContent        |         | PCT     | Real   |               |
| Ash content                   | BulkAshContent        |         | PCT     | Real   |               |
| Octane number (Research)      | BulkROctaneNu mber    |         |         | Real   |               |
| Octane number (Motor)         | BulkMOctaneNu mber    |         |         | Real   |               |
| Refractive index              | BulkRefrIndexC2 0     |         |         | Real   |               |
| Luminosity number             | BulkLuminosityN       |         |         | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                      | Attribute Name       | Index   | Units   | Type   | Description   |
|-------------------------------|----------------------|---------|---------|--------|---------------|
|                               | umber                |         |         |        |               |
| Noack volatality              | BulkNoackVolatili ty |         |         | Real   |               |
| Cetane index                  | BulkCetaneIndex      |         |         | Real   |               |
| Mercaptan content             | BulkMercaptan        |         | PPM     | Real   |               |
| Naphthalene content           | BulkNaphthalene      |         | PCT     | Real   |               |
| Aniline point                 | BulkAnalinePoint     |         | TEMP    | Real   |               |
| Bromine number                | BulkBromineNum ber   |         |         | Real   |               |
| Neutralization number         | BulkNeutralizatio n  |         |         | Real   |               |
| Cold Filter Plug Point        | BulkCFPP             |         | TEMP    | Real   |               |
| Softening point               | BulkSofteningPoi nt  |         |         | Real   |               |
| Phenol content                | BulkPhenolConte nt   |         | PPM     | Real   |               |
| Octane number (Motor, 3ML)    | BulkMOctaneNu mberL  |         |         | Real   |               |
| Octane number (Research, 3ML) | BulkROctaneNu mberL  |         |         | Real   |               |
| Sulfur content (Aliphatic)    | BulkAliphaticSulf ur |         | PCT     | Real   |               |
| Refractive index (70 C)       | BulkRefrIndexC7      |         |         | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                      | Attribute Name       | Index   | Units   | Type   | Description   |
|-------------------------------|----------------------|---------|---------|--------|---------------|
|                               | 0                    |         |         |        |               |
| Aromatic Ring content         | BulkAromaticRin g    |         | PCT     | Real   |               |
| Iron content                  | BulkIronContent      |         | PPM     | Real   |               |
| Aromatics (Weight)            | BulkWtAromatics      |         | PCT     | Real   |               |
| Paraffins (Weight)            | BulkWtParaffins      |         | PCT     | Real   |               |
| Naphthenes (Weight)           | BulkWtNaphthen es    |         | PCT     | Real   |               |
| Boiling point (Mean average)  | BulkMeanAvgBP        |         | TEMP    | Real   |               |
| Boiling point (Cubic average) | BulkCubicAvgBP       |         | TEMP    | Real   |               |
| Boiling point (Molal average) | BulkMolalAvgBP       |         | TEMP    | Real   |               |
| Heat of combustion            | BulkNetHeatingV alue |         |         | Real   |               |
| Mercaptan Sulfur              | BulkMercaptanS ulfur |         | PCT     | Real   |               |
| Total Reactive Sulfur         | BulkTotReactive Sulf |         | PCT     | Real   |               |
| Wong Closed Cup Flash Point   | BulkFlashPointW CCup |         | TEMP    | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                  | Attribute Name                            | Index                                     | Units                                     | Type                                      | Description                               |
|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|
| Bulk Vapor properties, Class = SrBulkProp | Bulk Vapor properties, Class = SrBulkProp | Bulk Vapor properties, Class = SrBulkProp | Bulk Vapor properties, Class = SrBulkProp | Bulk Vapor properties, Class = SrBulkProp | Bulk Vapor properties, Class = SrBulkProp |
| Temperature                               | VapTemp                                   |                                           | TEMP                                      | Real                                      |                                           |
| Pressure                                  | VapPres                                   |                                           | PRES                                      | Real                                      |                                           |
| Vapor mole fraction                       | VapMoleFracOfT ot                         |                                           |                                           | Real                                      |                                           |
| Mole flow rate                            | VapMoleRate                               |                                           | MRAT                                      | Real                                      |                                           |
| Molar enthalpy                            | VapEnthalpy                               |                                           | ENTH                                      | Real                                      |                                           |
| Molar entropy                             | VapEntropy                                |                                           | ENTR                                      | Real                                      |                                           |
| Molecular weight                          | VapMwOfPhase                              |                                           |                                           | Real                                      |                                           |
| Acentric factor                           | VapAccenFactor                            |                                           |                                           | Real                                      |                                           |
| UOP K-Value                               | VapUOPKvalue                              |                                           |                                           | Real                                      |                                           |
| Tc                                        | VapCritTemp                               |                                           | TABS                                      | Real                                      |                                           |
| Pc                                        | VapCritPres                               |                                           | PABS                                      | Real                                      |                                           |
| Vc                                        | VapCritVolume                             |                                           | VAPV                                      | Real                                      |                                           |
| z from density                            | VapCritZFactor                            |                                           |                                           | Real                                      |                                           |
| Density, Actual                           | VapDensityAct                             |                                           | VDEN                                      | Real                                      |                                           |
| Density, standard                         | VapDensityStd                             |                                           | VDEN                                      | Real                                      |                                           |
| Normal boiling point, molal composition   | VapNBPMole                                |                                           | TEMP                                      | Real                                      |                                           |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name   | Index   | Units   | Type   | Description   |
|------------------------------------------|------------------|---------|---------|--------|---------------|
| Normal boiling point, weight composition | VapNBPWt         |         | TEMP    | Real   |               |
| Normal boiling point, Volume composition | VapNBPVol        |         | TEMP    | Real   |               |
| Heat capacity, constant pressure         | VapCP            |         | CP      | Real   |               |
| Heat capacity, constant volume           | VapCV            |         | CP      | Real   |               |
| Cp/Cv ratio                              | VapCPCVRatio     |         |         | Real   |               |
| Viscosity                                | VapViscosity     |         | VISC    | Real   |               |
| Thermal conductivity                     | VapThermalCond   |         | COND    | Real   |               |
| Surface tension                          | VapSurfTension   |         | SURF    | Real   |               |
| True Vapor Pressure                      | VapTrueVapPres   |         | PRES    | Real   |               |
| Reid Vapor Pressure (API NAPHTHA)        | VapReidVapPres N |         |         | Real   |               |
| Reid Vapor Pressure (API CRUDE)          | VapReidVapPres C |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D323-73)       | VapReidVapPres 3 |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D323-94)       | VapReidVapPres 4 |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D4953-91)      | VapReidVapPres 5 |         |         | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                   | Attribute Name                             | Index                                      | Units                                      | Type                                       | Description                                |
|--------------------------------------------|--------------------------------------------|--------------------------------------------|--------------------------------------------|--------------------------------------------|--------------------------------------------|
| Reid Vapor Pressure (ASTM D5191-91)        | VapReidVapPres 6                           |                                            |                                            | Real                                       |                                            |
| Reid Vapor Pressure (IDL Method)           | VapReidVapPres 7                           |                                            |                                            | Real                                       |                                            |
| Reid Vapor Pressure (ASTM D323-82)         | VapReidVapPres 8                           |                                            |                                            | Real                                       |                                            |
| Flash Point                                | VapFlashPoint                              |                                            |                                            | Real                                       |                                            |
| Gross Heating Value                        | VapGrossHeatVa lue                         |                                            | HVAL                                       | Real                                       |                                            |
| Lower Heating Value                        | VapLowerHeatVa lue                         |                                            | HVAL                                       | Real                                       |                                            |
| Gas Wobbe Index                            | VapWobbeIndex                              |                                            |                                            | Real                                       |                                            |
| Rate of flow of C2+                        | VapC2Plus                                  |                                            |                                            | Real                                       |                                            |
| Rate of flow of C3+                        | VapC3Plus                                  |                                            |                                            | Real                                       |                                            |
| pH Value                                   | VapPH                                      |                                            |                                            | Real                                       |                                            |
| Ionic Strength                             | VapIonicStrength                           |                                            |                                            | Real                                       |                                            |
| Bulk Liquid properties, Class = SrBulkProp | Bulk Liquid properties, Class = SrBulkProp | Bulk Liquid properties, Class = SrBulkProp | Bulk Liquid properties, Class = SrBulkProp | Bulk Liquid properties, Class = SrBulkProp | Bulk Liquid properties, Class = SrBulkProp |
| Temperature                                | LiqTemp                                    |                                            | TEMP                                       | Real                                       |                                            |
| Pressure                                   | LiqPres                                    |                                            | PRES                                       | Real                                       |                                            |
| Liquid mole fraction                       | LiqMoleFracOfTo t                          |                                            |                                            | Real                                       |                                            |
| Mole flow rate                             | LiqMoleRate                                |                                            | MRAT                                       | Real                                       |                                            |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name   | Index   | Units   | Type   | Description   |
|------------------------------------------|------------------|---------|---------|--------|---------------|
| Molar enthalpy                           | LiqEnthalpy      |         | ENTH    | Real   |               |
| Entropy                                  | LiqEntropy       |         | ENTR    | Real   |               |
| Molecular weight                         | LiqMwOfPhase     |         |         | Real   |               |
| UOP K-value                              | LiqUOPKvalue     |         |         | Real   |               |
| Acentric factor                          | LiqAccenFactor   |         |         | Real   |               |
| Tc                                       | LiqCritTemp      |         | TABS    | Real   |               |
| Pc                                       | LiqCritPres      |         | PABS    | Real   |               |
| Vc                                       | LiqCritVolume    |         | LIQV    | Real   |               |
| Cp                                       | LiqCP            |         | CP      | Real   |               |
| Cp/Cv Ratio                              | LiqCPCVRatio     |         |         | Real   |               |
| Z from density                           | LiqCritZFactor   |         |         | Real   |               |
| Liquid density, Actual                   | LiqDensityAct    |         | LDEN    | Real   |               |
| Liquid density, Standard                 | LiqDensityStd    |         | LDEN    | Real   |               |
| Normal boiling point, molal composition  | LiqNBPMole       |         | TEMP    | Real   |               |
| Normal boiling point, weight composition | LiqNBPWt         |         | TEMP    | Real   |               |
| Normal boiling point, Volume composition | LiqNBPVol        |         | TEMP    | Real   |               |
| Thermal conductivity                     | LiqThermalCond   |         | COND    | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                            | Attribute Name     | Index   | Units   | Type   | Description   |
|-------------------------------------|--------------------|---------|---------|--------|---------------|
| Viscosity                           | LiqViscosity       |         | VISC    | Real   |               |
| Surface tension                     | LiqSurfTension     |         | SURF    | Real   |               |
| True Vapor Pressure                 | LiqTrueVapPres     |         | PRES    | Real   |               |
| Reid Vapor Pressure (API NAPHTHA)   | LiqReidVapPres N   |         |         | Real   |               |
| Reid Vapor Pressure (API CRUDE)     | LiqReidVapPres C   |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D323-73)  | LiqReidVapPres3    |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D323-94)  | LiqReidVapPres4    |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D4953-91) | LiqReidVapPres5    |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D5191-91) | LiqReidVapPres6    |         |         | Real   |               |
| Reid Vapor Pressure (IDL Method)    | LiqReidVapPres7    |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D323-82)  | LiqReidVapPres8    |         |         | Real   |               |
| Flash Point                         | LiqFlashPoint      |         | TEMP    | Real   |               |
| Gross Heating Value                 | LiqGrossHeatVal ue |         | HVAL    | Real   |               |
| Lower Heating Value                 | LiqLowerHeatVal ue |         | HVAL    | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property            | Attribute Name   | Index   | Units   | Type   | Description             |
|---------------------|------------------|---------|---------|--------|-------------------------|
| Gas Wobbe Index     | LiqWobbeIndex    |         |         | Real   |                         |
| Rate of flow of C2+ | LiqC2Plus        |         |         | Real   | US Gallons/100 Std. FT3 |
| Rate of flow of C3+ | LiqC3Plus        |         |         | Real   | US Gallons/100 Std. FT3 |
| pH Value            | LiqPH            |         |         | Real   |                         |
| Ionic Strength      | LiqIonicStrength |         |         | Real   |                         |

## Dry Stream Total Properties, Class = SrDecProp

| Temperature      | HCTotTemp           | TEMP   | Real   |
|------------------|---------------------|--------|--------|
| Pressure         | HCTotPres           | PRES   | Real   |
| Mole fraction    | HCTotMoleFracO fTot |        | Real   |
| Mole flow rate   | HCTotMoleRate       | MRAT   | Real   |
| Molar enthalpy   | HCTotEnthalpy       | ENTH   | Real   |
| Molar entropy    | HCTotEntropy        | ENTR   | Real   |
| Molecular weight | HCTotMwOfPhas e     |        | Real   |
| Acentric factor  | HCTotAccenFact or   |        | Real   |
| Tc               | HCTotCritTemp       | TABS   | Real   |
| Pc               | HCTotCritPres       | PABS   | Real   |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name    | Index   | Units   | Type   | Description   |
|------------------------------------------|-------------------|---------|---------|--------|---------------|
| Vc                                       | HCTotCritVolume   |         | LIQV    | Real   |               |
| Z from density                           | HCTotCritZFactor  |         |         | Real   |               |
| Heat capacity, Constant pressure         | HCTotCP           |         | CP      | Real   |               |
| Heat capacity, Constant volume           | HCTotCV           |         | CP      | Real   |               |
| Cp/Cv ratio                              | HCTotCPCVRati o   |         |         | Real   |               |
| UOP K value                              | HCTotUOPKvalu e   |         |         | Real   |               |
| Density, Standard                        | HCTotDensityStd   |         | DENS    | Real   |               |
| Density, Actual                          | HCTotDensityAct   |         | DENS    | Real   |               |
| Thermal conductivity                     | HCTotThermalCo nd |         | COND    | Real   |               |
| Surface tension                          | HCTotSurfTensio n |         | SURF    | Real   |               |
| Viscosity                                | HCTotViscosity    |         | VISC    | Real   |               |
| Normal boiling point, molal composition  | HCTotNBPMole      |         | TEMP    | Real   |               |
| Normal boiling point, weight composition | HCTotNBPWt        |         | TEMP    | Real   |               |
| Normal boiling point, Volume composition | HCTotNBPVol       |         | TEMP    | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                            | Attribute Name       | Index   | Units   | Type   | Description             |
|-------------------------------------|----------------------|---------|---------|--------|-------------------------|
| True Vapor Pressure                 | HCTotTrueVapPr es    |         | PRES    | Real   |                         |
| Reid Vapor Pressure (API NAPHTHA)   | HCTotReidVapPr esN   |         |         | Real   |                         |
| Reid Vapor Pressure (API CRUDE)     | HCTotReidVapPr esC   |         |         | Real   |                         |
| Reid Vapor Pressure (ASTM D323-73)  | HCTotReidVapPr es3   |         |         | Real   |                         |
| Reid Vapor Pressure (ASTM D323-94)  | HCTotReidVapPr es4   |         |         | Real   |                         |
| Reid Vapor Pressure (ASTM D4953-91) | HCTotReidVapPr es5   |         |         | Real   |                         |
| Reid Vapor Pressure (ASTM D5191-91) | HCTotReidVapPr es6   |         |         | Real   |                         |
| Reid Vapor Pressure (IDL Method)    | HCTotReidVapPr es7   |         |         | Real   |                         |
| Flash Point                         | HCTotFlashPoint      |         | TEMP    | Real   |                         |
| Gross Heating Value                 | HCTotGrossHeat Value |         | HVAL    | Real   |                         |
| Lower Heating Value                 | HCTotLowerHeat Value |         | HVAL    | Real   |                         |
| Gas Wobbe Index                     | HCTotWobbeInd ex     |         |         | Real   |                         |
| Rate of flow of C2+                 | HCTotC2Plus          |         |         | Real   | US Gallons/100 Std. FT3 |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property            | Attribute Name      | Index   | Units   | Type   | Description             |
|---------------------|---------------------|---------|---------|--------|-------------------------|
| Rate of flow of C3+ | HCTotC3Plus         |         |         | Real   | US Gallons/100 Std. FT3 |
| pH Value            | HCTotPH             |         |         | Real   |                         |
| Ionic Strength      | HCTotIonicStren gth |         |         | Real   |                         |

## Dry Stream Vapor Properties, Class = SrDecProp

| Temperature           | HCVapTemp           | TEMP   | Real   |
|-----------------------|---------------------|--------|--------|
| Pressure              | HCVapPres           | PRES   | Real   |
| Vapor mole fraction   | HCVapMoleFracOf Tot |        | Real   |
| Mole flow rate        | HCVapMoleRate       | MRAT   | Real   |
| Molar enthalpy        | HCVapEnthalpy       | ENTH   | Real   |
| Molar Entropy         | HCVapEntropy        | ENTR   | Real   |
| Molecular weight      | HCVapMwOfPhase      |        | Real   |
| Acentric factor       | HCVapAccenFacto r   |        | Real   |
| UOP K-Value           | HCVapUOPKvalue      |        | Real   |
| Crictical temperature | HCVapCritTemp       | TABS   | Real   |
| Critical Pressure     | HCVapCritPres       | PRES   | Real   |
| Critical Volume       | HCVapCritVolume     | VAPV   | Real   |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name     | Index   | Units   | Type   | Description   |
|------------------------------------------|--------------------|---------|---------|--------|---------------|
| Critical Z                               | HCVapCritZFactor   |         |         | Real   |               |
| Density, Actual                          | HCVapDensityAct    |         | VDEN    | Real   |               |
| Density, standard                        | HCVapDensityStd    |         | VDEN    | Real   |               |
| Normal boiling point, molal composition  | HCVapNBPMole       |         | TEMP    | Real   |               |
| Normal boiling point, weight composition | HCVapNBPWt         |         | TEMP    | Real   |               |
| Normal boiling point, Volume composition | HCVapNBPVol        |         | TEMP    | Real   |               |
| Heat capacity, constant pressure         | HCVapCP            |         | CP      | Real   |               |
| Heat capacity, constant volume           | HCVapCV            |         | CP      | Real   |               |
| Cp/Cv ratio                              | HCVapCPCVRatio     |         |         | Real   |               |
| Viscosity                                | HCVapViscosity     |         | VISC    | Real   |               |
| Thermal conductivity                     | HCVapThermalCo nd  |         | COND    | Real   |               |
| Surface Tension                          | HCVapSurfTension   |         | SURF    | Real   |               |
| True Vapor Pressure                      | HCVapTrueVapPre s  |         | PRES    | Real   |               |
| Reid Vapor Pressure (API NAPHTHA)        | HCVapReidVapPre sN |         |         | Real   |               |
| Reid Vapor Pressure                      | HCVapReidVapPre    |         |         | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                            | Attribute Name       | Index   | Units   | Type   | Description             |
|-------------------------------------|----------------------|---------|---------|--------|-------------------------|
| (API CRUDE)                         | sC                   |         |         |        |                         |
| Reid Vapor Pressure (ASTM D323-73)  | HCVapReidVapPre s3   |         |         | Real   |                         |
| Reid Vapor Pressure (ASTM D323-94)  | HCVapReidVapPre s4   |         |         | Real   |                         |
| Reid Vapor Pressure (ASTM D4953-91) | HCVapReidVapPre s5   |         |         | Real   |                         |
| Reid Vapor Pressure (ASTM D5191-91) | HCVapReidVapPre s6   |         |         | Real   |                         |
| Reid Vapor Pressure (IDL Method)    | HCVapReidVapPre s7   |         |         | Real   |                         |
| Flash Point                         | HCVapFlashPoint      |         | TEMP    | Real   |                         |
| Gross Heating Value                 | HCVapGrossHeatV alue |         | HVAL    | Real   |                         |
| Lower Heating Value                 | HCVapLowerHeat Value |         | HVAL    | Real   |                         |
| Gas Wobbe Index                     | HCVapWobbeInde x     |         |         | Real   |                         |
| Rate of flow of C2+                 | HCVapC2Plus          |         |         | Real   | US Gallons/100 Std. FT3 |
| Rate of flow of C3+                 | HCVapC3Plus          |         |         | Real   | US Gallons/100 Std. FT3 |
| pH Value                            | HCVapPH              |         |         | Real   |                         |
| Ionic Strength                      | HCVapIonicStrengt    |         |         | Real   |                         |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                        | Attribute Name                                  | Index                                           | Units                                           | Type                                            | Description                                     |
|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------|-------------------------------------------------|
|                                                 | h                                               |                                                 |                                                 |                                                 |                                                 |
| Dry Stream Liquid Properties, Class = SrDecProp | Dry Stream Liquid Properties, Class = SrDecProp | Dry Stream Liquid Properties, Class = SrDecProp | Dry Stream Liquid Properties, Class = SrDecProp | Dry Stream Liquid Properties, Class = SrDecProp | Dry Stream Liquid Properties, Class = SrDecProp |
| Temperature                                     | HCLiqTemp                                       |                                                 | TEMP                                            | Real                                            |                                                 |
| Pressure                                        | HCLiqPres                                       |                                                 | PRES                                            | Real                                            |                                                 |
| Liquid mole fraction                            | HCLiqMoleFracO fTot                             |                                                 |                                                 | Real                                            |                                                 |
| Mole flow rate                                  | HCLiqMoleRate                                   |                                                 | MRAT                                            | Real                                            |                                                 |
| Molar enthalpy                                  | HCLiqEnthalpy                                   |                                                 | ENTH                                            | Real                                            |                                                 |
| Molar Entropy                                   | HCLiqEntropy                                    |                                                 | ENTR                                            | Real                                            |                                                 |
| Molecular weight                                | HCLiqMwOfPhas e                                 |                                                 |                                                 | Real                                            |                                                 |
| Acentric factor                                 | HCLiqAccenFact or                               |                                                 |                                                 | Real                                            |                                                 |
| UOP K-value                                     | HCLiqUOPKvalu e                                 |                                                 |                                                 | Real                                            |                                                 |
| Tc                                              | HCLiqCritTemp                                   |                                                 | TABS                                            | Real                                            |                                                 |
| Pc                                              | HCLiqCritPres                                   |                                                 | PABS                                            | Real                                            |                                                 |
| Vc                                              | HCLiqCritVolume                                 |                                                 | LIQV                                            | Real                                            |                                                 |
| Cp                                              | HCLiqCP                                         |                                                 | CP                                              | Real                                            |                                                 |
| Cv                                              | HCLiqCV                                         |                                                 | CP                                              | Real                                            |                                                 |
| Cp/Cv Ratio                                     | HCLiqCPCVRatio                                  |                                                 |                                                 | Real                                            |                                                 |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name     | Index   | Units   | Type   | Description   |
|------------------------------------------|--------------------|---------|---------|--------|---------------|
| z from density                           | HCLiqCritZFactor   |         |         | Real   |               |
| Liquid density, Actual                   | HCLiqDensityAct    |         | LDEN    | Real   |               |
| Liquid density, Standard                 | HCLiqDensityStd    |         | LDEN    | Real   |               |
| Normal boiling point, molal composition  | HCLiqNBPMole       |         | TEMP    | Real   |               |
| Normal boiling point, weight composition | HCLiqNBPWt         |         | TEMP    | Real   |               |
| Normal boiling point, Volume composition | HCLiqNBPVol        |         | TEMP    | Real   |               |
| Thermal conductivity                     | HCLiqThermalCo nd  |         | COND    | Real   |               |
| Viscosity                                | HCLiqViscosity     |         | VISC    | Real   |               |
| Surface tension                          | HCLiqSurfTensio n  |         | SURF    | Real   |               |
| True Vapor Pressure                      | HCLiqTrueVapPr es  |         | PRES    | Real   |               |
| Reid Vapor Pressure (API NAPHTHA)        | HCLiqReidVapPr esN |         |         | Real   |               |
| Reid Vapor Pressure (API CRUDE)          | HCLiqReidVapPr esC |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D323-73)       | HCLiqReidVapPr es3 |         |         | Real   |               |
| Reid Vapor Pressure                      | HCLiqReidVapPr     |         |         | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                     | Attribute Name                               | Index                                        | Units                                        | Type                                         | Description                                  |
|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|
| (ASTM D323-94)                               | es4                                          |                                              |                                              |                                              |                                              |
| Reid Vapor Pressure (ASTM D4953-91)          | HCLiqReidVapPr es5                           |                                              |                                              | Real                                         |                                              |
| Reid Vapor Pressure (ASTM D5191-91)          | HCLiqReidVapPr es6                           |                                              |                                              | Real                                         |                                              |
| Reid Vapor Pressure (IDL Method)             | HCLiqReidVapPr es7                           |                                              |                                              | Real                                         |                                              |
| Flash Point                                  | HCLiqFlashPoint                              |                                              | TEMP                                         | Real                                         |                                              |
| Gross Heating Value                          | HCLiqGrossHeat Value                         |                                              | HVAL                                         | Real                                         |                                              |
| Lower Heating Value                          | HCLiqLowerHeat Value                         |                                              | HVAL                                         | Real                                         |                                              |
| Gas Wobbe Index                              | HCLiqWobbeInde x                             |                                              |                                              | Real                                         |                                              |
| Rate of flow of C2+                          | HCLiqC2Plus                                  |                                              |                                              | Real                                         | US Gallons/100 Std. FT3                      |
| Rate of flow of C3+                          | HCLiqC3Plus                                  |                                              |                                              | Real                                         | US Gallons/100 Std. FT3                      |
| pH Value                                     | HCLiqPH                                      |                                              |                                              | Real                                         |                                              |
| Ionic Strength                               | HCLiqIonicStreng th                          |                                              |                                              | Real                                         |                                              |
| Decanted Phase Properties, Class = SrDecProp | Decanted Phase Properties, Class = SrDecProp | Decanted Phase Properties, Class = SrDecProp | Decanted Phase Properties, Class = SrDecProp | Decanted Phase Properties, Class = SrDecProp | Decanted Phase Properties, Class = SrDecProp |
| Temperature                                  | DecWatTemp                                   |                                              | TEMP                                         | Real                                         |                                              |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property             | Attribute Name       | Index   | Units   | Type   | Description   |
|----------------------|----------------------|---------|---------|--------|---------------|
| Pressure             | DecWatPres           |         | PRES    | Real   |               |
| Liquid mole fraction | DecWatMoleFrac OfTot |         |         | Real   |               |
| Mole flow rate       | DecWatMoleRate       |         | MRAT    | Real   |               |
| Molar enthalpy       | DecWatEnthalpy       |         | ENTH    | Real   |               |
| Molar Entropy        | DecWatEntropy        |         | ENTR    | Real   |               |
| Molecular weight     | DecWatMwOfPh ase     |         |         | Real   |               |
| Acentric factor      | DecWatAccenFa ctor   |         |         | Real   |               |
| UOP K-Value          | DecWatUOPKval ue     |         |         | Real   |               |
| Tc                   | DecWatCritTemp       |         | TABS    | Real   |               |
| Pc                   | DecWatCritPres       |         | PABS    | Real   |               |
| Vc                   | DecWatCritVolu me    |         | LIQV    | Real   |               |
| Cp                   | DecWatCP             |         | CP      | Real   |               |
| Cv                   | DecWatCV             |         | CP      | Real   |               |
| Cp/Cv Ratio          | DecWatCPCVRat io     |         |         | Real   |               |
| z from density       | DecWatCritZFact or   |         |         | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name      | Index   | Units   | Type   | Description   |
|------------------------------------------|---------------------|---------|---------|--------|---------------|
| Liquid density, Actual                   | DecWatDensityA ct   |         | DENS    | Real   |               |
| Liquid density, Standard                 | DecWatDensitySt d   |         | DENS    | Real   |               |
| Normal boiling point, molal composition  | DecWatNBPMole       |         | TEMP    | Real   |               |
| Normal boiling point, weight composition | DecWatNBPWt         |         | TEMP    | Real   |               |
| Normal boiling point, Volume composition | DecWatNBPVol        |         | TEMP    | Real   |               |
| Thermal conductivity                     | DecWatThermal Cond  |         | COND    | Real   |               |
| Viscosity                                | DecWatViscosity     |         | VISC    | Real   |               |
| Surface tension                          | DecWatSurfTensi on  |         | SURF    | Real   |               |
| True Vapor Pressure                      | DecWatTrueVap Pres  |         | PRES    | Real   |               |
| Reid Vapor Pressure (API NAPHTHA)        | DecWatReidVap PresN |         |         | Real   |               |
| Reid Vapor Pressure (API CRUDE)          | DecWatReidVap PresC |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D323-73)       | DecWatReidVap Pres3 |         |         | Real   |               |
| Reid Vapor Pressure (ASTM D323-94)       | DecWatReidVap Pres4 |         |         | Real   |               |

## Table B.3B Stream Calculated Data

Read an attribute: StreamObject.GetAttribute(AttributeName, Index)

Write an attribute: StreamObject.PutAttribute(AttributeName, Index)

| Property                            | Attribute Name        | Index   | Units   | Type   | Description             |
|-------------------------------------|-----------------------|---------|---------|--------|-------------------------|
| Reid Vapor Pressure (ASTM D4953-91) | DecWatReidVap Pres5   |         |         | Real   |                         |
| Reid Vapor Pressure (ASTM D5191-91) | DecWatReidVap Pres6   |         |         | Real   |                         |
| Reid Vapor Pressure (IDL Method)    | DecWatReidVap Pres7   |         |         | Real   |                         |
| Flash Point                         | DecWatFlashPoi nt     |         | TEMP    | Real   |                         |
| Gross Heating Value                 | DecWatGrossHe atValue |         | HVAL    | Real   |                         |
| Lower Heating Value                 | DecWatLowerHe atValue |         | HVAL    | Real   |                         |
| Gas Wobbe Index                     | DecWatWobbeIn dex     |         |         | Real   |                         |
| Rate of flow of C2+                 | DecWatC2Plus          |         |         | Real   | US Gallons/100 Std. FT3 |
| Rate of flow of C3+                 | DecWatC3Plus          |         |         | Real   | US Gallons/100 Std. FT3 |
| pH Value                            | DecWatPH              |         |         | Real   |                         |
| Ionic Strength                      | DecWatIonicStre ngth  |         |         | Real   |                         |
