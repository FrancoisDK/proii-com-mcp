# Appendix B: Pro II Object Reference: Splitter Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 228-229. Docling detected 3 table(s) in this section.

## Table B.8 Mixer Unit Operation

Read an attribute: MixerObject.GetAttribute(AttributeName, Index)

Write an attribute: MixerObject.PutAttribute(AttributeName, Index)

Property Attribute Name Index Units Type Description

Mixer Input Data

| Combined Stream Properties (InTernal), Class = Stream - Temperature   | Combined Stream Properties (InTernal), Class = Stream - Temperature   | Combined Stream Properties (InTernal), Class = Stream - TEMP   | Combined Stream Properties (InTernal), Class = Stream - Real   |
|-----------------------------------------------------------------------|-----------------------------------------------------------------------|----------------------------------------------------------------|----------------------------------------------------------------|
| Pressure                                                              | Pressure                                                              | PRES                                                           | Real                                                           |
| Enthalpy                                                              | TotalMolarEnthalpy                                                    | ENTH                                                           | Real                                                           |
| Entropy                                                               | TotalMolarEntropy                                                     | ENTR                                                           | Real                                                           |
| Cp                                                                    | VaporMolarCp                                                          | CP                                                             | Real                                                           |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1

## Table B.9 Splitter Unit Operation

Read an attribute: SplitterObject.GetAttribute(AttributeName, Index)

Write an attribute: SplitterObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name            | Index               | Units               | Type                | Description         |
|------------------------------------------|---------------------------|---------------------|---------------------|---------------------|---------------------|
| Splitter Input Data                      | Splitter Input Data       | Splitter Input Data | Splitter Input Data | Splitter Input Data | Splitter Input Data |
| Splitter Documentation, Descriptive name | Class = Splitter UnitName |                     |                     | Char                | 40 char max         |

## Table B.9 Splitter Unit Operation

Read an attribute: SplitterObject.GetAttribute(AttributeName, Index)

Write an attribute: SplitterObject.PutAttribute(AttributeName, Index)

| Property                              | Attribute Name                        | Index                                 | Units                                 | Type                                  | Description                           |
|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|
| Splitter Input Data                   | Splitter Input Data                   | Splitter Input Data                   | Splitter Input Data                   | Splitter Input Data                   | Splitter Input Data                   |
| Splitter Conditions, Class = Splitter | Splitter Conditions, Class = Splitter | Splitter Conditions, Class = Splitter | Splitter Conditions, Class = Splitter | Splitter Conditions, Class = Splitter | Splitter Conditions, Class = Splitter |
| Pressure                              | PressIn                               |                                       | PRES                                  | Real                                  |                                       |
| Pressure drop                         | PressDropIn                           |                                       | PDIF                                  | Real                                  |                                       |
| Insufficient feed rate option         |                                       |                                       |                                       | Int                                   | 1-Noramlize 2-Fill                    |
| Method                                | MethodData                            | 0                                     |                                       | Meth ID                               | Use element 0                         |
| Feeds, Class = Splitter               | Feeds, Class = Splitter               | Feeds, Class = Splitter               | Feeds, Class = Splitter               | Feeds, Class = Splitter               | Feeds, Class = Splitter               |
| Number of feeds                       | CurrentFeeds                          |                                       |                                       | Int                                   |                                       |
| Feed StreamIDs                        | FeedData                              | 0 to N- 1                             |                                       | Strm ID                               | N=CurrentFeeds                        |
| Products, Class = Splitter            | Products, Class = Splitter            | Products, Class = Splitter            | Products, Class = Splitter            | Products, Class = Splitter            | Products, Class = Splitter            |
| Number of products                    | CurrentProducts                       |                                       |                                       | InT                                   |                                       |
| Product StreamIDs                     | ProductData                           | 0 to N- 1                             |                                       | Strea mID                             | N=CurrentProducts                     |
| Product stream phases                 | ProductStoreData                      | 0 to N- 1                             |                                       | InT                                   | 1-Vapor 2-Liquid 3-Solid 4-Mixed      |
