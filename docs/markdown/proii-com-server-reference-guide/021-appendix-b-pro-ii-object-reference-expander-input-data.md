# Appendix B: Pro II Object Reference: Expander Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 239-239. Docling detected 1 table(s) in this section.

## Table B.11A Expander Unit Operation Input Data

Read an attribute: ExpanderObject.GetAttribute(AttributeName, Index)

Write an attribute: ExpanderObject.PutAttribute(AttributeName, Index)

| Property                                 | Attribute Name                           | Index                                    | Units                                    | Type                                     | Description                              |
|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|------------------------------------------|
| Expander Input Data                      | Expander Input Data                      | Expander Input Data                      | Expander Input Data                      | Expander Input Data                      | Expander Input Data                      |
| Expander Documentation, Class = Expander | Expander Documentation, Class = Expander | Expander Documentation, Class = Expander | Expander Documentation, Class = Expander | Expander Documentation, Class = Expander | Expander Documentation, Class = Expander |
| Descriptive name                         | UnitName                                 |                                          |                                          | Char                                     | 40 char max                              |
| Expander Conditions, Class = Expander    | Expander Conditions, Class = Expander    | Expander Conditions, Class = Expander    | Expander Conditions, Class = Expander    | Expander Conditions, Class = Expander    | Expander Conditions, Class = Expander    |
| Pressure                                 | PressOutletIn                            |                                          | PRES                                     | Real                                     |                                          |
| Pressure gain                            | PressGainIn                              |                                          | PDIF                                     | Real                                     |                                          |
| Pressure ratio                           | PressRatioIn                             |                                          |                                          | Real                                     |                                          |
| Inlet pressure                           | PressInletIn                             |                                          | PRES                                     | Real                                     |                                          |
| Design pressure                          | PressDesignIn                            |                                          | PRES                                     | Real                                     |                                          |
| Work                                     | WorkIn                                   |                                          | WORK                                     | Real                                     |                                          |
| Work tolerance                           | WorkTolIn                                |                                          |                                          | Real                                     |                                          |
| Adiabatic efficiency                     | EffAdiaIn                                |                                          | FRAC                                     | Real                                     |                                          |
| Estimated outlet temperature             | TempEstIn                                |                                          | TEMP                                     | Real                                     |                                          |
| Method                                   | MethodData                               | 0                                        |                                          | Meth ID                                  | Use element 0                            |
| Feeds, Class = Expander                  | Feeds, Class = Expander                  | Feeds, Class = Expander                  | Feeds, Class = Expander                  | Feeds, Class = Expander                  | Feeds, Class = Expander                  |
| Number of feeds                          | CurrentFeeds                             |                                          |                                          | Int                                      |                                          |
| Feed StreamIDs                           | FeedData                                 | 0 to N- 1                                |                                          | Strm ID                                  | N=CurrentFeeds                           |
