# Appendix B: Pro II Object Reference: Mixer Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 225-226. Docling detected 3 table(s) in this section.

## Table B.8 Mixer Unit Operation

Read an attribute: MixerObject.GetAttribute(AttributeName, Index)

Write an attribute: MixerObject.PutAttribute(AttributeName, Index)

| Property                           | Attribute Name                     | Index                              | Units                              | Type                               | Description                        |
|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|
| Mixer Input Data                   | Mixer Input Data                   | Mixer Input Data                   | Mixer Input Data                   | Mixer Input Data                   | Mixer Input Data                   |
| Mixer Documentation, Class = Mixer | Mixer Documentation, Class = Mixer | Mixer Documentation, Class = Mixer | Mixer Documentation, Class = Mixer | Mixer Documentation, Class = Mixer | Mixer Documentation, Class = Mixer |
| Descriptive name                   | UnitName                           |                                    |                                    | Char                               | 40 char max                        |
| Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    |
| Pressure                           | PressIn                            |                                    | PRES                               | Real                               |                                    |
| Pressure drop                      | PressDropIn                        |                                    | PDIF                               | Real                               |                                    |
| Method                             | MethodData                         | 0                                  |                                    | Meth ID                            | Use element 0                      |
| Feeds, Class = Mixer               | Feeds, Class = Mixer               | Feeds, Class = Mixer               | Feeds, Class = Mixer               | Feeds, Class = Mixer               | Feeds, Class = Mixer               |
| Number of feeds                    | CurrentFeeds                       |                                    |                                    | Int                                |                                    |
| Feed StreamIDs                     | FeedData                           | 0 to N-1                           |                                    | Strm ID                            | N=CurrentFeeds                     |
| Products, Class = Mixer            | Products, Class = Mixer            | Products, Class = Mixer            | Products, Class = Mixer            | Products, Class = Mixer            | Products, Class = Mixer            |
| Number of products                 | CurrentProducts                    |                                    |                                    | Int                                |                                    |
| Product StreamIDs                  | ProductData                        | 0 to N-1                           |                                    | Strm ID                            | N=CurrentProducts                  |
| Product stream phases              | ProductStoreData                   | 0 to N-1                           |                                    | Int                                | 1-Vapor 2-Liquid 3-Solid 4-Mixed   |
| Mixer Calculated Properties        | Mixer Calculated Properties        | Mixer Calculated Properties        | Mixer Calculated Properties        | Mixer Calculated Properties        | Mixer Calculated Properties        |
| Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    | Mixer Conditions, Class = Mixer    |
| Temperature                        | TempCalc                           |                                    | TEMP                               | Real                               |                                    |

## Table B.8 Mixer Unit Operation

Read an attribute: MixerObject.GetAttribute(AttributeName, Index)

Write an attribute: MixerObject.PutAttribute(AttributeName, Index)

| Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                           |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| Mixer Input Data                                      | Mixer Input Data                                      | Mixer Input Data                                      | Mixer Input Data                                      | Mixer Input Data                                      | Mixer Input Data                                      |
| Pressure                                              | PressCalc                                             |                                                       | PRES                                                  | Real                                                  |                                                       |
| Pressure drop                                         | PressDropCalc                                         |                                                       | PDIF                                                  | Real                                                  |                                                       |
| Combined Streams (InTernal), Class = Mixer            | Combined Streams (InTernal), Class = Mixer            | Combined Streams (InTernal), Class = Mixer            | Combined Streams (InTernal), Class = Mixer            | Combined Streams (InTernal), Class = Mixer            | Combined Streams (InTernal), Class = Mixer            |
| InTernal feed StreamID                                | MergedFeed                                            | 0                                                     |                                                       | Strm ID                                               | Use element 0                                         |
| InTernal product StreamID                             | MergedProduct                                         | 0                                                     |                                                       | Strm ID                                               | Use element 0                                         |
| Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream |
| Temperature                                           | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |
| Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                       |
| Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                       |
| Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                       |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table Table: 3-1

| Specifications, Class = Splitter   | Specifications, Class = Splitter   | Specifications, Class = Splitter   | Specifications, Class = Splitter   | Specifications, Class = Splitter   |
|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|
| Number of Specifications           | CurrentSpecs                       |                                    | Int                                |                                    |
| Specification object Ids           | SpecData                           | 0 to N- 1                          | Spec ID                            | N=CurrentSpecs                     |
