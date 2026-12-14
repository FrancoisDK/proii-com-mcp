# Appendix B: Pro II Object Reference: Pump Input Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 220-220. Docling detected 1 table(s) in this section.

## Table B.6 Pump Unit Operation

Read an attribute: PumpObject.GetAttribute(AttributeName, Index)

Write an attribute: PumpObject.PutAttribute(AttributeName, Index)

| Property                         | Attribute Name                   | Index                            | Units                            | Type                             | Description                      |
|----------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|----------------------------------|
| Pump Input Data                  | Pump Input Data                  | Pump Input Data                  | Pump Input Data                  | Pump Input Data                  | Pump Input Data                  |
| Pump Documentation, Class = Pump | Pump Documentation, Class = Pump | Pump Documentation, Class = Pump | Pump Documentation, Class = Pump | Pump Documentation, Class = Pump | Pump Documentation, Class = Pump |
| Descriptive name                 | UnitName                         |                                  |                                  | Char                             | 40 char max                      |
| Pump Conditions, Class = Pump    | Pump Conditions, Class = Pump    | Pump Conditions, Class = Pump    | Pump Conditions, Class = Pump    | Pump Conditions, Class = Pump    | Pump Conditions, Class = Pump    |
| Pressure                         | PressIn                          |                                  | PRES                             | Real                             |                                  |
| Pressure gain                    | PressGainIn                      |                                  | PDIF                             | Real                             |                                  |
| Pressure ratio                   | PressRatioIn                     |                                  |                                  | Real                             | P(out)/P(in) in abs units        |
| Efficiency                       | EffIn                            |                                  | FRAC                             | Real                             | Pump efficiency in %.            |
| Method                           | MethodData                       | 0                                |                                  | Meth ID                          | Use element 0                    |
| Feeds, Class = Pump              | Feeds, Class = Pump              | Feeds, Class = Pump              | Feeds, Class = Pump              | Feeds, Class = Pump              | Feeds, Class = Pump              |
| Number of feeds                  | CurrentFeeds                     |                                  |                                  | Int                              |                                  |
| Feed StreamIDs                   | FeedData                         | 0 to N- 1                        |                                  | Strm ID                          | N=CurrentFeeds                   |
