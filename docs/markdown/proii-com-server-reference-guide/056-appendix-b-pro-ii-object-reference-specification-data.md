# Appendix B: Pro II Object Reference: Specification Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 473-478. Docling detected 6 table(s) in this section.

## Table B.30 Specification Data (Spec Class)

Read an attribute: Value=SpecObject.GetAttribute(AttributeName, Index)

Write an attribute: SpecObject.PutAttribute(Value,AttributeName, Index)

| Property            | Attribute Name      | Index               | Units               | Type                | Description                                                                                                                                               |
|---------------------|---------------------|---------------------|---------------------|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| Class = Spec Object | Class = Spec Object | Class = Spec Object | Class = Spec Object | Class = Spec Object | Class = Spec Object                                                                                                                                       |
| Specification Data  | Specification Data  | Specification Data  | Specification Data  | Specification Data  | Specification Data                                                                                                                                        |
| Parameter Class     | xxxParameterClass   |                     |                     |                     | 0=undefined, 1=stream related, 2=total feed to unit, 3=column tray internal flow, 4=unit op, 5=unit op spec, 6=constant value, 7=thermo, 8=reacton, 9=tag |
| Stream ID           | xxxParameterClass   |                     |                     | SID                 | Stream ID                                                                                                                                                 |
| Unit ID             | xxxParameterClass   |                     |                     | UID                 | Unit ID                                                                                                                                                   |
| Reaction ID         | xxxParameterClass   |                     |                     | RXID                | Reaction ID                                                                                                                                               |
| Begin Comp ID       | xxxParameterClass   |                     |                     | COID                | 4:7 Begin Component ID                                                                                                                                    |
| End Comp ID         | xxxParameterClass   |                     |                     | COID                | 1:3 End Component ID                                                                                                                                      |
| Phase Flag          | xxxParameterClass   |                     |                     | Int                 | 0=mixed, 1=vapor, 2=total liquid, 3=m.w. solids, 4=n.m.w comp, 12=liquid 1, 22=liquid 2                                                                   |

## Table B.30 Specification Data (Spec Class)

Read an attribute: Value=SpecObject.GetAttribute(AttributeName, Index)

Write an attribute: SpecObject.PutAttribute(Value,AttributeName, Index)

| Property         | Attribute Name    | Index   | Units   | Type   | Description                                                      |
|------------------|-------------------|---------|---------|--------|------------------------------------------------------------------|
| Wet or Dry Basis | xxxParameterClass |         |         | Int    | 1=wet, 2=dry                                                     |
| Value Flag       | xxxParameterClass |         |         | Int    | 1=actual value, 2=fraction, 3=percent, 4=parts per million (ppm) |
| Basis Flag       | xxxParameterClass |         |         | Int    | 1=mol basis, 2=wt. basis, 3=liq. vol. basis, 4=gas vol. basis    |
| Dimension Unit   | xxxParameterClass |         |         | DIN    | Dimension Unit                                                   |

## Table B.30 Specification Data (Spec Class)

Read an attribute: Value=SpecObject.GetAttribute(AttributeName, Index)

Write an attribute: SpecObject.PutAttribute(Value,AttributeName, Index)

| Property          | Attribute Name    | Index   | Units   | Type   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------------------|-------------------|---------|---------|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Stream Property 1 | xxxParameterClass |         |         | Int    | 100..199=Not used, 201..299=properties which are recovered directly. 200+attribute from stream class (temp,pres,rate, enthalpy, liquid fraction, vapor fraction), 301..399=computed properties, 301=molecular weight, 302=standard specific gravity, 303=standard liquid density, 304=standard liquid API, 305=liquid molar volume, 306=GHV, 307=LHV, 308=TSS (mg/l) ENPRO, 309=oil conc. (mg/l) ENPRO, 400..499=distillation specs 400=TBP (1 atm), 401=D86, 402=TBP (10 mm), 403=D1160, 404=RVP, 405=TVP, 500..599=transport properties, 500=viscosity, 501=thermal conductivity, 502=liquid surface tension, 601..699=properties from thermo calcs, 601=kinematic viscosity, 602=cloud point, 603=pour point, 604=flash point, 605=sulfur content, 606=cetane index, others later, 695=hot volume, 701..799=miscellaneous properties, 701=grains - 7000*lbs components per 100scf, 702=moisture content - lb water/lb solid, 801..899=flash drum specs for oli electrolytes, 801=ph, 802=ppt, 803=hydrate, 804=vap, 805=aq, 806=ion |

## Table B.30 Specification Data (Spec Class)

Read an attribute: Value=SpecObject.GetAttribute(AttributeName, Index)

Write an attribute: SpecObject.PutAttribute(Value,AttributeName, Index)

| Property          | Attribute Name       | Index   | Units   | Type   | Description                                                                                                                                                                                                                                                                    |
|-------------------|----------------------|---------|---------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Stream Property 2 | xxxStreamProperty 2  |         |         | Int    | if xxxStreamProperty1 =400 to 403, xxxStreamProperty2 =000..100(percentag e point) if xxxStreamProperty1 =404: xxxStreamProperty2 =0,1 for rvp(apinaphtha), default =2 for rvp(apicrude), =3 for rvp(d323-73), =4 for rvp(d323-94), =5 for rvp(d4953-91), =6 for rvp(d5191-91) |
| Stream Property 3 | xxxStreamProperty 3  |         |         |        | 1 = volume basis (normal) / 2 = weight basis                                                                                                                                                                                                                                   |
| Stream Property 4 | xxxStreamProperty 4  |         |         |        | 1 = "at percent" (normal) / 2 = "at temperature"                                                                                                                                                                                                                               |
| Column Tray No    | xxxColumnTrayNu mber |         |         | Int    | Tray number for column tray spec                                                                                                                                                                                                                                               |

## Table B.30 Specification Data (Spec Class)

Read an attribute: Value=SpecObject.GetAttribute(AttributeName, Index)

Write an attribute: SpecObject.PutAttribute(Value,AttributeName, Index)

| Property           | Attribute Name    | Index   | Units   | Type   | Description                                            |
|--------------------|-------------------|---------|---------|--------|--------------------------------------------------------|
| Heater Name        | xxxVectorVatName  |         |         | DCC    | Column heater name (Column Spec)                       |
| Reaction ID        | xxxRxnID          |         |         | DCC    | Reaction ID for reaction SPEC system                   |
| Reaction Set ID    | xxxSetID          |         |         | DCC    | Reaction Set ID for reaction SPEC system               |
| UAUOP Parameter    | xxxUAUOPParNam e  |         |         |        | CAPE-OPEN Paramter Name                                |
| Reference Temp     | xxxRealParameter1 |         |         | Real   | For distillation specs (D86 etc): KVIS ref temperature |
| Value              | xxxValue          |         |         | Real   | Value, if supplied                                     |
| Tag Value          | xxxTagValue       |         |         | Real   | Value of tag, if supplied                              |
| Spec Value         | SpecValue         |         |         | Real   | Specified spec value                                   |
| Absolute Tolerance | AbsTol            |         |         | Real   | Absolute tolerance                                     |
| Relative Tolerance | RelTol            |         |         | Real   | Relative tolerance                                     |

## Table B.30 Specification Data (Spec Class)

Read an attribute: Value=SpecObject.GetAttribute(AttributeName, Index)

Write an attribute: SpecObject.PutAttribute(Value,AttributeName, Index)

| Property                       | Attribute Name   | Index   | Units   | Type   | Description                            |
|--------------------------------|------------------|---------|---------|--------|----------------------------------------|
| Absolute or Relative Tolerance | AbsOrRelTol      |         |         | Real   | Absolute or Relative tolerance on spec |
