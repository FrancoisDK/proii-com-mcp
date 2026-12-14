# Appendix B: Pro II Object Reference: Blend Unit Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 251-251. Docling detected 2 table(s) in this section.

## Table B.13 Blend Unit Operation

Read an attribute: PipeObject.GetAttribute(AttributeName, Index)

Write an attribute: PipeObject.PutAttribute(value,AttributeName, Index)

| Property             | Attribute Name      | Index               | Units Type          | Description                      |
|----------------------|---------------------|---------------------|---------------------|----------------------------------|
|                      |                     |                     | ID                  |                                  |
| Products, Class=UAS  | Products, Class=UAS | Products, Class=UAS | Products, Class=UAS | Products, Class=UAS              |
| Number of products   | CurrentProducts     |                     | Int                 |                                  |
| Product StreamIDs    | ProductData         | 0                   | Strm ID             |                                  |
| Product stream phase | ProductStoreData    | 0                   | Int                 | 1-Vapor 2-Liquid 3-Solid 4-Mixed |

## Blend Unit Calculated Properties

## Combined Stream Properties (Internal), Class=Stream

| Temperature   | Temperature        | TEMP   | Real   |
|---------------|--------------------|--------|--------|
| Pressure      | Pressure           | PRES   | Real   |
| Enthalpy      | TotalMolarEnthalpy | ENTH   | Real   |
| Entropy       | TotalMolarEntropy  | ENTR   | Real   |
| Cp            | VaporMolarCp       | CP     | Real   |

All standard stream properties such as mole fractions and weight fractions of various phases are accessible via the Standard Stream Class. See Table 3-1.
