# Appendix B: Pro II Object Reference: Splitter Calculated Properties

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 227-227. Docling detected 1 table(s) in this section.

## Table B.8 Mixer Unit Operation

Read an attribute: MixerObject.GetAttribute(AttributeName, Index)

Write an attribute: MixerObject.PutAttribute(AttributeName, Index)

| Property                                      | Attribute Name                                | Index                                         | Units                                         | Type                                          | Description                                   |
|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|-----------------------------------------------|
| Mixer Input Data                              | Mixer Input Data                              | Mixer Input Data                              | Mixer Input Data                              | Mixer Input Data                              | Mixer Input Data                              |
| Specifications, Class = Spec                  | Specifications, Class = Spec                  | Specifications, Class = Spec                  | Specifications, Class = Spec                  | Specifications, Class = Spec                  | Specifications, Class = Spec                  |
| Specification value                           | SpecValue                                     |                                               |                                               | Real                                          | Input value associated with SpecData          |
| Splitter Calculated Properties                | Splitter Calculated Properties                | Splitter Calculated Properties                | Splitter Calculated Properties                | Splitter Calculated Properties                | Splitter Calculated Properties                |
| Specifications, Class = Spec                  | Specifications, Class = Spec                  | Specifications, Class = Spec                  | Specifications, Class = Spec                  | Specifications, Class = Spec                  | Specifications, Class = Spec                  |
| Specification value                           | SpecValueCalc                                 |                                               |                                               | Real                                          | Calculated value associated with SpecData     |
| Splitter Conditions, Class = Splitter         | Splitter Conditions, Class = Splitter         | Splitter Conditions, Class = Splitter         | Splitter Conditions, Class = Splitter         | Splitter Conditions, Class = Splitter         | Splitter Conditions, Class = Splitter         |
| Temperature                                   | TempCalc                                      |                                               | TEMP                                          | Real                                          |                                               |
| Pressure                                      | PressCalc                                     |                                               | PRES                                          | Real                                          |                                               |
| Pressure drop                                 | PressDropCalc                                 |                                               | PDIF                                          | Real                                          |                                               |
| Stream split fractions                        | SpecValCalc                                   | 0 to N- 1                                     |                                               | InT                                           | N=CurrentProduct s                            |
| Combined Streams (InTernal), Class = Splitter | Combined Streams (InTernal), Class = Splitter | Combined Streams (InTernal), Class = Splitter | Combined Streams (InTernal), Class = Splitter | Combined Streams (InTernal), Class = Splitter | Combined Streams (InTernal), Class = Splitter |
| InTernal feed StreamID                        | MergedFeed                                    | 0                                             |                                               | Strm ID                                       | Use element 0                                 |
| InTernal product StreamID                     | MergedProduct                                 | 0                                             |                                               | Strm ID                                       | Use element 0                                 |
