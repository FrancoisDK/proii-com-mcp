# Appendix B: Pro II Object Reference: Hcurve Calc Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 466-472. Docling detected 9 table(s) in this section.

## Table B.29B Hcurve Unit Operation

Read an attribute: HcurveCalc.GetAttribute(AttributeName, Index)

Write an attribute: HcurveCalc.PutAttribute(AttributeName, Index)

| Attribute                 | Type                      | Units                     | Description                |
|---------------------------|---------------------------|---------------------------|----------------------------|
| Class = HcurveCalc Object | Class = HcurveCalc Object | Class = HcurveCalc Object | Class = HcurveCalc Object  |
| Hcurve Calc Data          | Hcurve Calc Data          | Hcurve Calc Data          | Hcurve Calc Data           |
| Temperatures              | Floating Point Array      | None                      | Temperatures               |
| Pressures                 | Floating Point Array      | None                      | Pressures                  |
| EnthalpyTotal             | Floating Point Array      | None                      | Total enthalpy             |
| EnthalpyWater             | Floating Point Array      | None                      | Decant enthalpy            |
| FractionWater             | Floating Point Array      | None                      | Decant fraction            |
| Compressibility           | Floating Point Array      | None                      | Compressibility (z) factor |
| FractionDry               | Floating Point Array      | None                      | Dry LV fraction            |
| FactionLV                 | Floating Point Array      | None                      | Vapor/liquid fraction      |
| EnthalpyLV                | Floating Point Array      | None                      | Vapor/liquid enthalpy      |

## Table B.29B Hcurve Unit Operation

Read an attribute: HcurveCalc.GetAttribute(AttributeName, Index)

Write an attribute: HcurveCalc.PutAttribute(AttributeName, Index)

| EntropyLV   | Floating Point Array   | None   | Vapor/liquid entropy                   |
|-------------|------------------------|--------|----------------------------------------|
| MWDryLV     | Floating Point Array   | None   | Dry vapor/liquid/L1 molecular weight # |
| MWWetLV     | Floating Point Array   | None   | Wet vapor/liquid/L2 molecular weight # |

## Note:

# MWDryLV is a two dimensional vector. At the first location, it stores vapor phase molecular weight and at the second location, it stores dry liquid molecular weight. However, if VLLE system exists, it stores L1 phase information at the second location.

# MWWetLV is a two dimensional vector. At the first location, it stores vapor phase molecular weight and at the second location, it stores wet liquid molecular weight. However, if VLLE system exists, it stores L2 phase information at the second location.

| SpGrDryLV      | Floating Point Array   | None   | Dry vapor/liquid specific gravity   |
|----------------|------------------------|--------|-------------------------------------|
| SpGrWetLV      | Floating Point Array   | None   | Wet vapor/liquid specific gravity   |
| DensityDryLV   | Floating Point Array   | None   | Dry vapor/liquid density            |
| DensityWetLV   | Floating Point Array   | None   | Dry vapor/liquid density            |
| SpecificHeatLV | Floating Point Array   | None   | Vapor/liquid Cp                     |

## Table B.29B Hcurve Unit Operation

Read an attribute: HcurveCalc.GetAttribute(AttributeName, Index)

Write an attribute: HcurveCalc.PutAttribute(AttributeName, Index)

| ViscosityDryLV     | Floating Point Array   | None   | Dry vapor/liquid viscosity            |
|--------------------|------------------------|--------|---------------------------------------|
| ThermCondDryLV     | Floating Point Array   | None   | Dry vapor/liquid thermal conductivity |
| ViscosityWetLV     | Floating Point Array   | None   | Wet vapor/liquid viscosity            |
| ThermCondWetLV     | Floating Point Array   | None   | Wet vapor/liquid thermal conductivity |
| CriticalTempLV     | Floating Point Array   | None   | Vapor/liquid critical temperature     |
| CriticalPresLV     | Floating Point Array   | None   | Vapor/liquid critical pressure        |
| CriticalCompressLV | Floating Point Array   | None   | Vapor/liquid critical compressibility |
| AcenFactorDryLV    | Floating Point Array   | None   | Dry vapor/liquid acentric factor      |
| AcenFactorWetLV    | Floating Point Array   | None   | Wet vapor/liquid acentric factor      |
| APIGravityLV       | Floating Point Array   | None   | Vapor/liquid API gravity              |
| UOPKLV             | Floating Point Array   | None   | Vapor/liquid UOP K                    |

## Table B.29B Hcurve Unit Operation

Read an attribute: HcurveCalc.GetAttribute(AttributeName, Index)

Write an attribute: HcurveCalc.PutAttribute(AttributeName, Index)

| AvgBoilingPtLV     | Floating Point Array   | None   | Vapor/liquid average boiling point    |
|--------------------|------------------------|--------|---------------------------------------|
| IdealGasCP         | Floating Point Array   | None   | Ideal gas Cp                          |
| SurfaceTensionDry  | Floating Point Array   | None   | Dry surface tension (of liquid)       |
| SurfaceTensionWet  | Floating Point Array   | None   | Wet surface tension (of liquid)       |
| CompositionLiquid  | Floating Point Array   | None   | Liquid composition (mole fraction, x) |
| CompositionVapor   | Floating Point Array   | None   | Vapor composition (mole fraction, y)  |
| ActivityCoeff      | Floating Point Array   | None   | Activity coefficient                  |
| VaporPressure      | Floating Point Array   | None   | Vapor pressure                        |
| FugacityVaporComp  | Floating Point Array   | None   | Pure component vapor fugacity         |
| PoyntingCorrection | Floating Point Array   | None   | Poynting correction factor            |
| FugacityCoeffVapor | Floating Point Array   | None   | Vapor fugacity coefficient            |

## Table B.29B Hcurve Unit Operation

Read an attribute: HcurveCalc.GetAttribute(AttributeName, Index)

Write an attribute: HcurveCalc.PutAttribute(AttributeName, Index)

| MWDissolvedLiquid   | Floating Point Array   | None   | Dissolved liquid molecular weight   |
|---------------------|------------------------|--------|-------------------------------------|
| DensitySolid        | Floating Point Array   | None   | Solid density                       |
| EnthalpySolid       | Floating Point Array   | None   | Solid enthalpy                      |
| SpecificHeatSolid   | Floating Point Array   | None   | Solid Cp                            |
| FractionSolid       | Floating Point Array   | None   | Solid fraction                      |
| VolFractionSolid    | Floating Point Array   | None   | Volumetric fraction of solid        |
| MWSolid             | Floating Point Array   | None   | Solid molecular weight              |
| LatentHeat          | Floating Point Array   | None   | Latent heat of vapor-liquid mixture |
| DensityL1           | Floating Point Array   | None   | L1 Phase Density                    |
| DensityL2           | Floating Point Array   | None   | L2/DECANT WATER Phase Density       |
| ViscosityL1         | Floating Point Array   | None   | L1 Phase Viscosity                  |

## Table B.29B Hcurve Unit Operation

Read an attribute: HcurveCalc.GetAttribute(AttributeName, Index)

Write an attribute: HcurveCalc.PutAttribute(AttributeName, Index)

| ViscosityL2      | Floating Point Array   | None   | L2/DECANT WATER Phase Viscosity            |
|------------------|------------------------|--------|--------------------------------------------|
| ThermoCondL1     | Floating Point Array   | None   | L1 Phase Thermal Conductivity              |
| ThermoCondL2     | Floating Point Array   | None   | L2/DECANT WATER Phase Thermal Conductivity |
| SpecificHeatL1   | Floating Point Array   | None   | L1 Phase Specific Heat                     |
| SpecificHeatL2   | Floating Point Array   | None   | L2/Decant Water Phase Specific Heat        |
| SurfaceTensionL1 | Floating Point Array   | None   | L1 Phase Surface Tension                   |
| SurfaceTensionL2 | Floating Point Array   | None   | L2/DECANT WATER Phase Surface Tension      |
| CriticalPresL1   | Floating Point Array   | None   | L1 Phase Critical Pressure                 |
| CriticalPresL2   | Floating Point Array   | None   | L2/DECANT WATER Phase Critical Pressure    |
| CriticalTempL1   | Floating Point Array   | None   | L1 Phase Critical Temperature              |
| CriticalTempL2   | Floating Point Array   | None   | L2/DECANT WATER Phase Critical Temperature |

## Table B.29B Hcurve Unit Operation

Read an attribute: HcurveCalc.GetAttribute(AttributeName, Index)

Write an attribute: HcurveCalc.PutAttribute(AttributeName, Index)


Note: For VLLE system, L2 attributes store L2 phase data and for VLWE system, L2 attributes store Decant water phase data.

## Table B.30 Specification Data (Spec Class)

Read an attribute: Value=SpecObject.GetAttribute(AttributeName, Index)

Write an attribute: SpecObject.PutAttribute(Value,AttributeName, Index)

| Property         | Attribute Name   | Index   | Units   | Type   | Description                                                                    |
|------------------|------------------|---------|---------|--------|--------------------------------------------------------------------------------|
| Original Unit ID | OriginUnitID     |         |         | UID    | Unit Name                                                                      |
| Tolerance Flag   | ToleranceFlag    |         |         | Int    | 1=absolute value, 2=relative value, 3=percent                                  |
| Operator         | OperatorCode     |         |         | Int    | 0=no operator, 1= '+' operator, 2='-' operator, 3='/' operator, 4='*' operator |
| Tolerance Type   | ToleranceType    |         |         |        | 1=pressure, 2=temperature, 3=duty, 4=miscellaneous                             |

Replace xxx with "Pri" or "Ref" for the following parameters for Primary or Reference specification.
