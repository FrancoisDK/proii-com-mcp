# Appendix B: Pro II Object Reference: Component Calculated Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 128-154. Docling detected 32 table(s) in this section.

## Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

| Property       | Attribute Name   | Index   | Units   | Type   | Description                                    |
|----------------|------------------|---------|---------|--------|------------------------------------------------|
| Component ID's | PolyCompData     |         |         | Int    | Polymer comps whose distribution are specified |

## Component Calculated Data

The calculated fixed property data for components are stored in the "CompCalc" class. There is only one instance of this class and its name is also "CompCalc".

This object contains vectors for each component property and Property[i] belongs to component ComponentId[i].

## Calculated data, Class = CompCalc

| - Component ID   | ComponentId   | 0 to N- 1   | Comp ID Vector   | Component ID (Name)                                                                              |
|------------------|---------------|-------------|------------------|--------------------------------------------------------------------------------------------------|
| - Component type | ComponentType |             | InT Vector       | 1 - Library, 2 - Non- Library, 3 - Petroleum, 4 - Assay pseudocomponent, 5 - Syncomp, 6 - Synliq |
| - Phase          | Phase         |             | InT Vector       | 1 - Vapor, 2 - Liquid, 3 - Solid                                                                 |
| - Print number   | PrintNumber   |             | InT Vector       | Component numbers displayed are in internal order that is based on component phase information   |

Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

- CAS

number

- Library

number ChemAbsNum InT

LibraryNumber Vector

InT

Vector Chemical abstract

number

Component library

number

## Temperature independent component properties, Class = CompCalc

| - Molecular weight                      | MolWeight    |      | Real Vector   | Molecular Weight         |
|-----------------------------------------|--------------|------|---------------|--------------------------|
| - Specific gravity                      | SpecGravity  |      | Real Vector   | Specific Gravity         |
| - Normal boiling point                  | NormBoilPt   | TEMP | Real Vector   | Normal boiling point     |
| - Normal melting point                  | NormMeltPt   | TEMP | Real Vector   | Normal melting point     |
| - Acentric factor                       | AcenFactor   |      | Real Vector   | Accentric factor         |
| - Critical temperature (Tc)             | CritTemp     | TEMP | Real Vector   | Critical temperature     |
| - Critical pressure (Pc)                | CritPress    | PRES | Real Vector   | Critical pressure        |
| - Critical volume (Vc)                  | CritVol      | LIQV | Real Vector   | Critical volume          |
| - Critical compressibilit y factor (Zc) | CritCompress |      | Real Vector   | Critical compressibility |

Table B.1 Component Data

Read an attribute: ComponentObject.GetAttribute(AttributeName, Index)

Write an attribute: ComponentObject.PutAttribute(AttributeName, Index)

| Property                                     | Attribute Name   | Index   | Units   | Type        | Description                                      |
|----------------------------------------------|------------------|---------|---------|-------------|--------------------------------------------------|
| - Watson K factor                            | WatsonK          |         |         | Real Vector | Watson K                                         |
| - Liquid molar volume                        | LiqMolVol        |         | LIQV    | Real Vector | Liquid molar volume                              |
| - Heat of fusion at normal melting point     | HeatFusionAtNMP  |         | ENTH    | Real Vector | Heat of fusion at the normal melting point       |
| - Heat of vaporization at norm boiling point | HeatVapAtNBP     |         | ENTH    | Real Vector | Heat of vaporization at the normal boiling point |
| - Reference phase                            | FreeEnFoPhase    |         |         | InT         | 1 - Vapor, 2 - Liquid, 3 - Solid                 |
| - Standard heat of formation                 | StdHeatForm      |         | ENTH    | Real Vector | Standard heat of formation                       |
| - Standard free energy of formation          | StdFreeEnForm    |         | ENTH    | Real Vector | Standard free energy of formation                |
| - Solubility parameter                       | SolParam         |         |         | Real Vector | SolParam                                         |
| - Racket                                     | RackettParam     |         |         | Real Vector | Rackett parameter                                |
| - Carbon number                              | CarbonNum        |         |         | Real Vector | Carbon number                                    |
| - Hydrogen defiency number               | HydrogenDef       |         |         | Real Vector | Hydrogen defiency number               |
| - Dipole moment                          | DipoleMoment      |         | DIPO    | Real Vector | Dipole moment                          |
| - Radius of gyration                     | RadGyration       |         | FLEN    | Real Vector | Radius of gyration                     |
| - Heat of combustion                     | HeatCombus        |         | ENTH    | Real Vector | Heat of combustion                     |
| - Triple point pressure                  | TripPtPress       |         | PRES    | Real Vector | Triple point pressure                  |
| - Triple point temperature               | TripPtTemp        |         | TEMP    | Real Vector | Triple point temperature               |
| - Gross heating value                    | GrossHeatValue    |         | HVAL    | Real Vector | Gross heating value                    |
| - Lower heating value                    | LowerHeatValue    |         | HVAL    | Real Vector | Lower heating value                    |
| - Vapor entropy departure at NBP         | VapEntropyDepNB P |         | ENTR    | Real Vector | Vapor entropy departure at NBP         |
| - Library entropy of vaporization at NBP | LibEntrVapNBP     |         | ENTR    | Real Vector | Library entropy of vaporization at NBP |
| - Liquid entropy change from NBP to NMP   | LibLiqEntrNbpNmp |         | ENTR    | Real Vector | Liquid entropy change from NBP to NMP   |
| - Vapor enthalpy departure at NBP         | VaporEnthDepNBP  |         | ENTH    | Real Vector | Vapor enthalpy departure at NBP         |
| - Library enthalpy of vaporization at NBP | LibEnthVapNBP    |         | ENTH    | Real Vector | Library enthalpy of vaporization at NBP |
| - Liquid enthalpy change from NBP to NMP  | LibLiqEnthNbpNmp |         | ENTH    | Real Vector | Liquid enthalpy change from NBP to NMP  |
| - van der Waals area                      | VDWaalsArea      |         |         | Real Vector | van der Waals area                      |
| - van der Waals volume                    | VDWaalsVol       |         |         | Real Vector | van der Waals volume                    |
| - ETA parameter (Truncated Virial EOS)    | EtaParam         |         |         | Real Vector | Eta parameter                           |
| - WT parameter (Solubility equation)      | WTParam          |         |         | Real Vector | WT parameter (Solubility equation)      |
| - PAVA parameter (Solubility equation) | PAVAParam        |         |         | Real Vector | PAVA parameter |
| - SRK M factor for phase envelope      | SrkMFactor       |         |         | Real Vector | SRK M factor   |
| - PR M factor for phase envelope       | PrMFactor        |         |         | Real Vector | PR M factor    |

## Table B.2 Thermo Data

Read an attribute: ThermoObject.GetAttribute(AttributeName, Index)

Write an attribute: ThermoObject.PutAttribute(AttributeName, Index)

| Property                                           | Attribute Name                                     | Index                                              | Units                                              | Type                                               | Description                                        |
|----------------------------------------------------|----------------------------------------------------|----------------------------------------------------|----------------------------------------------------|----------------------------------------------------|----------------------------------------------------|
| User Accessible Input Variables, Class = ThermoSet | User Accessible Input Variables, Class = ThermoSet | User Accessible Input Variables, Class = ThermoSet | User Accessible Input Variables, Class = ThermoSet | User Accessible Input Variables, Class = ThermoSet | User Accessible Input Variables, Class = ThermoSet |
| Thermodynamic system selected                      | SystemFlagInpt                                     |                                                    |                                                    | InT                                                | See Table 1                                        |
| VLLE set flag                                      | VLLEFlagInpt                                       |                                                    |                                                    | InT                                                | 0 - Not a VLLE set, 1 - VLLE set                   |

## Default Methods

| - K-Value (VLE)           | KvalVLEDflt          | InT   | Default VLE method                        |
|---------------------------|----------------------|-------|-------------------------------------------|
| - K-Value (LLE)           | KvalLLEDflt          | InT   | Default LLE method                        |
| - K-Value (SLE)           | KvalSLEDflt          | InT   | Default SLE method                        |
| - Henry's law coefficient | HenryDflt            | InT   | Default Henry's law coefficient method    |
| - Liquid enthalpy         | LiquidEnthalpyDfl t  | InT   | Default liquid enthalpy method            |
| - Vapor enthalpy          | VaporEnthalpyDfl t   | InT   | Default vapor enthalpy method             |
| - Liquid density          | LiquidDensityDflt    | InT   | Default liquid density method             |
| - Vapor density           | VaporDensityDflt     | InT   | Default vapor density method              |
| - Vapor fugacity (PHI)    | VaporPhiDflt         | InT   | Default vapor fugacity coefficient method |
| - Liquid entropy          | LiquidEntropyDflt    | InT   | Default liquid entropy method             |
| - Vapor entropy           | VaporEntropyDflt     | InT   | Default vapor entropy method              |
| - Liquid viscosity        | LiquidViscosityDfl t | InT   | Default liquid viscosity method           |
| - Vapor viscosity         | VaporViscosityDfl t  | InT   | Default vapor viscosity method            |
| - Liquid conductivity     | LiquidConducDflt     | InT   | Default liquid conductivity method        |

| - Vapor conductivity      | VaporConducDflt         | InT                     | Default vapor conductivity method                       |
|---------------------------|-------------------------|-------------------------|---------------------------------------------------------|
| - Surface tension         | SurfaceTnsionDfl t      | InT                     | Default surface tension method                          |
| - Liquid diffusivity      | LiquidDiffusDflt        | InT                     | Default liquid diffusivity method                       |
| User-overridden Methods   | User-overridden Methods | User-overridden Methods | User-overridden Methods                                 |
| - K-Value (VLE)           | KvalVLEOvride           | InT                     | User override to default VLE method                     |
| - K-Value (LLE)           | KvalLLEOvride           | InT                     | User override to default LLE method                     |
| - K-Value (SLE)           | KvalSLEOvride           | InT                     | User override to default SLE method                     |
| - Henry's law coefficient | HenryOvride             | InT                     | User override to default Henry's law coefficient method |
| - Liquid enthalpy         | LiquidEnthalpyOvri de   | InT                     | User override to default liquid enthalpy method         |
| - Vapor enthalpy          | VaporEnthalpyOvri de    | InT                     | User override to default vapor enthalpy method          |
| - Liquid density          | LiquidDensityOvrid e    | InT                     | User override to default liquid density method          |
| - Vapor density           | VaporDensityOvrid e     | InT                     | User override to default vapor density method           |

| - Vapor fugacity (PHI)   | VaporPhiOvride         | InT                    | User override to default vapor fugacity coefficient method   |
|--------------------------|------------------------|------------------------|--------------------------------------------------------------|
| - Liquid entropy         | LiquidEntropyOvrid e   | InT                    | User override to default liquid entropy method               |
| - Vapor entropy          | VaporEntropyOvrid e    | InT                    | User override to default vapor entropy method                |
| - Liquid viscosity       | LiquidViscOvride       | InT                    | User override to default liquid viscosity method             |
| - Vapor viscosity        | VaporViscOvride        | InT                    | User override to default vapor viscosity method              |
| - Liquid conductivity    | LiquidConducOvrid e    | InT                    | User override to default liquid conductivity method          |
| - Vapor conductivity     | VaporConducOvrid e     | InT                    | User override to default vapor conductivity method           |
| - Surface tension        | SurfaceTnsionOvri de   | InT                    | User override to default surface tension method              |
| - Liquid diffusivity     | LiquidDiffusOvride     | InT                    | User override to default liquid diffusivity method           |
| Water Handling Options   | Water Handling Options | Water Handling Options | Water Handling Options                                       |

| - water decant option     | DecantOverrideInpt   | InT   | 0 - Allow method determine if water will be decanted 1 - Turn off water decant unconditionally 2 - Turn on water decant unconditionally   |
|---------------------------|----------------------|-------|-------------------------------------------------------------------------------------------------------------------------------------------|
| - solubility option       | HCSolubOptionInpt    | InT   | 0/1 - use default method 2 - use kerosene data 3 - use eos method                                                                         |
| - water properties option | WaterPropsInpt       | InT   | 0 - Compute sat. water props 1 - Compute actual props using steam tables                                                                  |

Binary InTeraction Parameters : Use the appropriate class names (refer Table 2) to access the parameter data for the desired property

## BWRS

Data applicable for K-Value (VLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes

| - Number of pairs   | BWRSCount    | InT            | BWRS count   |
|---------------------|--------------|----------------|--------------|
| - Component i       | BWRSKijComp1 | Comp ID Vector | BWRS i's     |
| - Component j       | BWRSKijComp2 | Comp ID Vector | BWRS j's     |
| - kij               | BWRSKij      | Real Vector    | Kij          |

## Associating Hexamer Equation of State

| Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes - - Number of pairs   | Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes - HEXCount         | Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes - InT              | Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes - HEX count. The following vectors are sized to this count   |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| - Component i                                                                                                                                                                 | HEXKijComp1                                                                                                                                                                | Comp ID Vector                                                                                                                                                             | HEX i's                                                                                                                                                                                                              |
| - Component j                                                                                                                                                                 | HEXKijComp2                                                                                                                                                                | Comp ID Vector                                                                                                                                                             | HEX j's                                                                                                                                                                                                              |
| - kija                                                                                                                                                                        | HEXKijA                                                                                                                                                                    | Real Vector                                                                                                                                                                | Kija                                                                                                                                                                                                                 |
| - kjia                                                                                                                                                                        | HEXKjiA                                                                                                                                                                    | Real Vector                                                                                                                                                                | Kjia                                                                                                                                                                                                                 |
| - kijb                                                                                                                                                                        | HEXKijB                                                                                                                                                                    | Real Vector                                                                                                                                                                | Kijb                                                                                                                                                                                                                 |
| - kjib                                                                                                                                                                        | HEXKjiB                                                                                                                                                                    | Real Vector                                                                                                                                                                | Kjib                                                                                                                                                                                                                 |
| - kijc                                                                                                                                                                        | HEXKijC                                                                                                                                                                    | Real Vector                                                                                                                                                                | Kijc                                                                                                                                                                                                                 |
| - kjic                                                                                                                                                                        | HEXKjiC                                                                                                                                                                    | Real Vector                                                                                                                                                                | Kjic                                                                                                                                                                                                                 |
| - cij                                                                                                                                                                         | HEXCij                                                                                                                                                                     | Real Vector                                                                                                                                                                | Cij                                                                                                                                                                                                                  |
| - cji                                                                                                                                                                         | HEXCji                                                                                                                                                                     | Real Vector                                                                                                                                                                | Cji                                                                                                                                                                                                                  |
| - Unit of measure                                                                                                                                                             | HEXKijUnit                                                                                                                                                                 | InT Vector                                                                                                                                                                 | 1 - Kelvin, 2 - Rankine                                                                                                                                                                                              |
| Lee-Kesler-Plocker Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes    | Lee-Kesler-Plocker Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes | Lee-Kesler-Plocker Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes | Lee-Kesler-Plocker Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes                                           |
| - Number of pairs                                                                                                                                                             | LKPCount                                                                                                                                                                   | InT                                                                                                                                                                        | LKP count . This sizes the following vectors.                                                                                                                                                                        |
| - Component i                                                                                                                                                                 | LKPKijComp1                                                                                                                                                                | Comp ID Vector                                                                                                                                                             | LKP i's                                                                                                                                                                                                              |

| - Component j                                                     | LKPKijComp2                                                       | Comp ID Vector                                                    | LKP j's                                                            |
|-------------------------------------------------------------------|-------------------------------------------------------------------|-------------------------------------------------------------------|--------------------------------------------------------------------|
| - kij                                                             | LKPKij                                                            | Real Vector                                                       | Kij                                                                |
| Redlich-Kister, Gamma Heat of Mixing                              | Redlich-Kister, Gamma Heat of Mixing                              | Redlich-Kister, Gamma Heat of Mixing                              | Redlich-Kister, Gamma Heat of Mixing                               |
| Data applicable only for Liquid enthalpy class, Class = ThermoSet | Data applicable only for Liquid enthalpy class, Class = ThermoSet | Data applicable only for Liquid enthalpy class, Class = ThermoSet | Data applicable only for Liquid enthalpy class, Class = ThermoSet  |
| - Heat of mixing method applied to the liquid enthalpy method     | ExcessEnthInpt                                                    | InT                                                               | Excess enthalpy flag 419 - Redlich-Kister 1 420 - Redlich-Kister 2 |
| Data applicable only for Liquid enthalpy class, Class = ThHLiqIn  | Data applicable only for Liquid enthalpy class, Class = ThHLiqIn  | Data applicable only for Liquid enthalpy class, Class = ThHLiqIn  | Data applicable only for Liquid enthalpy class, Class = ThHLiqIn   |
| - Number of component pairs                                       | Rk1orRk2Count                                                     | InT                                                               | The following vectors are sized to this count                      |
| - Component I                                                     | RKisComp1                                                         | Comp ID Vector                                                    | RK1 or RK2 i's                                                     |
| - Component j                                                     | RKisComp2                                                         | Comp ID Vector                                                    | RK1 or RK2 j's                                                     |
| - aij                                                             | RKisAij                                                           | Real Vector                                                       | Aij                                                                |
| - bij                                                             | RKisBij                                                           | Real Vector                                                       | Bij                                                                |
| - cij                                                             | RKisCij                                                           | Real Vector                                                       | Cij                                                                |
| - dij                                                             | RKisDij                                                           | Real Vector                                                       | Dij                                                                |
| - eij                                                             | RKisEij                                                           | Real Vector                                                       | Eij                                                                |
| - fij                                                             | RKisFij                                                           | Real Vector                                                       | Fij                                                                |
| - gij                                                             | RKisGij                                                           | Real Vector                                                       | Gij                                                                |
| - hij                                                             | RKisHij                                                           | Real Vector                                                       | Hij                                                                |

| - Unit of measure                                                                                                                                       | RKisUnit                                                                                                                                                | InT Vector                                                                                                                                              | RK1 or RK2 UOM                                                                                                                                          | RK1 or RK2 UOM                                                                                                                                          |
|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| SRK, PR, SRKKD                                                                                                                                          | SRK, PR, SRKKD                                                                                                                                          | SRK, PR, SRKKD                                                                                                                                          | SRK, PR, SRKKD                                                                                                                                          | SRK, PR, SRKKD                                                                                                                                          |
| Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes | Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes | Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes | Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes | Data applicable for K-Value (VLE), K-Value (LLE), Liquid enthalpy, Vapor enthalpy, Liquid density, Vapor density, Liquid entropy, Vapor entropy classes |
| - Number of binary pairs                                                                                                                                | KijTCount                                                                                                                                               | InT                                                                                                                                                     | Kij(T) count                                                                                                                                            | Kij(T) count                                                                                                                                            |
| - Component i                                                                                                                                           | KijTComp1                                                                                                                                               | Comp ID. Vector                                                                                                                                         | Kij(T) i's                                                                                                                                              | Kij(T) i's                                                                                                                                              |
| - Component j                                                                                                                                           | KijTComp2                                                                                                                                               | Comp ID. Vector                                                                                                                                         | Kij(T) j's                                                                                                                                              | Kij(T) j's                                                                                                                                              |
| - kija                                                                                                                                                  | KijA                                                                                                                                                    | Real Vector                                                                                                                                             | Kija                                                                                                                                                    | Kija                                                                                                                                                    |
| - kijb                                                                                                                                                  | KijB                                                                                                                                                    | Real Vector                                                                                                                                             | Kijb                                                                                                                                                    | Kijb                                                                                                                                                    |
| - kijc                                                                                                                                                  | KijC                                                                                                                                                    | Real Vector                                                                                                                                             | Kijc                                                                                                                                                    | Kijc                                                                                                                                                    |
| - Unit of measure                                                                                                                                       | KijTUnit                                                                                                                                                | InT Vector                                                                                                                                              | 1 - Kelvin, 2 - Rankine                                                                                                                                 | 1 - Kelvin, 2 - Rankine                                                                                                                                 |
| SRKP, PRP                                                                                                                                               | SRKP, PRP                                                                                                                                               | SRKP, PRP                                                                                                                                               | SRKP, PRP                                                                                                                                               | SRKP, PRP                                                                                                                                               |
| - Number of binary pairs                                                                                                                                | KijTCount                                                                                                                                               | InT                                                                                                                                                     | InT                                                                                                                                                     | Kij(T) count                                                                                                                                            |
| - Component i                                                                                                                                           | KijTComp1                                                                                                                                               | Comp ID. Vector                                                                                                                                         | Comp ID. Vector                                                                                                                                         | Kij(T) i's                                                                                                                                              |
| - Component j                                                                                                                                           | KijTComp2                                                                                                                                               | Comp ID. Vector                                                                                                                                         | Comp ID. Vector                                                                                                                                         | Kij(T) j's                                                                                                                                              |
| - kija                                                                                                                                                  | KijA                                                                                                                                                    | Real Vector                                                                                                                                             | Real Vector                                                                                                                                             | Kija                                                                                                                                                    |
| - kjia                                                                                                                                                  | KjiA                                                                                                                                                    | Real Vector                                                                                                                                             | Real Vector                                                                                                                                             | Kjia                                                                                                                                                    |
| - kijb                                                                                                                                                  | KijB                                                                                                                                                    | Real Vector                                                                                                                                             | Real Vector                                                                                                                                             | Kijb                                                                                                                                                    |

| - kjib                        | KjiB                          | Real Vector                   | Kjib                          |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| - kijc                        | KijC                          | Real Vector                   | Kijc                          |
| - kjic                        | KjiC                          | Real Vector                   | Kjic                          |
| - Unit of measure             | KijTUnit                      | InT Vector                    | 1 - Kelvin, 2 - Rankine       |
| SRKM, PRM, SRKS, SRKH and PRH | SRKM, PRM, SRKS, SRKH and PRH | SRKM, PRM, SRKS, SRKH and PRH | SRKM, PRM, SRKS, SRKH and PRH |
| - Number of binary pairs      | KijTCount                     | InT                           | Kij(T) count                  |
| - Component I                 | KijTComp1                     | Comp ID. Vector               | Kij(T) i's                    |
| - Component j                 | KijTComp2                     | Comp ID. Vector               | Kij(T) j's                    |
| - kija (Aij for SRKH and PRH) | KijA                          | Real Vector                   | kija                          |
| - kjia (Bij for SRKH and PRH) | KjiA                          | Real Vector                   | Kjia                          |
| - kijb (Cij for SRKH and PRH) | KijB                          | Real Vector                   | Kijb                          |
| - kjib (Aji for SRKH and PRH) | KjiB                          | Real Vector                   | Kjib                          |
| - kijc (Bji for SRKH and PRH) | KijC                          | Real Vector                   | Kijc                          |
| - kjic (Cji for SRKH and PRH) | KjiC                          | Real Vector                   | Kjic                          |
| - cij (αij for SRKH and PRH)  | Cij                           | Real Vector                   |                               |
| - cji ( βij for SRKH and PRH) | Cji                           | Real Vector                   |                               |

| - Unit of measure                                                | KijTUnit                                                         | InT Vector                                                       | 1 - Kelvin, 2 - Rankine                                          |
|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|
| NRTL Liquid Activity Method                                      | NRTL Liquid Activity Method                                      | NRTL Liquid Activity Method                                      | NRTL Liquid Activity Method                                      |
| Data applicable for K-Value (VLE) and K-Value (LLE) classes only | Data applicable for K-Value (VLE) and K-Value (LLE) classes only | Data applicable for K-Value (VLE) and K-Value (LLE) classes only | Data applicable for K-Value (VLE) and K-Value (LLE) classes only |
| NRTL3                                                            | NRTL3                                                            | NRTL3                                                            | NRTL3                                                            |
| - Number of component pairs                                      | NRTL3Count                                                       | InT                                                              | NRTL3 count                                                      |
| - Component i                                                    | NRTL3Comp1                                                       | Comp ID. Vector                                                  | NRTL3 i's                                                        |
| - Component j                                                    | NRTL3Comp2                                                       | Comp ID. Vector                                                  | NRTL3 j's                                                        |
| - bij                                                            | NRTL3Bij                                                         | Real Vector                                                      | Bij                                                              |
| - bji                                                            | NRTL3Bji                                                         | Real Vector                                                      | Bji                                                              |
| - αji                                                            | NRTL3ALPHAij                                                     | Real Vector                                                      | Alphaij                                                          |
| - Unit of measure                                                | NRTL3Unit                                                        | InT Vector                                                       | 1 - Kelvin, 2 - KiloCalories/Kilo Mole, 3 - KiloJoules/ KiloMole |
| NRTL5                                                            | NRTL5                                                            | NRTL5                                                            | NRTL5                                                            |
| - Number of component pairs                                      | NRTL5Count                                                       | InT                                                              | NRTL5 count                                                      |
| - Component i                                                    | NRTL5Comp1                                                       | Comp ID. Vector                                                  | NRTL5 i's                                                        |

| - Component j               | NRTL5Comp2   | Comp ID. Vector   | NRTL5 j's                                              |
|-----------------------------|--------------|-------------------|--------------------------------------------------------|
| - aij                       | NRTL5Aij     | Real Vector       | Aij                                                    |
| - bij                       | NRTL5Bij     | Real Vector       | Bij                                                    |
| - aji                       | NRTL5Aji     | Real Vector       | Aji                                                    |
| - bji                       | NRTL5Bji     | Real Vector       | Bji                                                    |
| - αij                       | NRTL5ALPHAij | Real Vector       | Alphaij                                                |
| - Unit of measure           | NRTL5Unit    | InT Vector        | 1 - Kelvin, 2 - KiloCalories, 3 - KiloJoules/ KiloMole |
| NRTL6                       | NRTL6        | NRTL6             | NRTL6                                                  |
| - Number of component pairs | NRTL6Count   | InT               | NRTL6 count                                            |
| - Component i               | NRTL6Comp1   | Comp ID. Vector   | NRTL6 i's                                              |
| - Component j               | NRTL6Comp2   | Comp ID. Vector   | NRTL6 j's                                              |
| - aij                       | NRTL6Aij     | Real Vector       | Aij                                                    |
| - bij                       | NRTL6Bij     | Real Vector       | Bij                                                    |
| - aji                       | NRTL6Aji     | Real Vector       | Aji                                                    |
| - bji                       | NRTL6Bji     | Real Vector       | Bji                                                    |
| - α'ij                      | NRTL6ALPHAc  | Real Vector       | Alphac                                                 |
| - β'ij                      | NRTL6ALPHAt  | Real Vector       | Alphat                                                 |

| - Unit of measure           | NRTL6Unit    | InT Vector 1 -   | InT Vector 1 -   | Kelvin, 2 - KiloCalories/Kilo Mole, 3 - KiloJoules/ KiloMole   |
|-----------------------------|--------------|------------------|------------------|----------------------------------------------------------------|
| NRTL8                       | NRTL8        | NRTL8            | NRTL8            | NRTL8                                                          |
| - Number of component pairs | NRTL8Count   | InT              | NRTL8 count      | NRTL8 count                                                    |
| - Component i               | NRTL8Comp1   | Comp ID. Vector  | NRTL8 i's        | NRTL8 i's                                                      |
| - Component j               | NRTL8Comp2   | Comp ID. Vector  |                  | NRTL8 j's                                                      |
| - aij                       | NRTL8Aij     | Real Vector      |                  | Aij                                                            |
| - bij                       | NRTL8Bij     | Real Vector      |                  | Bij                                                            |
| - cij                       | NRTL8Cij     | Real Vector      |                  | Cij                                                            |
| - aji                       | NRTL8Aji     | Real Vector      |                  | Aji                                                            |
| - bji                       | NRTL8Bji     | Real Vector      |                  | Bji                                                            |
| - cji                       | NRTL8Cji     | Real Vector      |                  | Cji                                                            |
| - α'ij                      | NRTL8ALPHAij | Real Vector      | Alphaij          | Alphaij                                                        |
| - β'ij                      | NRTL8Betaij  | Real Vector      |                  | Betaij                                                         |
| - Unit of measure           | NRTL8Unit    | InT Vector       |                  | 1 - Kelvin, - KiloCalories/KiloMo le,                          |
| NRTL10                      | NRTL10       | NRTL10           | NRTL10           | NRTL10                                                         |
| - Number of component pairs | NRTL10Count  | InT              |                  | - KiloJoules NRTL10Count                                       |

| - Component i               | NRTL10Comp1   | Comp ID. Vector   | NRTL10 i's   |
|-----------------------------|---------------|-------------------|--------------|
| - Component j               | NRTL10Comp2   | Comp ID. Vector   | NRTL10 j's   |
| - aij                       | NRTL10Aij     | Real Vector       | Aij          |
| - bij                       | NRTL10Bij     | Real Vector       | Bij          |
| - dij                       | NRTL10Dij     | Real Vector       | Dij          |
| - eij                       | NRTL10Eij     | Real Vector       | Eij          |
| - aji                       | NRTL10Aji     | Real Vector       | Aji          |
| - bji                       | NRTL10Bji     | Real Vector       | Bji          |
| - dji                       | NRTL10Dji     | Real Vector       | Dji          |
| - eji                       | NRTL10Eji     | Real Vector       | Eji          |
| -α'ij                       | NRTL10ALPHAij | Real Vector       | Alphaij      |
| - β'ij                      | NRTL10Betaij  | Real Vector       | Betaij       |
| NRTL14                      | NRTL14        | NRTL14            | NRTL14       |
| - Number of component pairs |               | InT               | NRTL14Count  |
| - Component i               | NRTL14Comp1   | Comp ID. Vector   | NRTL14 i's   |
| - Component j               | NRTL14Comp2   | Comp ID. Vector   | NRTL14 j's   |
| - aij                       | NRTL14Aij     | Real Vector       | Aij          |
| - bij                       | NRTL14Bij     | Real Vector       | Bij          |
| - cij                       | NRTL14Cij     | Real Vector       | Cij          |

| - dij   | NRTL14Dij     | Real Vector   | Dij     |
|---------|---------------|---------------|---------|
| - eij   | NRTL14Eij     | Real Vector   | Eij     |
| - fij   | NRTL14Fij     | Real Vector   | Fij     |
| - aji   | NRTL14Aji     | Real Vector   | Aji     |
| - bji   | NRTL14Bji     | Real Vector   | Bji     |
| - cji   | NRTL14Cji     | Real Vector   | Cji     |
| - dji   | NRTL14Dji     | Real Vector   | Dji     |
| - eji   | NRTL14Eji     | Real Vector   | Eji     |
| - fji   | NRTL14Fji     | Real Vector   | Fji     |
| - α'ij  | NRTL14ALPHAij | Real Vector   | Alphaij |
| - β'ij  | NRTL14Betaij  | Real Vector   | Betaij  |

## UNIQUAC

Data applicable for K-Value (VLE) and K-Value (LLE) classes only

## UNIQUAC (2 parameter)

- Number of

component pairs

- Component i UNIQUAC2Comp1

UNIQUAC2Count InT

UNIQUAC2 count

Comp ID.

- Component j UNIQUAC2Comp2

Vector

Comp ID.

Vector i's

j's

- aij UNIQUAC2Aij Real Vector Aij

- aji UNIQUAC2Aji Real Vector Aji

| - Unit of measure           | UNIQUAC2Unit          |                       | InT Vector            | 1 - Kelvin, 2 - KiloCalories/KiloMole, 3 - KiloJoules/ KiloMole   |
|-----------------------------|-----------------------|-----------------------|-----------------------|-------------------------------------------------------------------|
| UNIQUAC (4 parameter)       | UNIQUAC (4 parameter) | UNIQUAC (4 parameter) | UNIQUAC (4 parameter) | UNIQUAC (4 parameter)                                             |
| - Number of component pairs | UNIQUAC4Count         |                       | InT                   | UNIQUAC4 count                                                    |
| - Component i               | UNIQUAC4Comp1         |                       | Comp ID. Vector       | i's                                                               |
| - Component j               | UNIQUAC4Comp2         |                       | Comp ID. Vector       | j's                                                               |
| - aij                       | UNIQUAC4Aij           |                       | Real Vector           | Aij                                                               |
| - aji                       | UNIQUAC4Aji           |                       | Real Vector           | Aji                                                               |
| - bij                       | UNIQUAC4Bij           |                       | Real Vector           | Bij                                                               |
| - bji                       | UNIQUAC4Bji           |                       | Real Vector           | Bji                                                               |
| - Unit of measure           | UNIQUAC4Unit          |                       | InT Vector            | 1 - Kelvin, 2 - KiloCalories/KiloMole, 3 - KiloJoules/ KiloMole   |
| Azeotrope Data              | Azeotrope Data        | Azeotrope Data        | Azeotrope Data        | Azeotrope Data                                                    |
| - Number of component pairs | AzeoCount             |                       | InT                   | Count                                                             |
| - Component i               | AzeoComp1             |                       | Comp ID. Vector       | i's                                                               |
| - Component j               | AzeoComp2             |                       | Comp ID. Vector       | j's                                                               |
| - Pressure                  | AzeoPress             | PRES                  | Real Vector           | Azeotrope Pressure                                                |

| - Pressure unit of measure      | AzeoPunit                       | PRES                            | UOM                             | Pressure units                  |
|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|
| - Temperature                   | AzeoTemp                        | TEMP                            | Real Vector                     | Azeotrope Temperature           |
| - Temperature unit of measure   | AzeoTunit                       | TEMP                            | UOM                             | Temperature units               |
| - xi                            | AzeoConc                        |                                 | Real Vector                     | Concentration at azeotrope      |
| - Basis                         | AzeoBasis                       |                                 | InT                             | Wt or Molar                     |
| Mutual Solubility Data          | Mutual Solubility Data          | Mutual Solubility Data          | Mutual Solubility Data          | Mutual Solubility Data          |
| - Number of component pairs     | MutuCount                       |                                 | InT                             | Count                           |
| - Component i                   | MutuComp1                       |                                 | Comp ID. Vector                 | i's                             |
| - Component j                   | MutuComp2                       |                                 | Comp ID. Vector                 | j's                             |
| - Temperature                   | MutuTemp                        | TEMP                            | Real Vector                     | Temperature                     |
| - Temperature unit of measure   | MutuTunit                       | TEMP                            | UOM                             | Temperature units               |
| - x'i                           | MutuConcComp1                   |                                 | Real Vector                     | Solubility of Comp 1 in Comp 2  |
| - x''j                          | MutuConcComp2                   |                                 | Real Vector                     | Solubility of Comp 2 in Comp 1  |
| - Basis                         | MutuBasis                       |                                 | InT                             | Wt or molar                     |
| Infinite Dilution Activity Data | Infinite Dilution Activity Data | Infinite Dilution Activity Data | Infinite Dilution Activity Data | Infinite Dilution Activity Data |
| - Number of component pairs     | InfiniCount                     |                                 | InT                             | Count                           |

| - Component i                                | InfiniComp1                                  |                                              | Comp ID. Vector                              | i's                                                    |
|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|--------------------------------------------------------|
| - Component j                                | InfiniComp2                                  |                                              | Comp ID. Vector                              | j's                                                    |
| - Temperature                                | InfiniTemp                                   | TEMP                                         | Real Vector                                  | Temperature                                            |
| - Temperature unit of measure                | InfiniTunit                                  | TEMP                                         | UOM                                          | Temperature units                                      |
| - γ∞i                                        | InfiniGamma1                                 |                                              | Real Vector                                  | GAMMA1 at infinite dilution in Comp 2                  |
| - γ∞j                                        | InfiniGamma2                                 |                                              | Real Vector                                  | GAMMA2 at infinite dilution in Comp 1                  |
| Wilson                                       | Wilson                                       | Wilson                                       | Wilson                                       | Wilson                                                 |
| Data applicable for K-Value (VLE) class only | Data applicable for K-Value (VLE) class only | Data applicable for K-Value (VLE) class only | Data applicable for K-Value (VLE) class only | Data applicable for K-Value (VLE) class only           |
| - Number of component pairs                  | WilsonCount                                  |                                              | InT                                          | Count                                                  |
| - Component i                                | WilsonComp1                                  |                                              | Comp ID. Vector                              | i's                                                    |
| - Component j                                | WilsonComp2                                  |                                              | Comp ID. Vector                              | j's                                                    |
| - aij                                        | WilsonAij                                    |                                              | Real Vector                                  | Aij                                                    |
| - aji                                        | WilsonAji                                    |                                              | Real Vector                                  | Aji                                                    |
| - Unit of measure Data applicable            | WilsonUnit K-Value (VLE)                     | K-Value (LLE)                                | InT Vector classes only                      | 1 - Kelvin, 2 - KCals/KMol, 3 - Kjoules/KMol, 4 - None |
| Van Laar                                     | Van Laar                                     | Van Laar                                     | Van Laar                                     | Van Laar                                               |

| - Number of component pairs                                      | VanlaarCount                                                     | InT                                                              | Count                                                            |
|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|
| - Component i                                                    | VanlaarComp1                                                     | Comp ID. Vector                                                  | i's                                                              |
| - Component j                                                    | VanlaarComp2                                                     | Comp ID. Vector                                                  | j's                                                              |
| - aij                                                            | VanLaarAij                                                       | Real Vector                                                      | Aij                                                              |
| - aji                                                            | VanLaarAji                                                       | Real Vector                                                      | Aji                                                              |
| Margules                                                         | Margules                                                         | Margules                                                         | Margules                                                         |
| Data applicable for K-Value (VLE) and K-Value (LLE) classes only | Data applicable for K-Value (VLE) and K-Value (LLE) classes only | Data applicable for K-Value (VLE) and K-Value (LLE) classes only | Data applicable for K-Value (VLE) and K-Value (LLE) classes only |
| - Number of component pairs                                      | MargulesCount                                                    | InT                                                              | Count                                                            |
| - Component i                                                    | MargulesComp1                                                    | Comp ID. Vector                                                  | i's                                                              |
| - Component j                                                    | MargulesComp2                                                    | Comp ID. Vector                                                  | j's                                                              |
| - aij                                                            | MargulesAij                                                      | Real Vector                                                      | Aij                                                              |
| - aji                                                            | MargulesAji                                                      | Real Vector                                                      | Aji                                                              |
| - dij                                                            | MargulesDij                                                      | Real Vector                                                      | Dij                                                              |

| Table B.2.1: Internal Numbers for Thermodynamic Methods - Thermodynamic Method   | Table B.2.1: Internal Numbers for Thermodynamic Methods - Keyword Abbreviation   |   Table B.2.1: Internal Numbers for Thermodynamic Methods - InTernal ID |
|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Ideal                                                                            | IDEAL                                                                            |                                                                       1 |

| Thermodynamic Method                                  | Keyword Abbreviation   | InTernal ID   |
|-------------------------------------------------------|------------------------|---------------|
| Table B.2.1: Internal Numbers for Soave-Redlich-Kwong | Thermodynamic SRK      | Methods 101   |
| Peng-Robinson                                         | PR                     | 102           |
| Grayson-Streed                                        | GS                     | 103           |
| Chao-Seader                                           | CS                     | 104           |
| Braun K10                                             | BK10                   | 105           |
| Kabadi-Danner modifications to SRK                    | SRKKD                  | 108           |
| Huron-Vidal modifications to SRK                      | SRKH                   | 109           |
| Benedict-Webb-Rubin-Starling                          | BWRS                   | 110           |
| Panagiotopoulos-Reid modifications to SRK             | SRKP                   | 111           |
| Huron-Vidal modifications to PR                       | PRH                    | 112           |
| UNIWAALS                                              | UNIWAAL                | 113           |
| Panagiotopoulos-Reid modifications to PR              | PRP                    | 114           |
| Hayden-O'Connell vapor fugacity                       | HOCV                   | 115           |
| Modified Panagiotopoulos-Reid mods to SRK             | SRKM                   | 116           |
| Modified Panagiotopoulos-Reid mods to PR              | PRM                    | 117           |
| Grayson-Streed-Erbar                                  | GSE                    | 118           |
| Chao-Seader-Erbar                                     | CSE                    | 119           |
| Modifications to Grayson-Streed & Chao-Seader         | IGS                    | 120           |
| SimSci modifications to SRK                           | SRKS                   | 121           |
| Associating Hexamer equation of state          | HEXAMER                |           122 |
| Idimer vapor fugacity                          | IDIMER                 |           123 |
| TACITE                                         | TACITE                 |           124 |
| SAFT                                           | SAFT                   |           125 |
| Predictive Peng-Robinson 78                    | PPR78                  |           130 |
| Predictive Peng-Robinson                       | PPR78                  |           130 |
| Predictive Soave-Redlich-Kwong                 | PSRK                   |           131 |
| Lee-Kesler-Plocker                             | LKP                    |           204 |
| Truncated Virial Vapor Fugacity                | TVIRIAL                |           210 |
| "Non-Random Two Liquid" liquid activity method | NRTL                   |           401 |
| UNIQUAC                                        | UNIQUAC                |           403 |
| Wilson                                         | WILSON                 |           404 |
| UNIFAC                                         | UNIFAC                 |           405 |
| Regular Solution                               | REGULAR                |           406 |
| Flory-Huggins                                  | FLORY                  |           407 |
| Advanced-Lattice Model                         | ALM                    |           409 |
| Van Laar                                       | VANLAAR                |           410 |
| Margules                 | MARGULES               |           411 |
| UNIFAC Modification UFT1 | UNIFT1                 |           412 |
| UNIFAC Modification UFT2 | UNIFT2                 |           413 |
| UNIFAC Modification UFT3 | UNIFT3                 |           414 |
| UNIFAC Modification UNFV | UNFV                   |           415 |
| Alcohol package          | ALCO                   |           501 |
| Glycol package           | GLYC                   |           502 |
| Sour Water package       | SOUR                   |           503 |
| GPA Sour Water package   | GPSWATER               |           510 |
| Amine package            | AMINE                  |           511 |
| Van't Hoff Solubility    | VANTHOFF               |           802 |

| Table B.2.2 Class Names : Property specific data are stored in their own objects.   | Table B.2.2 Class Names : Property specific data are stored in their own objects.   |
|-------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| The following is the list of property and their class names.                        | The following is the list of property and their class names.                        |
| Property                                                                            | Class Name                                                                          |
| - K-Value (VLE)                                                                     | ThKvalVLEIn                                                                         |
| - K-Value (LLE)                                                                     | ThKvalLLEIn                                                                         |

| - K-Value (SLE)           | ThKvalSLEIn   |
|---------------------------|---------------|
| - Henry's law coefficient | ThHenryIn     |
| - Liquid enthalpy         | ThHLiqIn      |
| - Vapor enthalpy          | ThHVapIn      |
| - Liquid density          | ThDLiqIn      |
| - Vapor density           | ThDVapIn      |
| - Vapor fugacity (PHI)    | ThFugCVapIn   |
| - Liquid entropy          | ThSLiqIn      |
| - Vapor entropy           | ThSVapIn      |
| - Liquid viscosity        | ThVLiqIn      |
| - Vapor viscosity         | ThVVapIn      |
| - Liquid conductivity     | ThCLiqIn      |
| - Vapor conductivity      | ThCVapIn      |
| - Surface tension         | ThSurTenIn    |
| - Liquid diffusivity      | ThDiffLiqIn   |
