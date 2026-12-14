# Database Object

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 41-76. Docling detected 7 table(s) in this section.

## Database Object

## Overview

This object encapsulates a PRO/II simulation database. Use the OpenDatabase or NewDatabase methods of the Server object to access this object. With this object, an application can access specific units and streams in the database using the ActivateObject method.

The Database object has the following properties:

Name

Status Database name

File status

Each of these properties is discussed in more detail in the following sections.

The Database Object has the following methods, which can be divided into two types:

General File and Object Methods

Cross Check and Data Validation Methods

Utility and Data Conversion Methods

Each method is summarized in the tables below and described in detail in the following sections.

General File and Object Methods

| ActivateObject    | Loads a data object from the database into memory, making it available to the application.                 |
|-------------------|------------------------------------------------------------------------------------------------------------|
| BuildCompCalc     | Creates the calculation-time component data objects in preparation for the FlashStream method or RunCalcs. |
| BuildExecSequence | Creates the unit operation execution sequence in preparation for the RunCalcs method.                      |
| BuildRefStreams   | Creates the reference stream data objects in preparation for the RunCalcs method.                          |
| BuildStreamCalc   | Creates the calculation-time stream data objects in preparation for the RunCalcs method.                   |
| BuildThermoCalc   | Creates the calculation-time thermodynamic                                                                 |

|                                         | data objects in preparation for thermo calculations and the RunCalcs method.                        | data objects in preparation for thermo calculations and the RunCalcs method.                                   |
|-----------------------------------------|-----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| CheckData                               | Performs all checks on a flowsheet in preparation for the RunCalcs method.                          | Performs all checks on a flowsheet in preparation for the RunCalcs method.                                     |
| ConvertIdToNum                          | Returns the internal number corresponding to the specified PRO/II object.                           | Returns the internal number corresponding to the specified PRO/II object.                                      |
| ConvertNumToId                          | Returns the name of the PRO/II object specified by its internal number.                             | Returns the name of the PRO/II object specified by its internal number.                                        |
| CreateObject                            | Creates a new object in the database.                                                               | Creates a new object in the database.                                                                          |
| CrossCheckControlUnitOps                | CrossCheckControlUnitOps                                                                            | Performs cross checks on all controllers and optimizers in a flowsheet in preparation for the RunCalcs method. |
| CrossCheckSpecsVarys                    | CrossCheckSpecsVarys                                                                                | Performs cross checks on all spec/vary/define objects in a flowsheet in preparation for the RunCalcs method.   |
| CrossCheckUnitOps                       | Performs cross checks on all unit operations in a flowsheet in preparation for the RunCalcs method. | Performs cross checks on all unit operations in a flowsheet in preparation for the RunCalcs method.            |
| DbsSaveDb                               | Saves this database to its permanent location.                                                      | Saves this database to its permanent location.                                                                 |
| DeleteObject                            | Deletes an object from the database.                                                                | Deletes an object from the database.                                                                           |
| GenerateAssayComponents Generates Assay | GenerateAssayComponents Generates Assay                                                             | Components.                                                                                                    |
| GetObjectCount                          | Returns the number of PRO/II objects of a specified class.                                          | Returns the number of PRO/II objects of a specified class.                                                     |
| GetObjectNames                          | Returns an object name for a specified class given its index.                                       | Returns an object name for a specified class given its index.                                                  |
| MiscChecks                              | Performs final checks on a flowsheet in preparation for the RunCalcs method.                        | Performs final checks on a flowsheet in preparation for the RunCalcs method.                                   |
| ObjectExists                            | Returns 'true' if the specified object exists in a simulation database.                             | Returns 'true' if the specified object exists in a simulation database.                                        |

| ObjectExistsInGrou p   | Returns 'true' if the specified name belongs to an object in the database in the same group.                                                        |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| RenameObject           | Renames an object in the database.                                                                                                                  |
| RestoreInputData       | Resets the flowsheet calculation status by deleting all previously-calculated results.                                                              |
| TowerBurst             | Copies column information from merged column objects into the original column/sidestripper objects after the flowsheet has been solved by RunCalcs. |
| TowerMerge             | Combines eligible column/sidestripper combinations into single column object in preparation for the RunCalcs method.                                |

## Utility and Data Conversion Methods

| CalculateStreamProps   | Calculates a full set of properties for the specified stream.                                    |
|------------------------|--------------------------------------------------------------------------------------------------|
| CalculateStreamProps2  | Calculates a full or partial set of properties for the specified stream.                         |
| CalculateUnitProps     | Calculates a full set of properties for the specified unit.                                      |
| ConvertValue           | Converts a single-precision floating point value from one unit-of-measure to another.            |
| ConvertValue2          | Converts a single- or double-precision floating point value from one unit-of-measure to another. |
| CopyTrayToStream       | Copies flowrate, thermal conditions, and composition data from a column tray to a stream.        |
| FlashStream            | Performs a flash calculation on a stream.                                                        |

## GetUOMString

GetUOMString2

Returns the printable version of a unit-ofmeasure.

Returns the printable version of a unit-ofmeasure.

## Database Object Properties

## Name

The Database File Object.

## Description

Returns the object name. This is the name that was originally used in NewDatabase or OpenDatabase.

## Syntax

Dbname$ = object.Name

## Status

## Description

Returns the internal status. A status of zero means no error has been encountered.

The methods in the Database Object may change the value of this property if an error has occurred.

Note: when this property is retrieved, the Status is reset to zero.

## Syntax

Status% = object.Status

## Database Object Methods

## ActivateObject

## Description

Loads a data object from the database into memory, making it available to the application. To free the object, set the object variable to Nothing.

For a list of available data classes, refer to the PRO/II Object Reference. The methods GetClassNames or GetGroupClassNames can also be used to query the PRO/II COM server for the list of supported class names.

To get the list of objects for a specified class that actually exists in the simulation database, use the method GetObjectNames.

## Syntax

Set P2OBJ = object.ActivateObject(objclass, objname)

## Arguments

objclass

objname The PRO/II data class.

The name of the object to activate.

## Return Value

A Database Data Object. If the named object does not exist in the database, the return value will be Nothing.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("Stream", "1") dTemp = P2OBJ.GetAttribute("Temperature") Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```

## BuildCompCalc

## Description

Creates the calculation-time component data objects in preparation for the FlashStream or RunCalcs method.

Note: this method is automatically called as part of the CheckData method. If the PRO/II COM application is calling CheckData in preparation for RunCalcs then it does not need to call BuildCompCalc.

If the application is creating a new database for the purpose of setting up a flash calculation using FlashStream, then refer to the detailed example XXX in the tutorial section.

## Syntax

object.BuildCompCalc

## Arguments

None.

## Return Value

None.

## Example

For a detailed example of the use of BuildCompCalc as part of a generic "flash" utility, refer to example XXX in the Tutorial section.

## BuildExecSequence

## Description

Creates the unit operation execution sequence in preparation for the RunCalcs method.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.BuildExecSequence

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.

## BuildRefStreams

## Description

Creates the reference stream data objects in preparation for the RunCalcs method.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.BuildRefStreams

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.

## BuildStreamCalc

## Description

Creates the calculation-time stream data objects in preparation for the RunCalcs method.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.BuildStreamCalc

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.

BuildThermoCalc

## Description

Creates the calculation-time thermodynamic data objects in preparation for the RunCalcs method.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.BuildThermoCalc

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.

## CalculateStreamProps

## Description

Calculates a full set of properties for the specified stream.

The RunCalcs and FlashStream methods do not automatically calculate all properties for streams. Use this method following a call to FlashStream (or following a call to RunCalcs and OpenDatabase) to create, if necessary, and update the SrBulkProp and SrDecProp objects for the named stream.

Important: if the application is calculating properties for stream "1" then it is important that all active stream objects named "1" (of class StreamIn, Stream, SrBulkProp, and SrDecProp) be freed from memory by setting their object variables to Nothing.

## Syntax

retCode = object.CalculateStreamProps(objname)

## Arguments

objname

## Return Value

Boolean value: true = no error, false = error during calculations. Use the Status property to retrieve the underlying error code.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$)
```

The name of the stream for which to calculate properties.

```
Dim retCode As Boolean retCode = P2DB.CalculateStreamProps("1") Dim P2OBJ1 As Object Dim P2OBJ2 As Object Set P2OBJ1 = P2DB.ActivateObject("Stream", "1") Set P2OBJ2 = P2DB.ActivateObject("SrBulkProp", "1") dMolRat = P2OBJ1.GetAttribute("TotalMolarRate") dActualDensity = P2OBJ2.GetAttribute("BulkDensityAct") Set P2OBJ1 = Nothing Set P2OBJ2 = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```

## CalculateStreamProps2

## Description

Calculates a full or partial set of properties for the specified stream.

The RunCalcs and FlashStream methods do not automatically calculate all properties for streams. Use this method following a call to FlashStream (or following a call to RunCalcs and OpenDatabase) to create, if necessary, and update the SrBulkProp and SrDecProp objects for the named stream.

Important: if the application is calculating properties for stream "1" then it is important that all active stream objects named "1" (of class StreamIn, Stream, SrBulkProp, and SrDecProp) be freed from memory by setting their object variables to Nothing.

## Syntax

retCode = object.CalculateStreamProps2(objname, propertyoption)

## Arguments

| objname   | The name of the stream for which to calculate properties.   |
|-----------|-------------------------------------------------------------|
| Specify:  | To calculate:                                               |
| ""        | · (blank string)all properties                              |
| "all"     | · all properties                                            |
| "std"     | · standard properties such as densities, enthalpies,        |

- Critical Properties Tc, Pc and Vc are calculated.
- Latent Heat is calculated.
- You can also specify multiple properties, separated by commas in a single string, such as "std,bpdp"

```
"tbp" "rvp" "bpdp" "trucrit" "latheat" and transport properties · TBP curves · RVP · bubble/dew points
```

## Return Value

Boolean value: true = no error, false = error during calculations. Use the Status property to retrieve the underlying error code.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim retCode As Boolean retCode = P2DB.CalculateStreamProps2("1", "") retCode = P2DB.CalculateStreamProps2("1", "all") retCode = P2DB.CalculateStreamProps2("1", "std") retCode = P2DB.CalculateStreamProps2("1", "std,tbp") retCode = P2DB.CalculateStreamProps2("1", "std,rvp") retCode = P2DB.CalculateStreamProps2("1", "std,trucrit") retCode = P2DB.CalculateStreamProps2("1", "std,latheat") retCode = P2DB.CalculateStreamProps2("1", _ "std,tbp,bpdp,trucrit,latheat") Set P2DB = Nothing
```

## CalculateUnitProps

## Description

Calculates output-time properties for the specified unit.

The RunCalcs method does not automatically calculate output-time properties for certain unit operations. Use this method after a call to RunCalcs (and OpenDatabase) to calculate the additional attributes.

The following unit operation classes perform output-time property calculations:

- Simple Heat Exchanger
- LNG Heat Exchanger
- Rigorous Heat Exchanger
- Heating/Cooling curves
- Shortcut columns
- Rigorous columns

## Syntax

retCode = object.CalculateUnitProps(unitId)

## Arguments

unitId

## Return Value

Boolean value: true = no error, false = error during calculations. Use the Status property to retrieve the underlying error code.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R1.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$)
```

The name of the unit from which to calculate properties. If the name is blank then all unit operations will be processed.

```
Dim retCode As Boolean retCode = P2DB.CalculateUnitProps("HC1") Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("HcurveIn", "HC1") hccalcname$ = P2OBJ.GetAttribute("HCURVE", 0) Set P2OBJ = Nothing Set P2OBJ = P2DB.ActivateObject( _ "HcurveCalc", hccalcname$) totalEnthalpyArray = P2OBJ.GetAttribute( _ "EnthalpyTotal", -1) For i% = LBound(totalEnthalpyArray) To _ UBound(totalEnthalpyArray) enthalpy = totalEnthalpyArray(i%) Next Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```

## CheckData

## Description

Performs all checks on a flowsheet in preparation for the RunCalcs method which solves the flowsheet.

The following specific checks are performed as part of this method:

BuildCompCalc

BuildThermoCalc

BuildStreamCalc

TowerMerge

BuildRefStreams

CrossCheckUnitOps

BuildExecSequence

CrossCheckControlUnitOps

CrossCheckSpecsVarys

MiscChecks

Syntax

retCode% = object.CheckData

## Arguments

None.

## Return Value

0 if no error.1 if error. To get the specific error messages that were generated, use the methods MsgCount and MsgText properties of the Server object.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\G3.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) retCode% = P2DB.CheckData Set P2DB = Nothing nMsg% = P2SRV.MsgCount If nMsg% > 0 Then For i% = 0 To (nMsg% - 1)
```

```
sMessage$ = P2SRV.MsgText(i%) Next End If retCode% = P2SRV.RunCalcs(p2Database$) Set P2SRV = Nothing
```

## ConvertIdToNum

## Description

This is an internal utility function that returns the internal number corresponding to the specified PRO/II object.

This method is not currently active.

## Syntax

objNum% = object.ConvertIdToNum(dbObjType, objId)

## Arguments

dbObjType

objId The Object type. Valid values are "Unit" and "loop".

The name of the object.

## Return Value

The internal numeric identifier of the PRO/II object.

## Example

Not available.

## ConvertNumToId

## Description

Returns the name of the PRO/II object specified by its internal number. This method is required for some situations where the attribute of a PRO/II object is returned as a number but that number needs to be converted to an actual object name for use in ActivateObject.

## Syntax

ObjName$ = object.ConvertNumToId(dbObjType, objNumber)

## Arguments

dbObjType The Object type. Valid values are "Unit" and "loop".

## objNumber

## Return Value

The name of the PRO/II object.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) ObjName$ = P2DB.ConvertNumToId("Unit", 1) Set P2DB = Nothing Set P2SRV = Nothing
```

## ConvertValue

## Description

Converts a single-precision floating point value from one unit-of-measure to another.

## Syntax

object.ConvertValue(value, uomclass, fromtype, totype)

## Arguments

| Value    | The floating point value to convert.                                                                               |
|----------|--------------------------------------------------------------------------------------------------------------------|
| uomclass | The name of the unit-of-measure class. Appendix A lists the valid codes.                                           |
| fromtype | Character code identifying what to convert the value from. One of "input", "output", "English", "Metric", or "SI". |
| totype   | Character code identifying what to convert the value to. One of "input", "output", "English", "Metric", or "SI".   |

## Return Value

The converted value.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("Stream", "1") dTemp = P2OBJ.GetAttribute("Temperature") dPres = P2OBJ.GetAttribute("Pressure") dRate = P2OBJ.GetAttribute("TotalMolarRate") dTemp2 = P2DB.ConvertValue( _ dTemp, "TEMP", "internal", "output") dPres2 = P2DB.ConvertValue( _ dPres, "PRES", "internal", "output") dRate2 = P2DB.ConvertValue( _ dRate, "MRAT", "internal", "output") uomT = P2DB.GetUOMString("TEMP", "output") uomP = P2DB.GetUOMString("PRES", "output") uomR = P2DB.GetUOMString("MRAT", "output") MsgBox "Temperature = " & dTemp2 & " " & uomT, _ vbOKOnly, "Temperature" MsgBox "Pressure = " & dPres2 & " " & uomP, _ vbOKOnly, "Pressure" MsgBox "Flowrate = " & dRate2 & " " & uomR, _ vbOKOnly, "Flowrate" Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```

## ConvertValue2

## Description

Converts a single-precision or double-precision floating point value from one unit-of-measure to another.

## Syntax

object.ConvertValue2(value, uomclass, fromtype, totype)

## Arguments

| Value    | The floating point value to convert.                                                                               |
|----------|--------------------------------------------------------------------------------------------------------------------|
| uomclass | The name of the unit-of-measure class. Appendix A lists the valid codes.                                           |
| fromtype | Character code identifying what to convert the value from. One of "input", "output", "English", "Metric", or "SI". |
| totype   | Character code identifying what to convert the value to. One of "input", "output", "English", "Metric", or "SI".   |

## Return Value

The converted value.

## Example

See ConvertValue

## CopyTrayToStream

## Description

Copies the flowrate, thermal conditions, and composition data from a column tray to a stream.

## Syntax

retCode = object.CopyTrayToStream(columnname, tray, phase, subphase, net, streamname)

Arguments

columnname

Tray The name of the column.

The tray from which the properties are copied.

phase The phase to copy. (0 = Mixed, 1 = Vapor, 2 = Liquid)

subphase

Net The liquid subphase. (Not currently used.)

1 = Net flowrates, 2 = Total flowrates.

streamname The name of the stream to which the tray information is copied.

## Return Value

Boolean value: true = no error, false = error during calculations. Use the Status property to retrieve the underlying error code.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) ' Ensure that merged column results have been ' copied back to original column/sidestrippers. P2DB.TowerBurst Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("Column", "COL1") nTrays = P2OBJ.GetAttribute("NumberOfTrays") Set P2OBJ = Nothing ' Create temporary stream tmpStream$ = "TMPSTR" Set P2OBJ = P2DB.CreateObject("Stream", tmpStream$) Set P2OBJ = Nothing P2SRV.GetSecuritySeat(2) Dim P2OBJ1 As Object Dim P2OBJ2 As Object Dim retCode As Boolean For i% = 1 To nTrays
```

```
retCode = P2DB.CopyTrayToStream( _ "COL1", i%, 0, 0, 1, tmpStream$) retCode = P2DB.CalculateStreamProps(tmpStream$) Set P2OBJ1 = P2DB.ActivateObject( _ "Stream", tmpStream$) Set P2OBJ2 = P2DB.ActivateObject( _ "SrBulkProp", tmpStream$) dTemp = P2OBJ1.GetAttribute("Temperature") dTotRate = P2OBJ1.GetAttribute("TotalMolarRate") dLDens = P2OBJ2.GetAttribute("LiqDensityAct") dVDens = P2OBJ2.GetAttribute("VapDensityAct") Set P2OBJ1 = Nothing Set P2OBJ2 = Nothing Next P2SRV.ReleaseSecuritySeat ' Delete temporary stream P2DB.DeleteObject "Stream", tmpStream$ Set P2DB = Nothing Set P2SRV = Nothing
```

## CreateObject

## Description

Creates a new object of the specified class in the database and activates it into memory. To free the object (remove it from memory), set the object variable to Nothing. To delete the object from the database, use DeleteObject.

## Syntax

Set P2OBJ = object.CreateObject(objclass, objname)

## Arguments

objclass

objname The PRO/II data class.

The name of the object to activate.

## Return Value

A Database Data Object.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim P2OBJ As Object ' Create new stream object tmpStream$ = "TMPSTR" Set P2OBJ = P2DB.CreateObject("Stream", tmpStream$) ' Free (release) object from memory. ' Object is still in the database Set P2OBJ = Nothing ' Delete temporary stream from database P2DB.DeleteObject "Stream", tmpStream$ Set P2DB = Nothing Set P2SRV = Nothing
```

## CrossCheckControlUnitOps

## Description

Performs cross checks on all controllers and optimizers in a flowsheet in preparation for RunCalcs.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.CrossCheckControlUnitOps

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.

## CrossCheckSpecsVarys

## Description

Performs cross checks on all spec/vary/define objects in a flowsheet in preparation for RunCalcs.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.CrossCheckSpecsVarys

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.

## CrossCheckUnitOps

## Description

Performs cross checks on all unit operations in a flowsheet in preparation for RunCalcs.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.CrossCheckUnitOps

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.

## DbsSaveDb

## Description

Saves this database to its permanent location.

## Syntax

retCode = object.DbsSaveDb

## Arguments

None.

## Return Value

Boolean value: true = no error, false = error. Use the Status property to retrieve the underlying error code.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2NewDB$ = "c:\SimSci\proii81\User\MyNewDB" Set P2DB = P2SRV.NewDatabase(p2NewDB$) Dim retCode As Boolean retCode = P2DB.DbsSaveDb Set P2DB = Nothing Set P2SRV = Nothing
```

## DeleteObject

## Description

Deletes a Database Data Object of the specified class from the database.

## Syntax

object.DeleteObject(objclass, objname)

## Arguments

objclass

objname The PRO/II data class.

The name of the object to activate.

## Return Value

None.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim P2OBJ As Object ' Create new stream object tmpStream$ = "$TMPSTR" Set P2OBJ = P2DB.CreateObject("Stream", tmpStream$) ' Free (release) object from memory. ' Object is still in the database Set P2OBJ = Nothing ' Delete temporary stream from database P2DB.DeleteObject "Stream", tmpStream$ Set P2DB = Nothing Set P2SRV = Nothing
```

## FlashStream

## Description

Performs a flash calculation on the specified stream.

Note: the component slate, their compositions and the desired thermodynamic method must have been selected prior to performing the flash calculation.

## Syntax

Results$ = object.FlashStream(objname)

## Arguments

objname The name of the stream to flash.

## Return Value

A text string containing the results of the flash.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) P2SRV.ClearMsgs ' Perform flash and display the results sResults$ = P2DB.FlashStream("1") MsgBox sResults$, vbOKOnly, "Flash Results" ' If there are errors or messages get them here nMsg% = P2SRV.MsgCount If nMsg% > 0 Then For i% = 0 To (nMsg% - 1) sMessage$ = P2SRV.MsgText(i%) Next End If Set P2DB = Nothing Set P2SRV = Nothing
```

## GenerateAssayComponents

## Description

Generates assay components.

When the application modifies the assay curves of assay streams, this method regenerates the set of pseudo-components.

## Syntax

object.GenerateAssayComponents

## Arguments

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) ' Change assay of existing stream Set P2OBJ = P2DB.ActivateObject("StreamAsIn", "1") P2OBJ.PutAttribute 11, "Temperatures" P2OBJ.PutAttribute 3, "DistPct", 0 P2OBJ.PutAttribute 5, "DistPct", 1 P2OBJ.PutAttribute 10, "DistPct", 2 P2OBJ.PutAttribute 20, "DistPct", 3 P2OBJ.PutAttribute 30, "DistPct", 4 P2OBJ.PutAttribute 40, "DistPct", 5 P2OBJ.PutAttribute 50, "DistPct", 6 P2OBJ.PutAttribute 60, "DistPct", 7 P2OBJ.PutAttribute 70, "DistPct", 8 P2OBJ.PutAttribute 80, "DistPct", 9 P2OBJ.PutAttribute 100, "DistPct", 10 P2OBJ.PutAttribute 97, "DistTemp", 0
```

## None. Return Value None. Example P2OBJ.PutAttribute 149, "DistTemp", 1

```
P2OBJ.PutAttribute 208, "DistTemp", 2 P2OBJ.PutAttribute 330, "DistTemp", 3 P2OBJ.PutAttribute 459, "DistTemp", 4 P2OBJ.PutAttribute 590, "DistTemp", 5 P2OBJ.PutAttribute 690, "DistTemp", 6 P2OBJ.PutAttribute 770, "DistTemp", 7 P2OBJ.PutAttribute 865, "DistTemp", 8 P2OBJ.PutAttribute 980, "DistTemp", 9 P2OBJ.PutAttribute 1600, "DistTemp", 10 P2OBJ.Commit True Set P2OBJ = Nothing P2DB.GenerateAssayComponents retCode% = P2DB.CheckData Set P2DB = Nothing retCode% = P2SRV.RunCalcs(p2Database$) Set P2SRV = Nothing
```

## GetObjectCount

## Description

Returns the number of PRO/II objects of the specified class. Use the method GetObjectNames to get the individual names of the objects.

## Syntax

```
Count% = object.GetObjectCount(classname)
```

## Arguments

classname The name of the PRO/II object class.

## Return Value

The object count.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize
```

```
Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) objcount% = P2DB.GetObjectCount("Stream") For i% = 0 To objcount% - 1 objname$ = P2DB.GetObjectNames("Stream", i%) Next Set P2DB = Nothing Set P2SRV = Nothing
```

## GetObjectNames

## Description

Returns the name of an object with the specified class and index. This function is typically used with the GetObjectCount method.

## Syntax

object.GetObjectNames(classname, index)

## Arguments

classname

index The name of the PRO/II object class.

The index of the object name to retrieve. Specify 0 to return the first class name.

## Return Value

The object name returned as a string.

## Example

See GetObjectCount.

## GetUOMString

## Description

Returns the printable version of a unit-of-measure.

## Syntax

object.GetUOMString(uomclass, type)

## Arguments

uomclass The name of the unit-of-measure class. Appendix A lists the valid codes.

type Character code identifying which string to return. One of "input", "output", "English", "Metric", or "SI".

## Return Value

The unit-of-measure string.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("Stream", "1") dTemp = P2OBJ.GetAttribute("Temperature") dPres = P2OBJ.GetAttribute("Pressure") dRate = P2OBJ.GetAttribute("TotalMolarRate") dTemp2 = P2DB.ConvertValue( _ dTemp, "TEMP", "internal", "output") dPres2 = P2DB.ConvertValue( _ dPres, "PRES", "internal", "output") dRate2 = P2DB.ConvertValue( _ dRate, "MRAT", "internal", "output") uomT = P2DB.GetUOMString("TEMP", "output") uomP = P2DB.GetUOMString("PRES", "output") uomR = P2DB.GetUOMString("MRAT", "output") MsgBox "Temperature = " & dTemp2 & " " & uomT, _ vbOKOnly, "Temperature"
```

```
MsgBox "Pressure = " & dPres2 & " " & uomP, _ vbOKOnly, "Pressure" MsgBox "Flowrate = " & dRate2 & " " & uomR, _ vbOKOnly, "Flowrate" Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```

## GetUOMString2

## Description

Returns the printable version of a unit-of-measure.Contains additional option to specify mass/mole basis.

## Syntax

object.GetUOMString2(uomclass, opt, type)

## Arguments

uomclass The name of the unit-of-measure class. Appendix A lists the valid codes.

opt Specify one of the following values

- 0 = normal unit, (weight basis, not standard/actual, default scaling)
- 100 = include "MOL" in the text
- 200 = include "STD" in the text
- 300 = include "ACT" in the text
- 10 = no English scaling
- 20 = scale English unit by 1,000
- 30 = scale English unit by 1,000,000
- 1 = no SI/Metric scaling
- 2 = scale SI/Metric by 1,000
- 3 = scale SI/Metric by 1,000,000

You can combine options by adding the numbers.

type Character code identifying which string to return. One of "input", "output", "English", "Metric", or "SI".

## Return Value

The unit-of-measure string.

## Example

Not available.

## MiscChecks

## Description

Performs final checks on a flowsheet in preparation for RunCalcs.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.MiscChecks

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.

## ObjectExists

## Description

Returns 'true' if the specified object exists in a simulation database.

## Syntax

objExists = object.ObjectExists(objclass, objname)

## Arguments

objclass

objname The PRO/II data class.

The name of the object.

## Return Value

Boolean value - "True" if an object of the specified name and class exists in the simulation database, otherwise "False".

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim objExists As Boolean objExists = P2DB.ObjectExists("Stream", "1") objExists = P2DB.ObjectExists("Stream", "XXXXX") Set P2DB = Nothing Set P2SRV = Nothing
```

## ObjectExistsInGroup

## Description

Returns 'true' if the specified name belongs to an object in the database in the same group.

A "group" of object classes defines a namespace. For example, "Pump" and "Valve" objects belong to the "Unit" group; therefore, there cannot be a pump named "XX" and a valve named "XX" in the same database. A stream, however, belongs to a different group, the "Stream" group. Therefore a simulation database can have a pump named "XX" and a stream named "XX".

This method can be used before calling CreateObject to create a new object of a specified class. The return value will indicate if there is a name conflict with an already-existing unit or stream.

## Syntax

object.ObjectExistsInGroup(objclass, objname)

## Arguments

objclass The PRO/II data class.

objname The name of the object.

## Return Value

Boolean value - "True" if an object of the specified name exists in the same group as the specified class, otherwise "False".

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim objExists As Boolean ' Application wants to create a splitter named SS01 ' Is the name already used by another unit? objExists = P2DB.ObjectExistsInGroup("Splitter", "SS01") ' If so, try another name objExists = P2DB.ObjectExistsInGroup( _ "Stream", "SPLIT01") Set P2DB = Nothing Set P2SRV = Nothing
```

## RenameObject

## Description

Changes the name of an object in a database.

## Syntax

object.RenameObject(objclass, objname, newname)

## Arguments

objclass

objname The PRO/II data class.

The name of the object.

newname The new name of the object.

## Return Value

None.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Status% = P2DB.Status P2DB.RenameObject "Stream", "1", "STREAM1" Status% = P2DB.Status Set P2DB = Nothing Set P2SRV = Nothing
```

## RestoreInputData

## Description

Resets the flowsheet calculation status. Previously-calculated results are deleted for the current flowsheet, allowing a complete re-initialization of all columns; recycle streams, and calculator results back to their initial input data.

This feature is particularly useful if a particular what-if scenario involves substantially different operation from the previous run, or if multiple calculator units need to have their results array reset.

## Syntax

retValue = object.RestoreInputData(resetFlag)

## Arguments

resetFlag

## Return Value

Boolean value: true = no error, false = error during calculations. Use the Status property to retrieve the underlying error code.

Reset Flag. Specify a value of 1 to reset the flowsheet.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\G3.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Dim boolCode As Boolean boolCode = P2DB.RestoreInputData(1) retCode% = P2DB.CheckData Set P2DB = Nothing retCode% = P2SRV.RunCalcs(p2Database$) Set P2SRV = Nothing
```

## TowerBurst

## Description

Copies column information from merged column objects into the original column/sidestripper objects after the flowsheet has been solved by RunCalcs.

## Syntax

object.TowerBurst

## Arguments

None.

## Return Value

None.

## Example

See the CopyTrayToStream method.

## TowerMerge

## Description

Merges eligible column/sidestripper combinations into single column object in preparation for RunCalcs.

Note: this method is automatically called as part of the CheckData method. PRO/II COM applications should call the CheckData method.

## Syntax

object.TowerMerge

## Arguments

None.

## Return Value

None.

## Example

See the CheckData method.
