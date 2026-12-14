# 7 COM Server Examples

> Source: `Dbsguide.pdf`; original PDF pages 33-46. Docling detected 3 table(s) in this section.

## 7 COM Server Examples

## 7.1 Introduction

This section contains several complete examples demonstrating various features of the PRO/II COM Server. Each example is a complete Visual Basic application and can be used as a template or example for more complex applications.

## 7.2 Accessing Calculated Stream Conditions

This example extends the example in Chapter 5, "Writing Applications in Different Languages" by adding unit-of-measure processing. The method ConvertValue is used to convert values from PRO/II internal units-of-measure to output units. GetUOMString is used to generate the display text.

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Set P2OBJ = P2DB.ActivateObject("Stream", "1") dTemp = P2OBJ.GetAttribute("Temperature") dPres = P2OBJ.GetAttribute("Pressure") dRate = P2OBJ.GetAttribute("TotalMolarRate") dTemp2 = P2DB.ConvertValue(dTemp, "TEMP", "internal", "output") dPres2 = P2DB.ConvertValue(dPres, "PRES", "internal", "output") dRate2 = P2DB.ConvertValue(dRate, "MRAT", "internal", "output") uomT = P2DB.GetUOMString("TEMP", "output") uomP = P2DB.GetUOMString("PRES", "output") uomR = P2DB.GetUOMString("MRAT", "output") MsgBox "Temperature = " & dTemp2 & " " & uomT, vbOKOnly, "Temperature" MsgBox "Pressure = " & dPres2 & " " & uomP, vbOKOnly, "Pressure" MsgBox "Flowrate = " & dRate2 & " " & uomR, vbOKOnly, "Flowrate" Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```

## 7.3 Calculating Stream Properties

A common task for an application using the PRO/II COM Server is to retrieve stream data from a calculated run for transfer to a datasheet or another application. This section describes where this stream data is stored.

The process conditions and properties for a particular stream are distributed among the stream data classes listed in the following table.

| Table 4: Process conditions and properties - Class   | Table 4: Process conditions and properties - Attributes                                                             |
|------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| StreamIn                                             | User-input stream data.                                                                                             |
| Stream                                               | Calculated stream conditions: temperature, pressure, phase fractions, molar flowrate, and component mole fractions. |
| SrBulkProp                                           | Bulk stream properties: total, liquid, and vapor phases.                                                            |
| SrDecProp                                            | Properties for the decanted stream (excluding water, applies for those thermodynamic methods that decant water).    |
| SrRefProp                                            | Refinery inspection properties.                                                                                     |
| StreamLLE                                            | Properties for L1 and L2 liquid phases.                                                                             |

The following table outlines the common stream properties desired and which object they are located in.

| Table 5: Common stream properties - Stream Property   | Table 5: Common stream properties - Object They Are Located In:                                                                                                                                                                                                                                                                |
|-------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Composition                                           | Compositions of the overall stream; the liquid and vapor phases are stored in the Stream object class.                                                                                                                                                                                                                         |
| Common Properties                                     | Common stream properties such as temperature, pressure, flowrate, critical properties, and enthalpy are stored for each phase in the SrBulkProp and SrDecProp object classes.                                                                                                                                                  |
| Transport Properties                                  | Transport properties (viscosity, thermal conductivity, and liquid surface tension) will only be calculated if the thermodynamic data was configured with a transport property calculation method. Only then will these properties will be calculated for each phase and stored in the SrBulkProp and SrDecProp object classes. |
| Refinery Properties                                   | Common refinery properties such as TVP and RVP are calculated for the various phases and stored in the SrBulkProp object class.                                                                                                                                                                                                |
| Refinery Inspection Properties                        | Will only be calculated if the appropriate methods have been selected in the thermodynamic data section. Only then will these properties be calculated for the bulk phase and stored in the SrRefProp object class.                                                                                                            |

When PRO/II solves a flowsheet, it uses the information in the StreamIn class and process flowsheet conditions to calculate and store the attributes of the "Stream" class. The data for the other classes is not automatically calculated for reasons of efficiency. That information must be calculated and stored by calling the CalculateStreamProps method.

To determine if the stream properties have been calculated, check to see if the "SrBulkProp" object exists. If not, then call CalculateStreamProps. The following example code demonstrates the procedure:

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object
```

```
p2Database$ = "c:\SimSci\proii81\user\applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) ' Get a security license (for better performance) retCode = P2SRV.GetSecuritySeat(2) ' Have the stream properties been calculated? If Not P2DB.ObjectExists("SrBulkProp", "1") Then ' Properties have not been calculated. ' Calculate them now. P2DB.CalculateStreamProps ("1") End If ' Load the SrBulkProp object and read the properties Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("SrBulkProp", "1") dBulkMW = P2OBJ.GetAttribute("BulkMwOfPhase") Set P2OBJ = Nothing ' Release the security license P2SRV.ReleaseSecuritySeat Set P2DB = Nothing Set P2SRV = Nothing Note
```

Some stream properties are not directly available as individual attributes in the database, but they can be calculated from attributes that are available. For instance, to calculate the total mass flowrate of a stream:

```
Set P2STREAM = P2DB.ActivateObject("Stream","1") Set P2BULK = P2DB.ActivateObject("SrBulkProp","1") MoleRate = P2STREAM.GetAttribute("TotalMolarRate") InertRate = P2STREAM.GetAttribute("InertWeightRate") MolecWt = P2BULK.GetAttribute("BulkMwOfPhase") TotalWtRate = MoleRate * MolecWt + InertRate Set P2STREAM = Nothing Set P2BULK = Nothing
```

For a list of the specific attributes available in each stream class, consult the PRO/II Com Server Reference Guide.

## 7.4 Accessing Calculated Column Data

Input data for a distillation column is stored in the ColumnIn object. Calculated data is stored in the Column object. Tray-by-tray properties can be retrieved using one of the two methods:

## TrayProp object

A predefined list of common tray-by-tray properties is available in the TrayProp object. This object is created by calling the CalculateUnitProps method for the desired column.

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) ' Ensure that merged column results have been ' copied back to original column/sidestrippers. P2DB.TowerBurst ' Have the tray-by-tray properties been calculated? If Not P2DB.ObjectExists("TrayProp", "COL1") Then ' Properties have not been calculated. ' Calculate them now. P2DB.CalculateUnitProps ("COL1") End If uomLD$ = P2DB.GetUOMString("LDEN", "output") uomVD$ = P2DB.GetUOMString("VDEN", "output") Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("TrayProp", "COL1") dLDens = P2OBJ.GetAttribute("WetLiqActDensity", -1) dVDens = P2OBJ.GetAttribute("WetVapActDensity", -1) For i = LBound(dLDens) To UBound(dLDens) dLDens2 = P2DB.ConvertValue(dLDens(i), "LDEN", _ "internal", "output") dVDens2 = P2DB.ConvertValue(dVDens(i), "VDEN", _ "internal", "output") MsgBox "Tray " & i + 1 & ", LiqDens=" & dLDens2 & " (" & _ uomLD$ & "), VapDens=" & dVDens2 & " (" & uomVD$ & ")", _ vbOKOnly, "Tray Property" Next Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```

Refer to the PRO/II Com Server Reference Guide or a list of supported properties.

## CopyTrayToStream method

To calculate additional tray-by-tray properties not provided by the TrayProp object, an application could copy the tray temperature, pressure, and composition to a temporary stream, and then call the CalculateStreamProps on the resulting stream. By proceeding tray-by-tray down the column an application can generate profiles for any stream property.

## The following example illustrates the technique:

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize
```

```
Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) ' Ensure that merged column results have been ' copied back to original column/sidestrippers. P2DB.TowerBurst Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("Column", "COL1") nTrays = P2OBJ.GetAttribute("NumberOfTrays") Set P2OBJ = Nothing ' Create temporary stream tmpStream$ = "TMPSTR" Set P2OBJ = P2DB.CreateObject("Stream", tmpStream$) Set P2OBJ = Nothing P2SRV.GetSecuritySeat (2) Dim P2OBJ1 As Object Dim P2OBJ2 As Object Dim retCode As Boolean For i% = 1 To nTrays retCode = P2DB.CopyTrayToStream( _"COL1", i%, 0, 0, 1, tmpStream$) retCode = P2DB.CalculateStreamProps(tmpStream$) Set P2OBJ1 = P2DB.ActivateObject("Stream", tmpStream$) Set P2OBJ2 = P2DB.ActivateObject("SrBulkProp", tmpStream$) dTemp = P2OBJ1.GetAttribute("Temperature") dTotRate = P2OBJ1.GetAttribute("TotalMolarRate") dLDens = P2OBJ2.GetAttribute("LiqDensityAct") dVDens = P2OBJ2.GetAttribute("VapDensityAct") Set P2OBJ1 = Nothing Set P2OBJ2 = Nothing Next P2SRV.ReleaseSecuritySeat ' Delete temporary stream P2DB.DeleteObject "Stream", tmpStream$ Set P2DB = Nothing Set P2SRV = Nothing
```

## 7.5 Invoking an Excel macro from the PRO/II GUI

A COM application that is implemented as an Excel spreadsheet macro can be hooked into the PRO/II PROVISION GUI and invoked from the menu. This requires two steps:

1. Modify the spreadsheet macro to implement communication with the PRO/II PROVISION GUI
2. Modify the PRO/II initialization file (proii.ini) to add the new macro into the menu selections

To communicate with the PRO/II GUI, the spreadsheet macro must invoke a small set of Dynamic Data Exchange( DDE) commands. These commands are used to get information from the active session of PRO/II, including which icon is selected on the flowsheet and which simulation database is open. The specific steps are:

1. Use Visual Basic's command DDEInitiate to open up a DDE channel. Use the application "PROVISION" and the topic "PFDInfo"
2. Use Visual Basic's DDERequest command to request the following data: "INIFile" and "TempDbFile"
3. Start the PRO/II COM Server and initialize it using the information from INIFile
4. Open the simulation database file specified by the PRO/II PROVISION GUI and requested in step 2 using "TempDbFile"
5. Activate an object
6. Read/write attributes including Unit-of-Measure conversion
7. Commit, if necessary, and free the object
8. Close the database
9. Shut down the Database Server
10. Notify the PRO/II PROVISION GUI that the spreadsheet macro has completed its operations. To do this, use the DDERequest command to send the "IAmDone" message. This message tells the PRO/II GUI that it can reopen the temporary database
11. Use Visual Basic's command DDETerminate to close the DDE channel

Steps 1, 2, 10, and 11 are the additional tasks that must be performed.

While a spreadsheet tool is running, the PRO/II PROVISION GUI acts as a DDE Server with the application name "PROVISION" and the topic "PFDInfo". Once a DDE channel has been established, there are several data items that the spreadsheet macro can request:

## Table 6: Data items and its description

| Data Item         | Description                                                                                                                                                                                                                                                                        |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| OptionData        | Additional data included with the macro specification in the initialization file (proii.ini)                                                                                                                                                                                       |
| INIFile           | Path and name of the PRO/II initialization file (proii.ini)                                                                                                                                                                                                                        |
| DbFile            | Path and name of the permanent database                                                                                                                                                                                                                                            |
| TempDbFile        | Path and name of the temporary database actually being used by the PRO/II PROVISION GUI. The PRO/II GUI always creates and operates on a temporary simulation database while it is active. The permanent database is not modified until the user selects File/Save or File/Save As |
| FirstSelectedItem | Object name and object type of the first selected item on the flowsheet. Returned as a two-element array.                                                                                                                                                                          |
| NextSelectedItem  | Object name and object type of the next selected item on the flowsheet. Returned as a two-element array.                                                                                                                                                                           |

Before the spreadsheet macro is invoked from the PRO/II GUI, PRO/II closes the temporary database to allow the spreadsheet macro read/write access to the data. When the spreadsheet macro is complete, it must notify the PRO/II PROVISION GUI that its operations are complete and that PRO/II can safely reopen the temporary database. This is done by sending the DDE command "IAmDone" to the PRO/II PROVISION GUI.

This sample Excel Macro to demonstrates the process:

```
Sub ShowStream() ' Open up a DDE channel to PRO/II to get information iChannel = Application.DDEInitiate("PVISION", "PFDInfo") If IsError(iChannel) Then Exit Sub End If ' Data from a DDE Request comes back as an array and must ' be put into a Variant variable. ' Get the name of the initialization file. DDEData = Application.DDERequest(iChannel, "INIFile") sINIFile = "" If Not IsError(DDEData) Then sINIFile = DDEData(1) End If ' Get the name of the temporary database file being
```

```
' used by PRO/II. DDEData = Application.DDERequest(iChannel, "TempDbFile") sDataFile = "" If Not IsError(DDEData) Then sDataFile = DDEData(1) End If ' Get the name of the selected stream on the PFD. DDEData = Application.DDERequest(iChannel, "FirstSelectedItem") sItemName = "" sItemType = "" If Not IsError(DDEData) Then sItemName = DDEData(1) sItemType = DDEData(2) End If ' Initialize the Database Server. Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize sINIFile ' Open the PRO/II Database. ' It is assumed that PRO/II has already closed the database. Dim P2DB As Object Set P2DB = P2SRV.OpenDatabase(sDataFile) Set P2OBJ = P2DB.ActivateObject("Stream", sItemName) dTemp = P2OBJ.GetAttribute("Temperature") MsgBox "Temperature ="&dTemp, vbOKOnly, _ "Temperature of Stream"&sItemName Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing ' Close the DDE channel Application.DDEExecute iChannel, "IAmDone" Application.DDETerminate (iChannel) End Sub
```

After the spreadsheet macro has been modified, it can be added as a menu option into the PRO/II PROVISION interface. To do so, modify the PRO/II initialization file "proii.ini":

1. Start up an ASCII editor (Notepad, PFE, or WordPad) and open the initialization file (proii.ini)
2. Locate the [Spreadsheet] section, update the Number= parameter, and add a new "snnn=" line to the section:

```
[Spreadsheet] Number=4 s000=... s001=... s002=...
```

```
s003=menu_bar_text,xls_filename,macro_name,extra_info
```

## Where:

snnn is the spreadsheet number beginning with 's' and using a 3-digit number with leading zeros. (Use s000= for the first menu item.)

menu\_bar\_text is the text that goes in the PROVISION menu bar under Tools/Spreadsheet. Place an ampersand (&amp;) in front of the character to be underlined.

xls\_filename is the name of the file in which you macro is located (a *.xls or *.xla file).

macro\_name is the name of the macro that is actually going to run.

extra\_info is any extra information you want to be available. In the supplied examples, this is used to identify the spreadsheet template file that will be used as the basis of the reports.

3. Save the file and close the editor

At this point, PRO/II can be restarted and the new item will appear in the "Tools / Spreadsheet" menu.

## 7.6 Performing a Flash Calculation

## Flash Calculation on an Existing Stream

Use the FlashStream method to perform a flash calculation on an existing stream in a flowsheet. The stream must have all input data defined and the thermodynamic method to be used must be specified.

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) P2SRV.ClearMsgs sResults$ = P2DB.FlashStream("1") MsgBox sResults$, vbOKOnly, "Flash Results" nMsg% = P2SRV.MsgCount If nMsg% > 0 Then For i% = 0 To (nMsg% - 1) sMessage$ = P2SRV.MsgText(i%) Next End If Set P2DB = Nothing
```

```
Set P2SRV = Nothing
```

## Flash Calculation on a New Stream

A PRO/II COM Server application can also create a new database, define components and thermodynamic data, define a new stream, and perform a flash calculation on that new stream. The following example demonstrates this approach:

```
Sub Main() Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize ' Create the new database Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\TestFlash" Set P2DB = P2SRV.NewDatabase(p2Database$) ' Define the components and mole fractions to be added CompNames = Array("NITRIC", "N2") CompFracs = Array(0.998, 0.002) ' Create all the components in the new database iPrint% = 0 For i% = LBound(CompNames) To UBound(CompNames) iPrint% = iPrint% + 1 CreateComponent P2DB, CompNames(i%), iPrint% Next P2DB.BuildCompCalc ' Define the thermodynamic system in the new database CreateThermo P2DB, "PR01", 102, 1 ' Create the new stream strmName$ = "S1" Set P2OBJ = P2DB.CreateObject("Stream", strmName$) P2OBJ.Commit True Set P2OBJ = Nothing Set P2OBJ = P2DB.CreateObject("StreamIn", strmName$) P2OBJ.PutAttribute 1, "NoCheckBasisFlag" P2OBJ.PutAttribute 1, "CompositionBasisFlag" P2OBJ.PutAttribute "", "CompositionDimenUnit" ' Store the stream composition nComp% = UBound(CompNames) - LBound(CompNames) + 1 P2OBJ.PutAttribute nComp%, "CompVectorDimension" P2OBJ.PutAttribute nComp%, "ComponentInputCount" iIndex% = 0 For i% = LBound(CompNames) To UBound(CompNames) P2OBJ.PutAttribute CompNames(i%), "ComponentID", iIndex% P2OBJ.PutAttribute CompFracs(i%), "Composition", iIndex% iIndex% = iIndex% + 1 Next
```

```
' Store the stream process conditions Data = P2DB.ConvertValue(100#, "TEMP", "input", "internal") P2OBJ.PutAttribute Data, "Temperature" Data = P2DB.ConvertValue(14.7, "PRES", "input", "internal") P2OBJ.PutAttribute Data, "Pressure" P2OBJ.PutAttribute 0, "StrmTempPressFlg" P2OBJ.PutAttribute 0, "InputPhaseFlag" P2OBJ.PutAttribute 0, "PhaseBasisFlag" P2OBJ.PutAttribute 1, "LiqFracBasisFlag" P2OBJ.PutAttribute 1, "LfracBasisFlag" P2OBJ.PutAttribute 1, "StrmLiqFracFlg" Data = P2DB.ConvertValue(100#, "MRAT", "input", "internal") P2OBJ.PutAttribute Data, "TotalRate" P2OBJ.PutAttribute 1, "RateBasisFlag" P2OBJ.PutAttribute 1, "StreamTypeFlag" P2OBJ.PutAttribute 0, "StrmCompRateFlg" P2OBJ.Commit 1 Set P2OBJ = Nothing ' Perform the Flash Calculation on the stream P2SRV.ClearMsgs sResults$ = P2DB.FlashStream(strmName$) MsgBox sResults$, vbOKOnly, "Flash Results" ' If there are errors then get the error messages nMsg% = P2SRV.MsgCount If nMsg% > 0 Then For i% = 0 To (nMsg% - 1) sMessage$ = P2SRV.MsgText(i%) Next End If Set P2DB = Nothing Set P2SRV = Nothing ' End of main routine End Sub ' Subroutine to create a component in the database Sub CreateComponent(P2DB As Object, cmpID As Variant, _ iPrint As Integer) iMiss = -2111111111 Set P2OBJ = P2DB.CreateObject("CompIn", cmpID) P2OBJ.PutAttribute 2, "InputLibDataFlag" P2OBJ.PutAttribute 100, "ComponentTypeIn" P2OBJ.PutAttribute 1, "ComponentSubType" P2OBJ.PutAttribute cmpID, "ComponentLibIdIn" P2OBJ.PutAttribute iMiss, "PhaseIn" P2OBJ.PutAttribute iPrint, "PrintNumber" P2OBJ.PutAttribute "PROCESS", "BankSearchOrderIn", 0 P2OBJ.PutAttribute "SIMSCI", "BankSearchOrderIn", 1 P2OBJ.Commit True Set P2OBJ = Nothing End Sub
```

- ' Subroutine to create a thermodynamic system in the database

```
Sub CreateThermo(P2DB As Object, thID As String, _ thCode As Integer, isDefault As Integer) Set P2OBJ = P2DB.CreateObject("ThermoSet", thID) P2OBJ.PutAttribute 1, "VLLEFlagInpt" P2OBJ.PutAttribute thCode, "SystemFlagInpt" P2OBJ.GetThermoDefaults P2OBJ.Commit False P2OBJ.PutAttribute 0, "KvalLLEDataFlg" P2OBJ.PutAttribute 1, "LiqEnthDataFlg" P2OBJ.PutAttribute 1, "VapEnthDataFlg" P2OBJ.PutAttribute 0, "LiqDensDataFlg" P2OBJ.PutAttribute 1, "VapDensDataFlg" P2OBJ.PutAttribute 0, "VapPhiDataFlg" P2OBJ.PutAttribute 1, "LiqEntrDataFlg" P2OBJ.PutAttribute 1, "VapEntrDataFlg" P2OBJ.Commit True Set P2OBJ = Nothing If isDefault = 1 Then Set P2OBJ = P2DB.ActivateObject("ThermoGlob", " ") P2OBJ.PutAttribute thID, "DfltMethInp" P2OBJ.Commit True Set P2OBJ = Nothing End If End Sub
```

## 7.7 Flash Drum Outlet Conditions

This example demonstrates the procedure for retrieving the outlet conditions of a flash drum unit operation.

PRO/II uses "internal" streams for storing intermediate results. Internal streams are objects with a name that begins with a "$" sign. These streams are normally not included in the list of stream objects retrieved with the GetObjectNames method.

Internal streams are used to store the outlet conditions of many unit operations before the outlet products are split into the individual vapor, liquid, and decant water products. To access the internal stream representing the overall outlet conditions, use the "MergedProduct" attribute. Using this name, an application can load the internal stream into memory and access the outlet conditions like any other stream object.

This example reads the outlet conditions from the "MergedProduct" of the Flash "FL1" unit operation of the R3R application.

```
Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) Set P2OBJ = P2DB.ActivateObject("Flash", "FL1")
```

```
MergedProduct$ = P2OBJ.GetAttribute("MergedProduct") Set P2OBJ = Nothing Set P2OBJ = P2DB.ActivateObject("Stream", MergedProduct$) dTemp = P2OBJ.GetAttribute("Temperature") dPres = P2OBJ.GetAttribute("Pressure") dRate = P2OBJ.GetAttribute("TotalMolarRate") dTemp2 = P2DB.ConvertValue(dTemp, "TEMP", "internal", "output") dPres2 = P2DB.ConvertValue(dPres, "PRES", "internal", "output") dRate2 = P2DB.ConvertValue(dRate, "MRAT", "internal", "output") uomT = P2DB.GetUOMString("TEMP", "output") uomP = P2DB.GetUOMString("PRES", "output") uomR = P2DB.GetUOMString("MRAT", "output") MsgBox "Temperature = " & dTemp2 & " " & uomT, vbOKOnly, "Temperature" MsgBox "Pressure = " & dPres2 & " " & uomP, vbOKOnly, "Pressure" MsgBox "Flowrate = " & dRate2 & " " & uomR, vbOKOnly, "Flowrate" Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```
