# Server Object

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 13-40. Docling detected 7 table(s) in this section.

## Server Object

## Overview

The Server object must be created and initialized before any simulation database can be created, opened, or solved. To create the "Server Object", use the language-specific method which creates a COM object. For example, the Visual Basic code to create the "Server Object" for PRO/II 8.3 is:

```
Dim P2SRV as Object Set P2SRV = CreateObject("SimSciDbs.Database.83") ...
```

## Where:

"SimSciDbs.Database.81" is the "progid" of the specific version of PRO/II COM Server to be created. Since multiple versions of PRO/II can be installed on a single machine, the application must specify the specific version of PRO/II to be used. For example:

| PRO/II Version   | progid string         | PRO/II Version   | progid string         |
|------------------|-----------------------|------------------|-----------------------|
| 7.1.x            | SimSciDbs.Database.71 | 8.3.x            | SimSciDbs.Database.83 |
| 8.0.x            | SimSciDbs.Database.80 | 9.0.x            | SimSciDbs.Database.90 |
| 8.1.x            | SimSciDbs.Database.81 | 9.1.x            | SimSciDbs.Database.91 |
| 8.2.x            | SimSciDbs.Database.82 | 9.3.x            | SimSciDbs.Database.93 |

Once the Server object has been created, the properties and methods can be used as described below and in the PRO/II COM Server Programmer's Guide and Tutorial.

The Server object has the following properties:

| DebugLevel   | Amount of debug information to write to the debug file.                    |
|--------------|----------------------------------------------------------------------------|
| INIFile      | Name and path of the .INI file.                                            |
| MsgCount     | Number of errors, warnings, and messages currently in the internal buffer. |

## Status

Server status. Any method that causes an internal error will set this property to a non-zero value.

## The Server object has the two classes of methods which are as follows:

General Server and File Manipulation methods

Error Subsystem methods

Each method is described briefly here. Detailed information is available in the following section, Server Object Methods.

## General Server and File Manipulation Methods

| DbsGetAttrId       | Returns the numeric identifier corresponding to the supplied class identifier and name of a PRO/II attribute.   |
|--------------------|-----------------------------------------------------------------------------------------------------------------|
| DbsGetClassId      | Returns the numeric class identifier corresponding to the supplied PRO/II object class name.                    |
| Export             | Exports the specified simulation database to a keyword file.                                                    |
| GenerateReport     | Generates a report for the specified simulation.                                                                |
| GetClassCount      | Returns the number of object classes available from the PRO/II COM server.                                      |
| GetClassNames      | Returns the individual object class name specified by the index.                                                |
| GetGroupClassCount | Returns the total number of object classes belonging to the specified group.                                    |
| GetGroupClassNames | Returns the object class name belonging to the specified group name and corresponding to the specified index.   |
| GetGroupCount      | Returns the total number of object class groups in PRO/II.                                                      |
| GetGroupNames      | Returns the group name corresponding to the specified index.                                                    |

| GetOption           | Returns the value of an option in the PRO/II COM server.                                                                                      |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| GetSecuritySeat     | Acquires a software security seat so that subsequent calls to security-aware methods will not need to perform individual security operations. |
| Import              | Imports the specified keyword file, creating a new simulation database.                                                                       |
| Initialize          | Initializes the PRO/II COM Server.                                                                                                            |
| NewDatabase         | Creates a new PRO/II simulation database.                                                                                                     |
| OpenDatabase        | Opens an existing PRO/II simulation database.                                                                                                 |
| ReleaseSecuritySeat | Releases the software security seat previously acquired by a call to GetSecuritySeat.                                                         |
| RunCalcs            | Solves the specified simulation.                                                                                                              |
| SetCallbackPtr      | Internal method reserved for future use.                                                                                                      |
| SetOption           | Sets the value of an option in the PRO/II COM server.                                                                                         |
| Unload              | Shuts down the database access features of the COM server in preparation for RunCalcs or GenerateReport. (Deprecated since 7.1)               |

## Error Subsystem Methods

| ClearMsgs   | Removes all messages from the internal buffer.                                |
|-------------|-------------------------------------------------------------------------------|
| MsgCode     | Returns an error, warning, or message code from the internal buffer.          |
| MsgSeverity | Returns an error, warning, or message severity code from the internal buffer. |
| MsgText     | Returns an error, warning, or message string from the internal buffer.        |

## DebugLevel

## Description

Returns or sets the level determining the amount of debug information to write to the debug output file. The name of the debug output file is specified in the Initialize method. The recognized levels are:

- 0 dumps calls to Server Functions.
- 1 dumps "0-level" information and function details.
- 2 dumps "1-level" information and memory allocation information.

## Syntax

## Server Object Properties

level% = object.DebugLevel

## INIFile

## Description

Returns the path and name of the PRO/II initialization file. This file contains information regarding configuration and default selections for the installed version of PRO/II.

When the PRO/II COM Server is initially started, this value is set to a default value. Typically, this file is named "proii.ini" and it is located in the "user" directory of the PRO/II installation structure. It can also be changed by supplying a new value in the Initialize method.

## Syntax

IniFile$ = object.INIFile

## MsgCount

## Description

Returns the number of errors, warnings, and messages in the internal message buffer.

Methods such as FlashStream or Commit may write detailed informational messages or errors to the internal buffer. Use MsgCount and MsgText to retrieve these messages.

## Syntax

msgcount% = object.MsgCount

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) P2SRV.ClearMsgs ' Perform flash and display the results sResults$ = P2DB.FlashStream("1") MsgBox sResults$, vbOKOnly, "Flash Results" ' If there are errors or messages get them here nMsg% = P2SRV.MsgCount If nMsg% > 0 Then For i% = 0 To (nMsg% - 1) sMessage$ = P2SRV.MsgText(i%) Next End If Set P2DB = Nothing Set P2SRV = Nothing
```

## Status

## Description

Returns the internal server status. A status of zero means no error has been encountered.

The methods in the Server Object may change the value of this property if an error has occurred.

<!-- image -->

When this property is retrieved, the Status is reset to zero automatically.

## Syntax

stat% = object.Status

## Server Object Methods

## ClearMsgs

## Description

Removes all errors, warnings, and messages from the internal buffer. This method is typically used before a method such as FlashStream or Commit to clear the internal message buffer.

## Syntax

object.ClearMsgs

## Return Value

None.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) P2SRV.ClearMsgs ' Perform flash and display the results sResults$ = P2DB.FlashStream("1") MsgBox sResults$, vbOKOnly, "Flash Results" ' If there are errors or messages get them here nMsg% = P2SRV.MsgCount If nMsg% > 0 Then For i% = 0 To (nMsg % - 1) sMessage$ = P2SRV.MsgText(i%) Next End If
```

```
Set P2DB = Nothing Set P2SRV = Nothing
```

## DbsGetAttrId

## Description

Each attribute in a PRO/II object is identified by a name such as the attribute "Composition" of the "StreamIn" class. This method returns the numeric identifier corresponding to the text string.

This method is not typically used in a PRO/II COM application.

## Syntax

attrid% = object.DbsGetAttrId(classId, attrName)

## Arguments

classId The numeric class identifier. Use the DbsGetClassId method to get this value from the class name.

attrName The PRO/II object attribute name. Use GetAttributeName to get a list of recognized attributes for specific PRO/II object classes.

## Return Value

The numeric code corresponding with the PRO/II attribute for the specified object class.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize classid% = P2SRV.DbsGetClassId("Stream") attrid% = P2SRV.DbsGetAttrId(classid%, "Temperature") Set P2SRV = Nothing
```

## DbsGetClassId

## Description

Each object class in PRO/II is identified by a name such as "StreamIn" or "Valve". This method returns the numeric identifier corresponding to the text string. The numeric identifier can be used in methods requiring a numeric class identifier, such as DbsGetAttrId.

This method is not typically used in a PRO/II COM application.

## Syntax

classid% = object.DbsGetClassId(className)

## Arguments

className The PRO/II object class name. Use GetClassNames or GetGroupClassNames method to get a list of recognized object class names.

## Return Value

The numeric code corresponding with the PRO/II object class.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize classid% = P2SRV.DbsGetClassId("Stream") attrid% = P2SRV.DbsGetAttrId(classid%, "Temperature") Set P2SRV = Nothing
```

## Export

## Description

Exports the specified simulation database to a keyword file.

## Syntax

retCode% = object.Export(dbName, keywordFile)

## Arguments

dbName

keywordFile Path and name of the simulation database to export.

Name of keyword file to generate.

## Return Value

0 - no errors

5 - specified simulation database was not found

## Example

Dim P2SRV As Object

```
p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize p2KwdFile$ = "c:\SimSci\proii81\user\Applib\R3R_new.inp" retCode% = P2SRV.Export(p2Database$, p2KwdFile$)
```

```
Set P2SRV = Nothing
```

## GenerateReport

## Description

This generates a report for the specified simulation. The name of the report will be the name of the simulation database with the extension ".out".

## Syntax

retCode% = object.GenerateReport(dbName)

## Arguments

dbName Path and name of simulation database.

## Return Value

&lt;0 - security missing or improperly installed

1 - completed with no errors or warnings 2 - completed with warnings 3 - errors were generated 5 - specified simulation database was not found

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" retCode% = P2SRV.GenerateReport(p2Database) ' the name of the report is R3R.OUT Set P2SRV = Nothing
```

## GetClassCount

## Description

Returns the number of object classes available from the PRO/II COM Server.

## Syntax

clscount% = object.GetClassCount

## Arguments

None.

## Return Value

The number of object classes.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize clscount% = P2SRV.GetClassCount For i% = 0 To clscount% - 1 clsname$ = P2SRV.GetClassNames(i%) Next Set P2SRV = Nothing
```

## GetClassNames

## Description

Returns the name of an object class with the specified index. This function is typically used with the GetClassCount method.

## Syntax

clsname$ = object.GetClassNames(index)

## Arguments

index

## Return Value

The class name returned as a string.

The index of the class name to retrieve. Specify 0 to return the first class name.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize clscount% = P2SRV.GetClassCount For i% = 0 To clscount% - 1 clsname$ = P2SRV.GetClassNames(i%) Next Set P2SRV = Nothing
```

## GetGroupClassCount

## Description

The object classes in PRO/II are organized into "groups". For example, the "Valve" class and the "Pump" class both belong to the "Unit" group. This method returns the total number of classes in the specified group. To get the names of the classes, use the method GetGroupClassNames. To get the list of groups, use the methods

GetGroupCount and GetGroupNames.

## Syntax

```
clscount% = object.GetGroupClassCount(groupName)
```

## Arguments

groupName

## Return Value

The number of PRO/II object classes in the specified group.

The group name. Use GetGroupCount and GetGroupNames to get the list of valid groups.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize clscount% = P2SRV.GetGroupClassCount("Unit") For i% = 0 To clscount% - 1 clsname$ = P2SRV.GetGroupClassNames("Unit", i%) Next Set P2SRV = Nothing
```

## GetGroupClassNames

## Description

The object classes in PRO/II are organized into "groups". For example, the "Valve" class and the "Pump" class both belong to the "Unit" group. A client application can use this function in a loop to get the list of all classes in the specified group. The total number of classes can be obtained using the method GetGroupClassCount. Using a specific group name, the client application can use the function GetGroupClassNames to get the list of all classes in a group. (The first element is specified using a value of zero for the index.)

## Syntax

clsname$ = object.GetGroupClassNames(groupName, index)

## Arguments

groupName

Index The group name. Use GetGroupCount and GetGroupNames to get the list of valid groups.

The index of the class name to retrieve. Specify 0 to return the first class name.

## Return Value

The name of the object class for the specified group at the specified index.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize clscount% = P2SRV.GetGroupClassCount("Unit") For i% = 0 To clscount% - 1 clsname$ = P2SRV.GetGroupClassNames("Unit", i%) Next Set P2SRV = Nothing
```

## GetGroupCount

## Description

The object classes in PRO/II are organized into "groups". For example, the "Valve" class and the "Pump" class both belong to the "Unit" group. This method returns the total number of groups in PRO/II. To get the names of the groups, use the method GetGroupNames.

## Syntax

```
grpcount% = object.GetGroupCount
```

## Arguments

None.

## Return Value

The number of PRO/II object class groups.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize grpcount% = P2SRV.GetGroupCount For i% = 0 To grpcount% - 1 grpname$ = P2SRV.GetGroupNames(i%) Next Set P2SRV = Nothing
```

## GetGroupNames

## Description

The object classes in PRO/II are organized into "groups". For example, the "Valve" class and the "Pump" class both belong to the "Unit" group. The total number of groups can be obtained using the method GetGroupCount. This method can be used in a loop to get the individual group names. Then, using a specific group name, the client application can use the function GetGroupClassNames to get the list of all classes in a group. (Usually used in conjunction with GetGroupCount method) (The first element is specified using a value of zero for the index.)

## Syntax

```
grpname$ = object.GetGroupNames(index)
```

## Arguments

Index

## Return Value

The group name for specified index.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize grpcount% = P2SRV.GetGroupCount For i% = 0 To grpcount% - 1 grpname$ = P2SRV.GetGroupNames(i%) Next Set P2SRV = Nothing
```

## GetOption

## Description

Returns the value of an option in the PRO/II COM server. The recognized options are listed in the table:

The index of the group name to retrieve. Specify 0 to return the first group name.

| Option name           | Description                                                                                                                                                                                                                                                                                                                                                                               |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| "showInternalObjects" | Modifies the operation of GetObjectCount and GetObjectNames. By default these methods do not include objects internal to the PRO/II simulation. For diagnostic purposes, it is sometimes useful to access the attributes of these internal objects. If the option value is set to "1" then these methods will include the "internal" objects as part of the object count and object list. |
| "DoublePrecision"     | Specifies whether the COM Server will return floating point values in single precision or double precision. If the option value is set to "0" then single precision is used. If the value is set to "1" then double precision is used. The default is to use single precision, which is the behavior in version 7.1 and previous.                                                         |

## Syntax

value$ = object.GetOption(optionName)

## Arguments

optionName

## Return Value

Value of the option. The value is returned as a text string.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Value1$ = P2SRV.GetOption("showInternalObjects") Value2$ = P2SRV.GetOption("DoublePrecision") Set P2SRV = Nothing
```

Name of the option to be retrieved. The list of valid options is shown in the table.

## GetSecuritySeat

## Description

This acquires a software security seat so that subsequent calls to security-aware methods will not need to perform individual security operations.

This method can be used to improve performance. A method like CalculateStreamProps will acquire a security seat, perform the calculations, and then release the security seat. If the application needs to make many calls to security-aware methods, then it is more efficient to make one call to get the security and then make the multiple calls to the security-aware method.

## Syntax

retCode% = object.GetSecuritySeat(level)

## Arguments

level Use a value of 2 to request a PRO/II security license.

## Return Value

```
0 - no error
```

&lt;0 - security missing or improperly installed

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database) ' Get a security license (for better performance) retCode% = P2SRV.GetSecuritySeat(2) nStreams% = P2DB.GetObjectCount("Stream") For i% = 0 To (nStreams% - 1) objName$ = P2DB.GetObjectNames("Stream", i%) P2DB.CalculateStreamProps (objName$) Next
```

```
' Release the security license P2SRV.ReleaseSecuritySeat Set P2DB = Nothing Set P2SRV = Nothing
```

## Import

## Description

Imports the specified keyword file, creating a new simulation database. To open the generated database, use the OpenDatabase method.

## Syntax

retCode% = object.Import(dbName)

## Arguments

dbName The path and name of the keyword file.

## Return Value

```
<0 - security missing or improperly installed 1 - completed with no errors or warnings 2 - completed with warnings 3 - errors were generated 5 - specified keyword file was not found
```

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize p2KwdFile$ = "c:\SimSci\proii81\user\Applib\R3R.inp" retCode% = P2SRV.Import(p2KwdFile$) Set P2SRV = Nothing
```

## Initialize

## Description

Initializes the PRO/II COM Server. This method must be called before any other methods are invoked. To release (close) the server at the end of the application, set the object variable to "Nothing."

## Syntax

object.Initialize(config, schema, debug)

## Arguments

config Optional. The full path and name of the PRO/II initialization file. If not specified, then it will use the installation-time default read from the Windows Registry key

HKEY\_LOCAL\_MACHINE/Software/Simulation Sciences/PRO/II/x.y/Ini\_File", where "x.y" refers to the specific version of PRO/II being used (such as "8.3" or "9.0").

schema Optional. The name of the PRO/II schema file. This file contains the information on what classes and their attributes are available in the PRO/II database. If not specified, the value is read from the "config" file.

debug Optional.The name of the file in which to dump internal debug information. The amount of information is controlled by the DebugLevel property.

## Return Value

None.

## Example

## Using all defaults:

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize ... ' Shut down the COM Server Set P2SRV = Nothing
```

## Specifying the individual files

```
p2ConfigFile$ = "c:\SimSci\proii81\User\proii.ini" dbsSchemaFile$ = "c:\SimSci\proii81\System\Schema.sdf" p2DebugFile$ = "c:\SimSci\proii81\User\debug.txt" Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize p2ConfigFile$, _
```

```
dbsSchemaFile$, p2DebugFile$ ... ' Shut down the COM Server Set P2SRV = Nothing
```

## MsgText

## Description

Returns the text of an error, warning, or message in the internal message buffer.

## Syntax

```
text$ = object.MsgText(index)
```

## Arguments

index

## Return Value

The text string of the error, warning, or message.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) P2SRV.ClearMsgs ' Perform flash and display the results sResults$ = P2DB.FlashStream("1") MsgBox sResults$, vbOKOnly, "Flash Results" ' If there are errors or messages get them here nMsg% = P2SRV.MsgCount If nMsg% > 0 Then
```

The index of the message to retrieve. Specify a value of zero to retrieve the first message.

```
For i% = 0 To (nMsg% - 1) iCode% = P2SRV.MsgCode(i%) iSeverity% = P2SRV.MsgSeverity(i%) sMessage$ = P2SRV.MsgText(i%) Next End If Set P2DB = Nothing Set P2SRV = Nothing
```

## MsgCode

## Description

Returns the internal code for an error, warning, or message in the internal message buffer.

## Syntax

code% = object.MsgCode(index)

## Arguments

Index

## Return Value

The integer code for the error, warning, or message.

## Example

See MsgText.

## MsgSeverity

## Description

Returns the severity level for an error, warning, or message in the internal message buffer.

## Syntax

severity% = object.MsgSeverity(index)

## Arguments

index The index of the message code to retrieve. Specify a value of zero to retrieve the first code.

The index of the message severity to retrieve. Specify a value of zero to retrieve the first value.

## Return Value

The integer severity code for the error, warning, or message.

## Example

See MsgText.

## NewDatabase

## Description

Creates a new PRO/II simulation database. To close the database, set the object variable to Nothing.

## Syntax

Set P2DB = object.NewDatabase(dbname)

## Arguments

dbname The path and name of the database to create. Do not include the file extension.

## Return Value

A Database Object.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2NewDB$ = "c:\SimSci\proii81\User\MyNewDB" Set P2DB = P2SRV.NewDatabase(p2NewDB$) Set P2DB = Nothing Set P2SRV = Nothing
```

## OpenDatabase

## Description

Opens an existing PRO/II simulation database. To close the database, set the object variable to Nothing.

## Syntax

Set P2DB = object.OpenDatabase(dbname)

## Arguments

dbname The path and name of the database to open.

## Return Value

A Database Object.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Set P2DB = Nothing Set P2SRV = Nothing
```

## ReleaseSecuritySeat

## Description

Releases the software security seat previously acquired by a call to GetSecuritySeat.

## Syntax

## object.ReleaseSecuritySeat

## Arguments

None.

## Return Value

None.

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database)
```

```
' Get a security license (for better performance) retCode% = P2SRV.GetSecuritySeat(2) nStreams% = P2DB.GetObjectCount("Stream") For i% = 0 To (nStreams% - 1) objName$ = P2DB.GetObjectNames("Stream", i%) P2DB.CalculateStreamProps (objName$) Next ' Release the security license P2SRV.ReleaseSecuritySeat Set P2DB = Nothing Set P2SRV = Nothing
```

## RunCalcs

## Description

Solves the specified simulation.

An application should call CheckData before running the simulation.

## Syntax

retCode% = object.RunCalcs(dbName)

## Arguments

dbName Path and name of simulation database.

## Return Value

&lt;0 - security missing or improperly installed

1 - simulation solved with no errors or warnings

2 - simulation solved with warnings

3 - simulation solved with errors

4 - simulation not solved

5 - specified keyword file was not found

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\G3.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) retCode% = P2DB.CheckData Set P2DB = Nothing nMsg% = P2SRV.MsgCount If nMsg% > 0 Then For i% = 0 To (nMsg% - 1) sMessage$ = P2SRV.MsgText(i%) Next End If retCode% = P2SRV.RunCalcs(p2Database$) Set P2SRV = Nothing
```

## SetCallbackPtr

## Description

## Internal method reserved for future use.

## Syntax

Not applicable.

## Arguments

Not applicable.

## Return Value

Not applicable.

## Example

Not applicable.

## SetOption

## Description

Sets the value of an option in the PRO/II COM server. The recognized options are listed in the table:

| Option name           | Description                                                                                                                                                                                                                                                                                                                                                                               |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| "showInternalObjects" | Modifies the operation of GetObjectCount and GetObjectNames. By default these methods do not include objects internal to the PRO/II simulation. For diagnostic purposes, it is sometimes useful to access the attributes of these internal objects. If the option value is set to "1" then these methods will include the "internal" objects as part of the object count and object list. |
| "DoublePrecision"     | Specifies whether the COM Server will return floating point values in single precision or double precision. If the option value is set to "0" then single precision is used. If the value is set to "1" then double precision is used. The default is to use single precision, which is the behavior in version 7.1 and previous.                                                         |

## Syntax

retCode% = object.SetOption(optionName, optionValue)

## Arguments

optionName

optionValue Name of the option.

The new value of the option, specified as a text string.

## Return Value

0 - no error

1 - optionName is not recognized

## Example

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize retCode% = P2SRV.SetOption("showInternalObjects", "1")
```

```
retCode% = P2SRV.SetOption("DoublePrecision", "1") Set P2SRV = Nothing
```

## Unload

## Description

Shuts down the database access features of the PRO/II COM Server in preparation for RunCalcs or GenerateReport. This method is automatically performed when setting the Server object to Nothing at the end of the application.

Note: This method is deprecated starting with version 7.1.

## Syntax

object.Unload

## Arguments

None.

## Return Value

None.

## Example

```
Dim P2SRV As Object
```

```
Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize ' PVSRV.Unload is automatically called as part of ' the next statement Set P2SRV = Nothing
```

## PRZFileConversion

## Description

File conversion from an older version to a higher version.

## Syntax

object.PRZFileConversion (dbName)

## Arguments

dbName The path and name of the prz file.

## Example

```
Dim P2SRV As Object p2progid = "SimSciDbs.Database.90" p2path = "c:\SimSci\proii90" p2ini = "proii.ini" dbsSchemaFile = p2path & "\System\Schema.sdf" p2ConfigFile = p2path & "\User\" & p2ini p2Database = p2path & "\user\g3.prz" WScript.echo "Start PRO/II COM server using progid '" & p2progid & "'" set P2SRV = CreateObject(p2progid) P2SRV.Initialize p2ConfigFile, dbsSchemaFile, "" WScript.echo "Convert database "& p2Database P2SRV.PRZFileConversion(p2Database) WScript.echo "Open database "& p2Database set P2DB = P2SRV.OpenDatabase(p2Database) WScript.echo " Free object from memory" set P2OBJ = nothing WScript.echo "Close database" set P2DB = nothing WScript.echo "Shut down PRO/II COM server" set P2SRV = nothing
```
