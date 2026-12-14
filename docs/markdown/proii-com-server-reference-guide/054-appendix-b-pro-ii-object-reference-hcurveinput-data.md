# Appendix B: Pro II Object Reference: HcurveInput Data

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 465-465. Docling detected 1 table(s) in this section.

## Table B.29A Hcurve Unit Operation

Read an attribute: HcurveIn.GetAttribute(AttributeName, Index)

Write an attribute: HcurveIn.PutAttribute(AttributeName, Index)

Attribute Type Units Description

## Class = HcurveIn Object

## HcurveInput Data

| UnitName       | Character                     | None   | Unit name                                                                                |
|----------------|-------------------------------|--------|------------------------------------------------------------------------------------------|
| StreamID       | Stream Name (Character) Array | None   | Stream Number of Hcurve stream                                                           |
| NumberOfPoints | Integer Array                 | None   | Number of Hcurve Points input                                                            |
| CalcUnitID     | Unit Name (Character) Array   | None   | Calc unit id (diff than UnitID for merged cols) - If 0 then source of Hcurve is a stream |
| HeaterNumber   | Integer Array                 | None   | Heater(Cooler) number for column or cell no. for LNGHX                                   |
| SideNumber     | Integer Array                 | None   | Hot(=1)/Cold(=2) side for HX, LNGHX, or shell(=1)/tube(=2) side for HXRIG                |
| SourceType     | Integer Array                 | None   | Source type (From PUTYPE.CMN)                                                            |
| UnitID         | Unit Name (Character) Array   | None   | Unit number if Hcurve is for unit op stream                                              |
| Duty           | Floating Point Array          | None   | Heating/Cooling Duty                                                                     |
