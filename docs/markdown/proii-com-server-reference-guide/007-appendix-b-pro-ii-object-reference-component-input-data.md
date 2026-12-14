# Appendix B: Pro II Object Reference: Component Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 95-127. Docling detected 36 table(s) in this section.

## Appendix B: Pro II Object Reference

## Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)


## Component Input Data

Input data for each component is stored in its own object of class "CompIn"

For example, properties for component a named "H20" are stored in the "CompIn" class object called "H2O".

Temperature independent properties, Class = CompIn

| - Component type   | ComponentTypeIn   |      | InT Vector   | 1 - Library, 2 - Non-Library, 3 - Petroleum, 4 - Assay pseudocomponent, 5 - Syncomp, 6 - Synliq   |
|--------------------|-------------------|------|--------------|---------------------------------------------------------------------------------------------------|
| - Component name   | ComponentNameIn   |      | Char vector  | Component name                                                                                    |
| - Component ID     | ComponentLibIdIn  |      | InT Vector   | Library components - input Library name                                                           |
| - Molecular weight | MolWeightIn       |      | Real         | Input Molecular weight                                                                            |
| - Specific gravity | SpecGravityIn     |      | Real         | Input 60 F specific gravity (liquid)                                                              |
| - NBP              | NormBoilPtIn      | TEMP | Real         | Input Normal boiling                                                                              |

Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name   | Index   | Units   | Type   | Description                      |
|------------------------------------------|------------------|---------|---------|--------|----------------------------------|
|                                          |                  |         |         |        | point                            |
| - Melt point                             | NormMeltPtIn     |         | TEMP    | Real   | Input Normal melting point       |
| - Critical temperature (Tc)              | CritTempIn       |         | TEMP    | Real   | Input Critical temperature       |
| - Critical pressure (Pc)                 | CritPressIn      |         | PRES    | Real   | Input Critical pressure          |
| - Critical volume (Vc)                   | CritVolIn        |         |         | Real   | Input Critical volume, M3/KG-MOL |
| - Critical compresssibil ity factor (Zc) | CritCompressIn   |         |         | Real   | Input Critical compressibility   |
| - Acentric factor                        | AcenFactorIn     |         |         | Real   | Input Acentric factor            |
| - Watson K                               | WatsonKIn        |         |         |        | Input Watson K (uop K)           |
| - Racket parameter                       | RackettParamIn   |         |         | Real   | Input Rackett parameter          |
| - Dipole moment                          | DipoleMomentIn   |         | DIPO    | Real   | Input Dipole moment              |
| - Radius of gyration                     | RadGyrationIn    |         | FLEN    | Real   | Input Radius of gyration         |
| - Solubility parameter                   | SolParamIn       |         |         | Real   | Input Solubility parameter       |
| - Liquid molar volume        | LiqMolVolIn        |         | LIQV    | Real   | Input Liquid molar volume                      |
| - Liquid molar volume basis  | LiqMolVolBasisIn   |         |         | Real   | Input liquid mol. volume basis (1: M , 2: W)   |
| - Heat of combustion         | HeatCombusIn       |         | ENTH    | Real   | Input Heat of combustion,                      |
| - Heat of Combusion basis    | HCombBasisIn       |         |         | Real   | Input heat of combustion basis (1: M , 2: W)   |
| - Heat of vaporization       | HeatVapAtNBPIn     |         | ENTH    | Real   | Input Heat of vaporization at NBP              |
| - Heat of vaporization basis | HVapBasisIn        |         |         | Real   | Input heat of vaporization basis (1: M , 2: W) |
| - Heat of fusion             | HeatFusionAtNMPI n |         | ENTH    | Real   | Input Heat of fusion at NMP                    |
| - Heat of fusion basis       | HFusionBasisIn     |         |         | Real   | Input heat of fusion basis (1: M , 2: W)       |
| - Triple point temperature   | TripPtTempIn       |         | TEMP    | Real   | Input Triple point temperature                 |
| - Triple point pressure      | TripPtPressIn      |         | PRES    | Real   | Input Triple point pressure                    |
| - Gross heating value        | GrossHeatValueIn   |         | ENTH    | Real   | Input Gross heating value                      |
| - Gross heating value basis             | GHVBasisIn          |         |         | Real   | Input GHV basis (1: M , 2: W)                       |
| - Lower heating value                   | LowerHeatValueIn    |         | ENTH    | Real   | Input Lower heating value                           |
| - Lower heating value basis             | LHVBasisIn          |         |         | Real   | Input LHV basis (1: M , 2: W)                       |
| - Carbon number                         | CarbonNumIn         |         |         | Real   | Input Carbon number                                 |
| - Hydrogen defiency number              | HydrogenDefIn       |         |         | Real   | Input Hydrogen deficiency                           |
| - Vapor entropy departure at NBP        | VapEntropyDepNB PIn |         | ENTR    | Real   | Input Vapor entropy departure at NBP                |
| - Vaporization etnropy change at NBP    | LibEntrVapNBPIn     |         | ENTR    | Real   | Input Library entropy of vaporiaztion at NBP        |
| - Liquid entropy change from NBP to NMP | LibLiqEntrNbpNmp In |         | ENTR    | Real   | Input Library liquid entropy change from NBP to NMP |
| - Vapor enthalpy departure at           | VaporEnthDepNB PIn  |         | ENTH    | Real   | Input Vapor enthalpy departure at                   |
| NBP                                      |                     |         |         |             | NBP                                                  |
| - Vapor enthalpy change at NBP           | LibEnthVapNBPIn     |         | ENTH    | Real        | Input Library enthalpy of vaporization at NBP        |
| - Liquid enthalpy change from NBP to NMP | LibLiqEnthNbpNm pIn |         | ENTH    | Real        | Input Library liquid enthalpy change from NBP to NMP |
| - WT parameter (Solubility equation)     | WTParamIn           |         |         | Real scalar | Input WT parameter (solubility equation)             |
| - PAVA parameter (Solubility equation)   | PAVAParamIn         |         |         | Real scalar | Input PAVA parameter                                 |
| - SRK M factor for phase envelope        | SrkMFactorIn        |         |         | Real scalar | Input SRK M factor                                   |
| - PR M factor for phase envelope         | PrMFactorIn         |         |         | Real scalar | Input PR M factor                                    |
| -PR- Peneloux                            | PRPenelouxIn        |         | LIQV    | Real        | PR Peneloux property                                 |
| - SRK- Peneloux                          | SRKPenelouxIn       |         | LIQV    | Real        | SRK Peneloux property                                |

## Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

| Property                                          | Attribute Name                                    | Index                                             | Units                                             | Type                                              | Description                                                                                                                       |
|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| -Parachor                                         | ParachorIn                                        |                                                   | LIQV                                              | Real                                              | Parachor property                                                                                                                 |
| Heats of Formation                                | Heats of Formation                                | Heats of Formation                                | Heats of Formation                                | Heats of Formation                                | Heats of Formation                                                                                                                |
| - Reference phase                                 | FreeEnFoPhaseIn                                   |                                                   |                                                   | InT                                               | 1 - Vapor, 2 - Liquid, 3 - Solid                                                                                                  |
| - Heat of formation                               | StdHeatFormIn                                     |                                                   | ENTH                                              | Real                                              | Input Standard heat of formation (298 K)                                                                                          |
| - Gibbs free energy of formation                  | StdFreeEnFormIn                                   |                                                   | ENTH                                              | Real                                              | Input Std. free energy of formation (298 K)                                                                                       |
| Refinery inspection property, Class = CompSPGen   | Refinery inspection property, Class = CompSPGen   | Refinery inspection property, Class = CompSPGen   | Refinery inspection property, Class = CompSPGen   | Refinery inspection property, Class = CompSPGen   | Refinery inspection property, Class = CompSPGen                                                                                   |
| - Number of properties                            | PropCount                                         |                                                   |                                                   | InT                                               | Property object count                                                                                                             |
| - Property type                                   | PropNames                                         |                                                   |                                                   | Char Vector                                       | Contains the names of the refinery inspection property objects. The data for each property is stored in their individual objects. |
| Refinery inspection property, Class = CompSPGenIn | Refinery inspection property, Class = CompSPGenIn | Refinery inspection property, Class = CompSPGenIn | Refinery inspection property, Class = CompSPGenIn | Refinery inspection property, Class = CompSPGenIn | Refinery inspection property, Class = CompSPGenIn                                                                                 |
| - Mixing basis                                    | MixingBasis                                       |                                                   |                                                   | InT                                               | 1- Mole, 2 - Weight, 3 - Liquid volume                                                                                            |
| - Fraction qualifier                              | FractionType                                      |                                                   |                                                   | InT                                               | 10=Fraction, 11=Percent, 12=PPM, else none                                                                                        |
| - Gamma                                 | Gamma               |                     |                     | Real                | Property Gamma value                                                                                                                |
| - Reference index                       | RefIndex            |                     |                     | Real                | Property Reference Index                                                                                                            |
| - Reference value                       | RefValue            |                     |                     | Real                | Property Reference Value                                                                                                            |
| - Number of data items                  | NumDataItems        |                     |                     | InT                 | Number of Input data/Index items                                                                                                    |
| - Component index                       | ComponentNumber s   |                     |                     | Comp. ID Vector     | Component numbers for data or index                                                                                                 |
| - Data / Index flag                     | DataIndexFlag       |                     |                     | InT Vector          | 1 - Data, 2 - Index. This flag indicates the value type (data or index) in the corresponding index of the InputDataIndex attribute. |
| - Data value / Index value              | InputDataIndex      |                     |                     | Real Vector         | Input Data/Index values                                                                                                             |
| Kinematic Viscosity                     | Kinematic Viscosity | Kinematic Viscosity | Kinematic Viscosity | Kinematic Viscosity | Kinematic Viscosity                                                                                                                 |
| - Number of data items at temperature1  | NumDataItems        |                     |                     | InT                 | Number of Input data/Index items                                                                                                    |
| - Number of data items at temperature 2 | NumKv2Items         |                     |                     | InT                 | Number of KVis temp2 items                                                                                                          |

## Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

| Property                                             | Attribute Name                                       | Index                                                | Units                                                | Type                                                 | Description                                                                                                                        |
|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| - Temperature 1                                      | KvisTemp1                                            |                                                      | TEMP                                                 | Real Vector                                          | Note: The temperature vectors are sized to number of data items. All the indices have the same value.                              |
| - Temperature 2                                      | Kvis2Temp2                                           |                                                      | TEMP                                                 | Real Vector                                          | Temperature 2 values                                                                                                               |
| - Value at temp 1                                    | InputDataIndex                                       |                                                      | VISC                                                 | Real Vector                                          | KVIS Input Data/Index values                                                                                                       |
| - Value at temperature 2                             | Kvis2Data                                            |                                                      | VISC                                                 | Real Vector                                          | KVIS Second temp data                                                                                                              |
| User-defined Special Properties, Class = CompSPUsr   | User-defined Special Properties, Class = CompSPUsr   | User-defined Special Properties, Class = CompSPUsr   | User-defined Special Properties, Class = CompSPUsr   | User-defined Special Properties, Class = CompSPUsr   | User-defined Special Properties, Class = CompSPUsr                                                                                 |
| - Number of properties                               | PropCount                                            |                                                      |                                                      | InT                                                  | Property object count                                                                                                              |
| - Property types                                     | PropNames                                            |                                                      |                                                      | Char Vector                                          | Contains the names of the user-defined special property objects. The data for each property is stored in their individual objects. |
| User-defined Special Properties, Class = CompSPUsrIn | User-defined Special Properties, Class = CompSPUsrIn | User-defined Special Properties, Class = CompSPUsrIn | User-defined Special Properties, Class = CompSPUsrIn | User-defined Special Properties, Class = CompSPUsrIn | User-defined Special Properties, Class = CompSPUsrIn                                                                               |
| - Gamma                                              | Gamma                                                |                                                      |                                                      | Real                                                 | Property Gamma value                                                                                                               |

## Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

| Property                                         | Attribute Name                                   | Index                                            | Units                                            | Type                                             | Description                                                                                                                                                  |
|--------------------------------------------------|--------------------------------------------------|--------------------------------------------------|--------------------------------------------------|--------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| - Reference index                                | RefIndex                                         |                                                  |                                                  | Real                                             | Property REF Index value                                                                                                                                     |
| - Reference value                                | RefValue                                         |                                                  |                                                  | Real                                             | Property REF value                                                                                                                                           |
| - Component index                                | ComponentNumber s                                |                                                  |                                                  | Comp ID. Vector                                  | Component numbers for data or index                                                                                                                          |
| - Data / Index flag                              | DataIndexFlag                                    |                                                  |                                                  | InT Vector                                       | 1 - Data, 2 - Index. This flag indicates the value type (data or index) in the corresponding index of the InputDataIndex attribute.                          |
| - Data / Index values                            | InputDataIndex                                   |                                                  |                                                  | Real Vector                                      | Input Data/Index values                                                                                                                                      |
| Temperature Dependent Properties, Class = CompIn | Temperature Dependent Properties, Class = CompIn | Temperature Dependent Properties, Class = CompIn | Temperature Dependent Properties, Class = CompIn | Temperature Dependent Properties, Class = CompIn | Temperature Dependent Properties, Class = CompIn                                                                                                             |
| - Data Type                                      |                                                  |                                                  |                                                  |                                                  | 0 - No data 1 - Correlation data from library, 2 - Tabular data, 3 - Correlation data from user input Each index in this vector corresponds to one property. |
| - Data Type                                      | TDPropDataFlag                                   |                                                  |                                                  | InT Vector of                                    | The Index/Property relation is:                                                                                                                              |
| (continued)                  |                  |         |         | size 15    | 1 - Vapor pressure 2 - Solid vapor pressure 3 - Latent heat 4 - Ideal gas enthalpy 5 - Sat. Liquid enthalpy 6 - Solid enthalpy 7 - Solid heat capacity 8 - Sat. Liquid density, 9 - Solid density 10 - Saturated vapor viscosity 11 - Saturated liquid viscosity 12 - Saturated vapor thermal conductivity 13 - Saturated liquid thermal conductivity 14 - Solid thermal conductivity 15 - Saturated liquid surface tension |
| - Number of properties input | NumOfCorrPropsIn |         |         | InT scalar | Number of correlated properties input                                                                                                                                                                                                                                                                                                                                                                                       |
| - Property types selected | CorrelPropertyIn |                 |                 | InT Vector      | The property numbers correspond to the Index/Property relation described for TDPropDataFlag attribute |
| Correlated Data           | Correlated Data  | Correlated Data | Correlated Data | Correlated Data | Correlated Data                                                                                       |
| - Correlation numbers     | CorrelTypeIn     |                 |                 | InT Vector      | Correlation type number                                                                               |
| - Temperature unit        | CorrelTempUOMIn  |                 | TEMP            | UOM Vector      | Correlation temperature unit                                                                          |
| - Property unit           | CorrelPropUOMIn  |                 |                 | UOM Vector      | Correlated prop unit                                                                                  |
| - Property basis          | CorrelMolBasisIn |                 |                 | InT Vector      | 1 - Mole, 2 - Weight                                                                                  |
| - Log/Ln toggle           | CorrelLogBasisIn |                 |                 | InT Vector      | 1 - Ln, 2 - Log                                                                                       |
| - Exponential factor      | CorrelExponFacIn |                 |                 | Real Vector     | For correlations numbers 3 and 4 only                                                                 |
| - Maximum temperature     | CorrelTMinIn     |                 | TEMP            | Real Vector     | Correlation minimum temperature input                                                                 |
| - Minimum temperature     | CorrelTMaxIn     |                 | TEMP            | Real Vector     | Correlation maximum temperature input                                                                 |
| - Coefficient 1           | CorrelCoeff1In   |                 |                 | Real Vector     | Correlation coefficients input                                                                        |
| - Coefficient 2         | CorrelCoeff2In       |                |                | Real Vector    | Correlation coefficients input        |
| - Coefficient 3         | CorrelCoeff3In       |                |                | Real Vector    | Correlation coefficients input        |
| - Coefficient 4         | CorrelCoeff4In       |                |                | Real Vector    | Correlation coefficients input        |
| - Coefficient 5         | CorrelCoeff5In       |                |                | Real Vector    | Correlation coefficients input        |
| - Coefficient 6         | CorrelCoeff6In       |                |                | Real Vector    | Correlation coefficients input        |
| - Coefficient 7         | CorrelCoeff7In       |                |                | Real Vector    | Correlation coefficients input        |
| - Coefficient 8         | CorrelCoeff8In       |                |                | Real Vector    | Correlation coefficients input        |
| - Coefficient 9         | CorrelCoeff9In       |                |                | Real Vector    | Correlation coefficients input        |
| - Coefficient 10        | CorrelCoeff10In      |                |                | Real Vector    | Correlation coefficients input        |
| Tabular Data            | Tabular Data         | Tabular Data   | Tabular Data   | Tabular Data   | Tabular Data                          |
| Vapor Pressure          | Vapor Pressure       | Vapor Pressure | Vapor Pressure | Vapor Pressure | Vapor Pressure                        |
| - Number of data points | VapPressTabNum PtsIn |                |                | InT            | Vapor pressure table number of points |
| - Temperature           | VPTempTableIn        |                | TEMP           | Real Vector    | Temperatures for tabular prop data    |
| s                             |                       |                      |                      |                      |                                           |
| - Vapor pressure values       | VapPressTableIn       |                      | PRES                 | Real Vector          | Tabular data for Vapor Pressure           |
| - Temperature UOM             | VapPressTabTemp UOMIn |                      | TEMP                 | UOM                  | Vapor pressure table temp unit            |
| - Vapor pressure UOM          | VapPressTabProp UOMIn |                      | PRES                 | UOM                  | Vapor pressure table prop unit            |
| - Vapor pressure basis        | VapPressTabBasisI n   |                      |                      | InT                  | 1 - Mole, 2 - Weight                      |
| Solid Vapor Pressure          | Solid Vapor Pressure  | Solid Vapor Pressure | Solid Vapor Pressure | Solid Vapor Pressure | Solid Vapor Pressure                      |
| - Number of data points       | SolVPTabNumPtsI n     |                      |                      | InT                  | Solid Vapor Press table number of points  |
| - Temperature s               | SVPTempTableIn        |                      | TEMP                 | Real Vector          | Solids Temperatures for tabular prop data |
| - Solid vapor pressure values | SolVapPressTableI n   |                      | PRES                 | Real Vector          | Tabular data for Solid Vapor Pressure     |
| - Temperature UOM             | SolVPTabTempUO MIn    |                      | TEMP                 | UOM                  | Solid Vapor Press table temp unit         |
| - Solid vapor pressure        | SolVPTabPropUO        |                      | PRES                 | UOM                  | Solid Vapor Press                         |
| UOM                          | MIn                 |                    |                    |                    | table prop unit                           |
| - Solid vapor pressure basis | SolVPTabBasisIn     |                    |                    | InT                | 1 - Mole, 2 - Weight                      |
| Latent Heat                  | Latent Heat         | Latent Heat        | Latent Heat        | Latent Heat        | Latent Heat                               |
| - Number of data points      | LatHtTabNumPtsIn    |                    |                    | InT                | Latent Heat table number of points        |
| - Temperature s              | LHTempTableIn       |                    | TEMP               | Real Vector        | Temperatures for tabular prop data        |
| - Latent heat values         | LatHtTableIn        |                    | ENTH               | Real Vector        | Tabular data for Latent Heat              |
| - Temperature UOM            | LatHtTabTempUO MIn  |                    | TEMP               | UOM                | Latent Heat table temp unit               |
| - Latent heat UOM            | LatHtTabPropUOM In  |                    | ENTH               | UOM                | Latent Heat table prop unit               |
| - Latent heat basis          | LatHtTabBasisIn     |                    |                    | InT                | 1 - Mole, 2 - Weight                      |
| Ideal Gas Enthalpy           | Ideal Gas Enthalpy  | Ideal Gas Enthalpy | Ideal Gas Enthalpy | Ideal Gas Enthalpy | Ideal Gas Enthalpy                        |
| - Number of data points      | IdGEnthTabNumPt sIn |                    |                    | InT                | Ideal Gas Enthalpy table number of points |
| - Temperature s              | IGHTempTableIn      |                    | TEMP               | Real Vector        | Temperatures for tabular prop data        |
| - Ideal gas enthalpy values | IdealGasEnthTable In      |                           | ENTH                      | Real Vector               | Tabular data for Ideal Gas Enthalpy           |
| - Temperature UOM           | IdGEnthTabTempU OMIn      |                           | TEMP                      | UOM                       | Ideal Gas Enthalpy table temp unit            |
| - Ideal gas enthalpy UOM    | IdGEnthTabPropU OMIn      |                           | ENTH                      | UOM                       | Ideal Gas Enthalpy table prop unit of measure |
| - Ideal gas enthalpy basis  | IdGEnthTabBasisIn         |                           |                           | InT                       | 1 - Mole, 2 - Weight                          |
| Saturated Liquid Enthalpy   | Saturated Liquid Enthalpy | Saturated Liquid Enthalpy | Saturated Liquid Enthalpy | Saturated Liquid Enthalpy | Saturated Liquid Enthalpy                     |
| - Number of data points     | SLiqEnthTabNumP tsIn      |                           |                           | InT                       | Sat Liquid Enthalpy table number of points    |
| - Temperature s             | SLHTempTableIn            |                           | TEMP                      | Real Vector               | Temperatures for tabular prop data            |
| - Liquid enthalpy values    | SatLiqEnthTableIn         |                           | ENTH                      | Real Vector               | Tabular data for Sat Liquid Enthalpy          |
| - Temperature UOM           | SLiqEnthTabTemp UOMIn     |                           | TEMP                      | UOM                       | Sat Liquid Enthalpy table temp unit           |
| - Liquid enthalpy UOM       | SLiqEnthTabPropU OMIn     |                           | ENTH                      | UOM                       | Sat Liquid Enthalpy table prop unit           |
| - Liquid enthalpy basis | SLiqEnthTabBasisI n  |                     |                     | InT                 | 1 - Mole, 2 - Weight                       |
| Solid Enthalpy          | Solid Enthalpy       | Solid Enthalpy      | Solid Enthalpy      | Solid Enthalpy      | Solid Enthalpy                             |
| - Number of data points | SolEnthTabNumPts In  |                     |                     | InT                 | Solid Enthalpy table number of points      |
| - Temperature s         | SHTempTableIn        |                     | TEMP                | Real Vector         | Temperatures for tabular prop data         |
| - Solid enthalpy values | SolEnthTableIn       |                     | ENTH                | Real Vector         | Tabular data for Solid Enthalpy            |
| - Temperature UOM       | SolEnthTabTempU OMIn |                     | TEMP                | UOM                 | Solid Enthalpy table temp unit             |
| - Solid enthalpy UOM    | SolEnthTabPropU OMIn |                     | ENTH                | UOM                 | Solid Enthalpy table prop unit of meas     |
| - Solid enthalpy basis  | SolEnthTabBasisIn    |                     |                     | InT                 | 1 - Mole, 2 - Weight                       |
| Solid Heat Capacity     | Solid Heat Capacity  | Solid Heat Capacity | Solid Heat Capacity | Solid Heat Capacity | Solid Heat Capacity                        |
| - Number of data points | SolHtCapTabNumP tsIn |                     |                     | InT                 | Solid Heat Capacity table number of points |
| - Temperature s              | SHCTempTableIn        |                     | TEMP                | Real Vector         | Temperatures for tabular prop data        |
| - Solid heat capacity values | SolHtCapTableIn       |                     | CP                  | Real Vector         | Tabular data for Solid Heat Capacity      |
| - Temperature UOM            | SolHtCapTabTemp UOMIn |                     | TEMP                | UOM                 | Solid Heat Capacity table temp unit       |
| - Solid heat capacity UOM    | SolHtCapTabProp UOMIn |                     | CP                  | UOM                 | Solid Heat Capacity table prop unit       |
| - Solid heat capacity basis  | SolHtCapTabBasisI n   |                     |                     | InT                 | 1 - Mole, 2 - Weight                      |
| Sat. Liquid Density          | Sat. Liquid Density   | Sat. Liquid Density | Sat. Liquid Density | Sat. Liquid Density | Sat. Liquid Density                       |
| - Number of data points      | SLiqDensTabNum PtsIn  |                     |                     | InT                 | Sat Liquid Density table number of points |
| - Temperature s              | SLDTempTableIn        |                     | TEMP                | Real Vector         | Temperatures for tabular prop data        |
| - Liquid density values      | SatLiqDensTableIn     |                     | LDEN                | Real Vector         | Tabular data for Sat Liquid Density       |
| - Temperature UOM            | SLiqDensTabTemp UOMIn |                     | TEMP                | UOM                 | Sat Liquid Density table temp unit        |
| - Liquid density UOM      | SLiqDensTabProp UOMIn     |                           | LDEN                      | UOM                       | Sat Liquid Density table prop unit         |
| - Liquid density basis    | SLiqDensTabBasisI n       |                           |                           | InT                       | 1 - Mole, 2 - Weight                       |
| Solid Density             | Solid Density             | Solid Density             | Solid Density             | Solid Density             | Solid Density                              |
| - Number of data points   | SolDensTabNumPt sIn       |                           |                           | InT                       | Solid Density table number of points       |
| - Temperature s           | SDTempTableIn             |                           | TEMP                      | Real Vector               | Temperatures for tabular prop data         |
| - Solid density values    | SolDensTableIn            |                           | DENS                      | Real Vector               | Tabular data for Solid Density             |
| - Temperature UOM         | SolDensTabTempU OMIn      |                           | TEMP                      | UOM                       | Solid Density table temp unit              |
| - Solid density UOM       | SolDensTabPropU OMIn      |                           | DENS                      | UOM                       | Solid Density table prop unit              |
| - Solid density basis     | SolDensTabBasisIn         |                           |                           | InT                       | 1 - Mole, 2 - Weight                       |
| Saturated Vapor Viscosity | Saturated Vapor Viscosity | Saturated Vapor Viscosity | Saturated Vapor Viscosity | Saturated Vapor Viscosity | Saturated Vapor Viscosity                  |
| - Number of data points   | SVapVisTabNumPt sIn       |                           |                           | InT                       | Sat Vapor Viscosity table number of points |
| - Temperature s              | SVVTempTableIn       |         | TEMP    | Real Vector | Temperatures for tabular prop data          |
| - Vapor viscosity values     | SatVapViscTableIn    |         | VISC    | Real Vector | Tabular data for Sat Vapor Viscosity        |
| - Temperature UOM            | SVapVisTabTemp UOMIn |         | TEMP    | UOM         | Sat Vapor Viscosity table temp unit         |
| - Vapor viscosity UOM        | SVapVisTabPropU OMIn |         | VISC    | UOM         | Sat Vapor Viscosity table prop unit         |
| - Vapor viscosity basis      | SVapVisTabBasisI n   |         |         | InT         | 1 - Mole, 2 - Weight                        |
| - Saturated liquid viscosity |                      |         |         |             |                                             |
| - Number of data points      | SLiqVisTabNumPts In  |         |         | InT         | Sat Liquid Viscosity table number of points |
| - Temperature s              | SLVTempTableIn       |         | TEMP    | Real Vector | Temperatures for tabular prop data          |
| - Liquid viscosity values    | SatLiqViscTableIn    |         | VISC    | Real Vector | Tabular data for Sat Liquid Viscosity       |
| - Temperature UOM                    | SLiqVisTabTempU OMIn                 |                                      | TEMP                                 | UOM                                  | Sat Liquid Viscosity table temp unit             |
| - Liquid viscosity UOM               | SLiqVisTabPropUO MIn                 |                                      | VISC                                 | UOM                                  | Sat Liquid Viscosity table prop unit             |
| - Liquid viscosity basis             | SLiqVisTabBasisIn                    |                                      |                                      | InT                                  | 1 - Mole, 2 - Weight                             |
| Saturated Vapor Thermal Conductivity | Saturated Vapor Thermal Conductivity | Saturated Vapor Thermal Conductivity | Saturated Vapor Thermal Conductivity | Saturated Vapor Thermal Conductivity | Saturated Vapor Thermal Conductivity             |
| - Number of data points              | SVapThCoTabNum PtsIn                 |                                      |                                      | InT                                  | Sat Vapor Thermal Conduct table number of points |
| - Temperature s                      | SVTCTempTableIn                      |                                      | TEMP                                 | Real Vector                          | Temperatures for tabular prop data               |
| - Vapor thermal cond. values         | SatVapThCondTabl e In                |                                      | COND                                 | Real Vector                          | Tabular data for Sat Vapor Thermal Conductivity  |
| - Temperature UOM                    | SVapThCoTabTem pUOMIn                |                                      | TEMP                                 | UOM                                  | Sat Vapor Thermal Conduct table temp unit        |
| - Vapor thermal cond. UOM            | SVapThCoTabProp UOMIn                |                                      | COND                                 | UOM                                  | Sat Vapor Thermal Conduct table prop unit        |
| - Vapor thermal cond. basis           | SVapThCoTabBasi s In                  |                                       |                                       | InT                                   | 1 - Mole, 2 - Weight                              |
| Saturated Liquid Thermal Conductivity | Saturated Liquid Thermal Conductivity | Saturated Liquid Thermal Conductivity | Saturated Liquid Thermal Conductivity | Saturated Liquid Thermal Conductivity | Saturated Liquid Thermal Conductivity             |
| - Number of data points               | SLiqThCoTabNum PtsIn                  |                                       |                                       | InT                                   | Sat Liquid Thermal Conduct table number of points |
| - Temperature s                       | SLTCTempTableIn                       |                                       | TEMP                                  | Real Vector                           | Temperatures for tabular prop data                |
| - Liquid thermal cond. values         | SatLiqThCondTabl eIn                  |                                       | COND                                  | Real Vector                           | Tabular data for Sat Liquid Thermal Conductivity  |
| - Temperature UOM                     | SLiqThCoTabTemp UOMIn                 |                                       | TEMP                                  | UOM                                   | Sat Liquid Thermal Conduct table temp unit        |
| - Liquid thermal cond. UOM            | SLiqThCoTabProp UOMIn                 |                                       | COND                                  | UOM                                   | Sat Liquid Thermal Conduct table prop unit        |
| - Liquid thermal cond. basis          | SLiqThCoTabBasis In                   |                                       |                                       | InT                                   | 1 - Mole, 2 - Weight                              |
| Solid Thermal Conductivity       | Solid Thermal Conductivity       | Solid Thermal Conductivity       | Solid Thermal Conductivity       | Solid Thermal Conductivity       | Solid Thermal Conductivity                        |
| - Number of data points          | SolThConTabNum Pt In             |                                  |                                  | InT                              | Solid Thermal Conductivity table number of points |
| - Temperature s                  | STCTempTableIn                   |                                  | TEMP                             | Real Vector                      | Temperatures for tabular prop data                |
| - Solid thermal cond. values     | SolThCondTableIn                 |                                  | COND                             | Real Vector                      | Tabular data for Solid Thermal Conductivity       |
| - Temperature UOM                | SolThConTabTemp UOMIn            |                                  | TEMP                             | UOM                              | Solid Thermal Conductivity table temp unit        |
| - Solid thermal cond. UOM        | SolThConTabProp UOMIn            |                                  | COND                             | UOM                              | Solid Thermal Conductivity table prop unit        |
| - Solid thermal cond. basis      | SolThConTabBasis In              |                                  |                                  | InT                              | 1 - Mole, 2 - Weight                              |
| Saturated Liquid Surface Tension | Saturated Liquid Surface Tension | Saturated Liquid Surface Tension | Saturated Liquid Surface Tension | Saturated Liquid Surface Tension | Saturated Liquid Surface Tension                  |
| - Number of data points          | SLiqSuTeTabNum PtsIn             |                                  |                                  | InT                              | Sat Liquid Surface Tension table number of points |
| - Temperature s                  | SLSTTempTableIn                  |                                  | TEMP                             | Real Vector                      | Temperatures for tabular prop data                |
| - Liquid surface tension values   | SatLiqSurTenTable In     |                          | SURF                     | Real Vector              | Tabular data for Sat Liquid Surface Tension |
| - Temperature UOM                 | SLiqSuTeTabTemp UOMIn    |                          | TEMP                     | UOM                      | Sat Liquid Surface Tension table temp unit  |
| - Liquid surface tension UOM      | SLiqSuTeTabProp UOMIn    |                          | SURF                     | UOM                      | Sat Liquid Surface Tension table prop unit  |
| - Liquid surface tension basis    | SLiqSuTeTabBasi sIn      |                          |                          | InT                      | 1 - Mole, 2 - Weight                        |
| Unifac Structural Groups          | Unifac Structural Groups | Unifac Structural Groups | Unifac Structural Groups | Unifac Structural Groups | Unifac Structural Groups                    |
| - Group index                     | GroupIDIn                |                          |                          | InT Vector               | UNIFAC Group ID's input                     |
| - Number of groups in component   | GroupIDCountIn           |                          |                          | InT Vector               | UNIFAC Group Count input                    |
| Unifac Parameters                 | Unifac Parameters        | Unifac Parameters        | Unifac Parameters        | Unifac Parameters        | Unifac Parameters                           |
| - van der Waals area paramter (Q) | VDWaalsAreaIn            |                          |                          | Real                     | Input Van der waals area, dimensionless     |
| - van der Waals volume parameter  | VDWaalsVolIn             |                          |                          | Real                     | Input Van der waals volume, dimensionless   |

## Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

| Property   | Attribute Name   | Index   | Units   | Type   | Description   |
|------------|------------------|---------|---------|--------|---------------|
| (R)        |                  |         |         |        |               |

## Particle Size Distribution data, Class = CompPSD

The component PSD information (ranges) are stored in the "CompPSD" class. This class contains only one object called "CompPSD".

The values supplied in the stream for a component correspond to the ranges supplied for that component in this object.

| - Number of components          | NumPSDCmps   |      | InT             | Number of components with PSD data                      |
|---------------------------------|--------------|------|-----------------|---------------------------------------------------------|
| - Component Ids                 | PSDComp      |      | Comp. ID Vector | PSD component vector                                    |
| - Beginning index of components | PSDStart     |      | InT Vector      | PSDStart[i] and PSDEnd[i] mark the beginning and ending |
| - Ending index of components    | PSDEnd       |      | InT Vector      | indices in PSDData vector for PSDComp[i]                |
| - PSD Data (range)              | PSDData      | FLEN | Real Vector     | PSD data vector                                         |
| - Number of non-zero cuts data. | NumPSDNonZ   |      | InT             | Number of non-zero cuts for general                     |

## Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)


## General Attributes data, Class = CompMisc

The names of the general attributes for components are stored in the " CompMisc" class. This class contains only one object called " CompMisc".

The values supplied in "StrmMiscIn" class objects correspond to the attribute names supplied for that component in this object.

| - Number of components          | NumGenCmps   | InT              | Number of components with general data                  |
|---------------------------------|--------------|------------------|---------------------------------------------------------|
| - Component Ids                 | GenComp      | Comp. ID Vector  | General component vector                                |
| - Beginning index of components | GenStart     | InT Vector       | GenStart[i] and GenEnd[i] mark the beginning and ending |
| - Ending index of components    | GenEnd       | InT Vector       | indices in GenData vector for GenComp[i]                |
| - General attribute names       | GenData      | Char Vector(1 2) | General data vector                                     |
| Number of non-zero cuts data    | NumGenNonZ   | InT              | Number of non-zero cuts for general                     |

## Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

## General Attributes data, Class = CompPoly

The component polymer information (ranges) is stored in the "CompPoly" class. This class contains only one object called "CompPoly".

| Individual component distribution function specification flag   | CompDistFlag   | Int              | 1 - All, 0 - individual distribution                      |
|-----------------------------------------------------------------|----------------|------------------|-----------------------------------------------------------|
| Kinetics flag                                                   | KineticsFlag   | Int              | 1=FR, 2=SG                                                |
| Component ID's                                                  | MWDComp        | Char Vector(1 2) | Component ID's                                            |
| MW attribute names.                                             | MWDData        | Double Vector    | MW data vector.                                           |
| Beginning index of polymer cuts                                 | MWDStart       | Int Vector       | MWDStart [i] and MWDEnd [i] mark the beginning and ending |
| Ending index of polymer cuts                                    | MWDEnd         | Int Vector       | indices in MWDData vector for MWDComp [i]                 |

Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

| Property               | Attribute Name   | Index   | Units   | Type   | Description                      |
|------------------------|------------------|---------|---------|--------|----------------------------------|
| Number of components   | NumMBCLCmps      |         |         | Int    | Number of components with MBCL   |
| Number non- zero cuts. | NumMBCLNonZ      |         |         | Int    | Number of non-zero cuts for MBCL |
| Number of components   | NumMCTBCmps      |         |         | Int    | Number of components with MCTB   |
| Number non- zero cuts. | NumMCTBNonZ      |         |         | Int    | Number of non-zero cuts for MCTB |
| Number of components   | NumMDSDCmps      |         |         | Int    | Number of components with MDSD   |
| Number non- zero cuts. | NumMDSDNonZ      |         |         | Int    | Number of non-zero cuts for MWD  |
| Number of components   | NumMMWDCmps      |         |         | Int    | Number of components with MMWD   |
| Number non- zero cuts. | NumMMWDNonZ      |         |         | Int    | Number of non-zero cuts for MMWD |
| Number of components   | NumMTATBCmps     |         |         | Int    | Number of components with MTATB   |
| Number non- zero cuts. | NumMTATBNonZ     |         |         | Int    | Number of non-zero cuts for MTATB |
| Number of components   | NumMTBTBCmps     |         |         | Int    | Number of components with MTBTB   |
| Number non- zero cuts. | NumMTBTBNonZ     |         |         | Int    | Number of non-zero cuts for MTBTB |
| Number of components   | NumMTTBCmps      |         |         | Int    | Number of components with MTTB    |
| Number non- zero cuts. | NumMTTBNonZ      |         |         | Int    | Number of non-zero cuts for MTTB  |
| Number of components   | NumMWDCmps       |         |         | Int    | Number of components with MWD     |
| Number non- zero cuts. | NumMWDNonZ       |         |         | Int    | Number of non-zero cuts for MDSD  |
| Number of components            | NumPCFRACCmps    |         |         | Int              | Number of components with PCFRAC                                |
| Number non- zero cuts.          | NumPCFRACNonZ    |         |         | Int              | Number of non-zero cuts for PCFRAC                              |
| Number of components            | NumPolyComp      |         |         | Int              | Number of polymer component                                     |
| Component ID's                  | PCFRACComp       |         |         | Char Vector(1 2) | Component ID's                                                  |
| MW attribute names.             | PCFRACData       |         |         | Int Vector       | PCFRAC data vector.                                             |
| Beginning index of polymer cuts | PCFRACStart      |         |         | Int Vector       | PCFRACStart [i] and PCFRACEnd [i] mark the beginning and ending |
| Ending index of polymer cuts    | PCFRACEnd        |         |         | Int Vector       | indices in PCFRACData vector for PCFRACComp [i]                 |
| Component ID's                  | MMWDData         |         |         | Char Vector(1 2) | Component ID's                                              |
| MW attribute names.             | MMWDComp         |         |         | Int Vector       | MMWDdata vector.                                            |
| Beginning index of polymer cuts | MMWDStart        |         |         | Int Vector       | MMWDStart [i] and MMWDEnd [i] mark the beginning and ending |
| Ending index of polymer cuts    | MMWDEnd          |         |         | Int Vector       | indices in MMWDData vector for MMWDComp [i]                 |
| Component ID's                  | MTATBData        |         |         | Char Vector(1 2) | Component ID's                                              |
| MW attribute names.             | MTATBComp        |         |         | Int Vector       | MTATB data vector.                                          |
| Beginning index of polymer cuts | MTATBStart       |         |         | Int Vector       | MTATBStart [i] and MTATBEnd [i] mark the beginning and      |
|                                 |                  |         |         |                  | ending                                                        |
| Ending index of polymer cuts    | MTATBEnd         |         |         | Int Vector       | indices in MTATBData vector for MTATBComp [i]                 |
| Component ID's                  | MTBTBData        |         |         | Char Vector(1 2) | Component ID's                                                |
| MW attribute names.             | MTBTBComp        |         |         | Int Vector       | MTBTB data vector.                                            |
| Beginning index of polymer cuts | MTBTBStart       |         |         | Int Vector       | MTBTBStart [i] and MTBTBEnd [i] mark the beginning and ending |
| Ending index of polymer cuts    | MTBTBEnd         |         |         | Int Vector       | indices in MTBTBData vector for MTBTBComp [i]                 |
| Component ID's                  | MCTBData         |         |         | Char Vector(1 2) | Component ID's                                                |
| MW attribute names.             | MCTBComp         |         |         | Int Vector       | MCTB data vector.                                           |
| Beginning index of polymer cuts | MCTBStart        |         |         | Int Vector       | MCTBStart [i] and MCTBEnd [i] mark the beginning and ending |
| Ending index of polymer cuts    | MCTBEnd          |         |         | Int Vector       | indices in PCFRACData vector for MCTBComp [i]               |
| Component ID's                  | MBCLData         |         |         | Char Vector(1 2) | Component ID's                                              |
| MW attribute names.             | MBCLComp         |         |         | Int Vector       | MBCL data vector.                                           |
| Beginning index of polymer cuts | MBCLStart        |         |         | Int Vector       | MBCLStart [i] and MBCLEnd [i] mark the beginning and ending |
| Ending index of polymer cuts    | MBCLEnd          |         |         | Int Vector       | indices in MBCLData vector for MBCLComp [i]                 |
| Component ID's                  | MTTBData         |         |         | Char Vector(1 2) | Component ID's                                              |
| MW attribute names.             | MTTBComp         |         |         | Int Vector       | MTTB data vector.                                           |
| Beginning index of polymer cuts | MTTBStart        |         |         | Int Vector       | MTTBStart [i] and MTTBEnd [i] mark the beginning and ending |
| Ending index of polymer cuts    | MTTBEnd          |         |         | Int Vector       | indices in MTTBData vector for MTTBComp [i]                 |
| Component ID's                  | MDSDData         |         |         | Double Vector    | Component ID's                                              |
| MW attribute names.             | MDSDComp         |         |         | Int Vector       | MDSD data vector.                                           |
| Beginning index of polymer cuts | MDSDStart        |         |         | Int Vector       | MDSDStart [i] and MDSDEnd [i] mark the beginning and ending |
| Ending index of polymer cuts    | MDSDEnd          |         |         | Int Vector       | indices in MDSDData vector for MDSDComp [i]                 |
