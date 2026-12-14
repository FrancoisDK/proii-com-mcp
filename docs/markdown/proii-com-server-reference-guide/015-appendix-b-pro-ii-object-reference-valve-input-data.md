# Appendix B: Pro II Object Reference: Valve Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 223-224. Docling detected 3 table(s) in this section.

## Table B.7 Valve Unit Operation

Read an attribute: ValveObject.GetAttribute(AttributeName, Index)

Write an attribute: ValveObject.PutAttribute(AttributeName, Index)

| Property                           | Attribute Name                     | Index                              | Units                              | Type                               | Description                        |
|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|------------------------------------|
| Valve Input Data                   | Valve Input Data                   | Valve Input Data                   | Valve Input Data                   | Valve Input Data                   | Valve Input Data                   |
| Valve Documentation, Class = Valve | Valve Documentation, Class = Valve | Valve Documentation, Class = Valve | Valve Documentation, Class = Valve | Valve Documentation, Class = Valve | Valve Documentation, Class = Valve |
| Descriptive name                   | UnitName                           |                                    |                                    | Char                               | 40 char max                        |
| Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    |
| Pressure                           | PressIn                            |                                    | PRES                               | Real                               |                                    |
| Pressure drop                      | PressDropIn                        |                                    | PDIF                               | Real                               |                                    |
| Method                             | MethodData                         | 0                                  |                                    | Meth ID                            | Use element 0                      |
| Feeds, Class = Valve               | Feeds, Class = Valve               | Feeds, Class = Valve               | Feeds, Class = Valve               | Feeds, Class = Valve               | Feeds, Class = Valve               |
| Number of feeds                    | CurrentFeeds                       |                                    |                                    | Int                                |                                    |
| Feed StreamIDs                     | FeedData                           | 0 to N-1                           |                                    | STreamID                           | N=CurrentFeeds                     |
| Products, Class = Valve            | Products, Class = Valve            | Products, Class = Valve            | Products, Class = Valve            | Products, Class = Valve            | Products, Class = Valve            |
| Number of products                 | CurrentProducts                    |                                    |                                    | Int                                |                                    |
| Product StreamIDs                  | ProductData                        | 0 to N-1                           |                                    | STreamID                           | N=CurrentProduct s                 |
| Product stream phases              | ProductStoreData                   | 0 to N-1                           |                                    | Int                                | 1-Vapor 2-Liquid 3-Solid 4-Mixed   |
| Valve Calculated Properties        | Valve Calculated Properties        | Valve Calculated Properties        | Valve Calculated Properties        | Valve Calculated Properties        | Valve Calculated Properties        |
| Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    | Valve Conditions, Class = Valve    |


## Table B.7 Valve Unit Operation

Read an attribute: ValveObject.GetAttribute(AttributeName, Index)

Write an attribute: ValveObject.PutAttribute(AttributeName, Index)

| Property                                              | Attribute Name                                        | Index                                                 | Units                                                 | Type                                                  | Description                                           |
|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|-------------------------------------------------------|
| Valve Input Data                                      | Valve Input Data                                      | Valve Input Data                                      | Valve Input Data                                      | Valve Input Data                                      | Valve Input Data                                      |
| Pressure                                              | PressCalc                                             |                                                       | PRES                                                  | Real                                                  |                                                       |
| Pressure drop                                         | PressDropCalc                                         |                                                       | PDIF                                                  | Real                                                  |                                                       |
| Combined Streams (InTernal), Class = Valve            | Combined Streams (InTernal), Class = Valve            | Combined Streams (InTernal), Class = Valve            | Combined Streams (InTernal), Class = Valve            | Combined Streams (InTernal), Class = Valve            | Combined Streams (InTernal), Class = Valve            |
| InTernal feed StreamID                                | MergedFeed                                            | 0                                                     |                                                       | Strm ID                                               | Use element 0                                         |
| InTernal product StreamID                             | MergedProduct                                         | 0                                                     |                                                       | Strm ID                                               | Use element 0                                         |
| Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream | Combined Stream Properties (InTernal), Class = Stream |
| Temperature                                           | Temperature                                           |                                                       | TEMP                                                  | Real                                                  |                                                       |
| Pressure                                              | Pressure                                              |                                                       | PRES                                                  | Real                                                  |                                                       |
| Enthalpy                                              | TotalMolarEnthalpy                                    |                                                       | ENTH                                                  | Real                                                  |                                                       |
| Entropy                                               | TotalMolarEntropy                                     |                                                       | ENTR                                                  | Real                                                  |                                                       |
| Cp                                                    | VaporMolarCp                                          |                                                       | CP                                                    | Real                                                  |                                                       |

All standard stream properties like Mole Fractions, Weight Fractions of various phases are accessible via the standard Stream Class. See Table: 3-1
