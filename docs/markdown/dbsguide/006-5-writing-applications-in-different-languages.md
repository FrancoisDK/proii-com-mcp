# 5 Writing Applications in Different Languages

> Source: `Dbsguide.pdf`; original PDF pages 21-25. Docling detected 0 table(s) in this section.

## 5 Writing Applications in Different Languages

This section shows how all the steps of a COM application described previously work together to form a complete application. A sample application will be presented and its implementation demonstrated in several programming languages.

## 5.1 Description of Example

The example application uses the "R3R" example from the PRO/II Application Library. It opens R3R.prz and reads the stream temperature, pressure, and composition from stream "1". This example application does not modify any data or rerun the flowsheet.

## 5.2 Visual Basic 6.0 Implementation

Visual Basic is the macro language of Microsoft Office, including Microsoft Excel. It is also available as part of Microsoft Visual Studio to develop standalone Windows applications. In the Visual Basic language, COM objects such as the PRO/II COM Server can be accessed and manipulated using the "Object" data type.

```
' Read and display simple stream data in Visual Basic Dim P2SRV As Object Set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$) ' Get component names Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("CompCalc", "CompCalc") compNames = P2OBJ.GetAttribute("ComponentId", -1) Set P2OBJ = Nothing ' Load stream into memory Set P2OBJ = P2DB.ActivateObject("Stream", "1") ' Get stream attributes dTemp = P2OBJ.GetAttribute("Temperature") dPres = P2OBJ.GetAttribute("Pressure") dRate = P2OBJ.GetAttribute("TotalMolarRate") dFracArray = P2OBJ.GetAttribute("TotalComposition", -1) MsgBox "Temperature = " & dTemp & " K", vbOKOnly, "Attributes" MsgBox "Pressure = " & dPres & " kPa", vbOKOnly, "Attributes" MsgBox "Molar Rate = " & dRate & " kg-mol/sec", _ vbOKOnly, "Attributes" For i% = LBound(dFrac) To UBound(dFrac)
```

```
MsgBox"Fraction("&compNames(i%)&")="& _
```

```
dFracArray(i%),vbOKOnly, "Attributes" Next
```

```
Set P2OBJ = Nothing Set P2DB = Nothing Set P2SRV = Nothing
```

## 5.3 C++ Implementation

This implementation in C++ uses the COM compiler support that is built into the Microsoft C++ compiler. Microsoft adds a new preprocessor directive #import that can directly read the type library information and generate the required header files and smart pointer object classes. This feature makes COM programming in C++ similar to Visual Basic.

```
// Read and display simple stream data using C++ // with Microsoft C++ COM compiler extensions. #include "stdafx.h" #include <string> #include <iostream> #include "atlbase.h" // Note: you must specify the full path to p2oledbs.exe // in the import statement - or - // set the "include" path for this project by selecting the // menu option "Project / Settings / C++ / Category:Preprocessor / // Additional include directories:" #import "C:\\SIMSCI\\PROII93\\Bin\\p2oledbs.exe" no_namespace using namespace std; int main(int argc, char* argv[]) { USES_CONVERSION; CoInitialize(0); string sP2ProgID("SimSciDbs.Database.92"); string sP2Path("c:\\simsci\\proii93"); string sP2Database = sP2Path + "\\user\\a1.prz"; // Start the PRO/II COM Server // IServerPtr defined in the "*.tlh" file generated // by the #import directive // IServerPtr is really a _com_ptr_t smart pointer // which is defined in the Microsft header files // comdef.h and comip.h IServerPtr pP2Server; cout << "Start PRO/II COM Server using progid "<< sP2ProgID << endl; pP2Server = 0; CLSID clsid; ::CLSIDFromProgID(A2W(sP2ProgID.c_str()), &clsid); CoInitialize(NULL); HRESULT hr = CoCreateInstance(clsid, NULL, CLSCTX_LOCAL_SERVER, __uuidof(IDispatch),(void**)&pP2Server); // Initialize the server. The arguments are optional, // therefore we use empty VARIANTs. // The _variant_t data type is a wrapper class defined // in the Microsoft header file comutil.h _variant_t vConfigFile;
```

```
_variant_t vSchemaFile; _variant_t vDebugFile; pP2Server->Initialize(vConfigFile, vSchemaFile, vDebugFile); // Open up the PRO/II Database cout << "Open database " << sP2Database << endl; IDatabasePtr pP2Database; IDispatchPtr pDispatch = pP2Server->OpenDatabase(sP2Database.c_str()); hr = pDispatch->QueryInterface(__uuidof(IDispatch),(void**)&pP2Database); // Get component names IDatabaseObjectPtr pP2Obj; _variant_t vIndex = ((long) -1); _variant_t vCompNames; pDispatch = pP2Database->ActivateObject( (LPCSTR)"CompCalc", (LPCSTR)"CompCalc" ); if(pDispatch != 0) { hr = pDispatch->QueryInterface(__uuidof(IDispatch),(void**)&pP2Obj); } // GetAttribute returns a SAFEARRAY of VARIANTS containing // BSTR values vCompNames = pP2Obj->GetAttribute("ComponentId", vIndex); pP2Obj.Release(); vIndex.Clear(); // Load stream into memory. vIndex.vt = VT_R8; pDispatch = pP2Database->ActivateObject((LPCSTR)"Stream", (LPCSTR)"1"); if(pDispatch != 0) { hr = pDispatch->QueryInterface(__uuidof(IDispatch),(void**)&pP2Obj); } // Get attributes _variant_t vTemp = pP2Obj->GetAttribute("Temperature", vIndex); _variant_t vPres = pP2Obj->GetAttribute("Pressure", vIndex); _variant_t vRate= pP2Obj->GetAttribute("TotalMolarRate",vIndex); vIndex = ((long) -1); // GetAttribute returns a SAFEARRAY of VARIANTS containing 'double' // values _variant_t vFrac=pP2Obj->GetAttribute("TotalComposition", vIndex); cout <<"Temperature= " << (double) vTemp <<" K" << endl; cout <<"Pressure = " << (double) vPres <<" kPa" << endl; cout <<"Flowrate = " << (double) vRate <<" kg-mol/sec"<< endl; VARIANT vName; VARIANT vFracElement; VariantInit(&vName); VariantInit(&vFrac); long lStart, lEnd, lIndex; hr = SafeArrayGetLBound(vFrac.parray, 1, &lStart); hr = SafeArrayGetUBound(vFrac.parray, 1, &lEnd); for (lIndex=lStart; lIndex<=lEnd; lIndex++) { SafeArrayGetElement(vCompNames.parray, &lIndex, &vName); cout<<"Fraction("<<_com_util::ConvertBSTRToString(vName.bstrVal)<<")= "; SafeArrayGetElement(vFrac.parray, &lIndex, &vFracElement); cout << vFracElement.dblVal << endl; }
```

```
// Release the stream object pointer. cout << "Free stream object" << endl; pP2Obj.Release(); // Release the database pointer, which closes the database. cout << "Close database" << endl; pP2Database.Release(); // Release the server pointer, which shuts down the // P20LEDBS server cout << "Shut down server" << endl; pP2Server.Release(); CoUninitialize(); return 0; }
```

## 5.4 VB Script Implementation

VBScript is a simplified version of Visual Basic that is often used for simple scripting in Internet Explorer.

```
' Read and display simple stream data using VBScript ' To run, use the 'cscript.exe' program at the Command Prompt WScript.echo "Start PRO/II COM server" set P2SRV = CreateObject("SimSciDbs.Database.81") P2SRV.Initialize p2Database = "c:\SimSci\proii81\user\Applib\R3R.prz" WScript.echo "Open database " & p2Database set P2DB = P2SRV.OpenDatabase(p2Database) WScript.echo "Get component names" set P2OBJ = P2DB.ActivateObject("CompCalc", "CompCalc") compNames = P2OBJ.GetAttribute("ComponentId", -1) set P2OBJ = nothing WScript.echo "Activate Stream '1'" set P2OBJ = P2DB.ActivateObject("Stream", "1") dTemp = P2OBJ.GetAttribute("Temperature") dPres = P2OBJ.GetAttribute("Pressure") dRate = P2OBJ.GetAttribute("TotalMolarRate") dFrac = P2OBJ.GetAttribute("TotalComposition", -1) WScript.echo " Temperature = " & dTemp & " K" WScript.echo " Pressure = " & dPres & " kPa" WScript.echo " Molar Rate = " & dRate & " kg-mol/sec" for i = LBound(dFrac) to UBound(dFrac) WScript.echo " Fraction(" & compNames(i) & ") = " & dFrac(i) next WScript.echo " Free object from memory" set P2OBJ = nothing WScript.echo "Close database"
```

```
set P2DB = nothing
```

To run a VBScript program, open a Command Prompt window and use the

```
WScript.echo "Shut down PRO/II COM server" set P2SRV = nothing "cscript.exe" program:
```

```
cscript myscript.vbs
```

## 5.5 VB DOTNET Implementation

This implementation in VB DOTNET uses the COM compiler support that is built into the Microsoft VB DOTNET compiler. This is similar Visual Basic and should be compiled through Visual Studio.

```
Module Module1 Sub Main() Dim P2SRV As Object P2SRV = CreateObject("SimSciDbs.Database.101") P2SRV.Initialize() Dim P2DB As Object Dim p2Database As String p2Database = "C:\\Users\\xxx\\Documents\\Simsci\\PROIIxx\\a1.prz" P2DB = P2SRV.OpenDatabase(p2Database) ' Get component names Dim P2OBJ As Object P2OBJ = P2DB.ActivateObject("CompCalc", "CompCalc") Dim compNames As Array compNames = P2OBJ.GetAttribute("ComponentId", -1) P2OBJ = Nothing P2OBJ = P2DB.ActivateObject("Stream", "1") Dim dTemp, dPres, dRate As Double Dim dFracArray As Array dTemp = P2OBJ.GetAttribute("Temperature") dPres = P2OBJ.GetAttribute("Pressure") dRate = P2OBJ.GetAttribute("TotalMolarRate") dFracArray = P2OBJ.GetAttribute("TotalComposition", -1) MsgBox("Temperature = " & dTemp & " K", vbOKOnly, "Attributes") MsgBox("Pressure = " & dPres & " kPa", vbOKOnly, "Attributes") MsgBox("Molar Rate = " & dRate & " kg-mol/sec", _ vbOKOnly, "Attributes") For i% = LBound(dFracArray) To UBound(dFracArray) MsgBox("Fraction(" & compNames(i%) & ")=" & _ dFracArray(i%), vbOKOnly, "Attributes") Next P2OBJ = Nothing P2DB = Nothing P2SRV = Nothing End Sub End Module
```
