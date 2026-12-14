# 4 Basic Operations

> Source: `Dbsguide.pdf`; original PDF pages 15-20. Docling detected 1 table(s) in this section.

## 4 Basic Operations

## 4.1 Outline of a COM Server Application

A PRO/II COM application performs the following basic steps:

1. Start the PRO/II COM Server
2. Open a database
3. Load a data object into memory
4. Read/write attributes (performing Units-of-Measure conversion if required)
5. Save the data object back to the database (if it was modified) and free the object
6. Close the database
7. Shut down the PRO/II COM Server

These seven steps are performed using three types of objects provided by the PRO/II COM Server as outlined below.

Server Object: This is the main server object and is used to initialize and manage interaction with the PRO/II COM Server.

Database Object: This object is used to interact with a specific simulation database.

<!-- image -->

The PRO/II COM Server can open only one database at a time.

Data Object: Each "data object" is used to interact with a specific object in PRO/II: components, thermodynamic systems, streams, and unit operations. Data are read from and written to these objects using the GetAttribute and PutAttribute methods.

For more information on each of these objects, refer to the PRO/II COM Server Reference Guide.

The basic sequence of operations for an application using the PRO/II COM Server is shown in Figure 2.

Figure 2. COM Application Program Flow

<!-- image -->

The following sections describe each of these steps in more detail. The examples are illustrated using the Visual Basic language.

## 4.2 Start the PRO/II COM Server

The first step that must be performed by a PRO/II COM Application is to create and initialize the PRO/II COM Server. To create the "Server Object", use the language-specific method, which creates a COM object. In Visual Basic, the required code is:

```
Dim P2SRV as Object Set P2SRV = CreateObject("SimSciDbs.Database.81") ...
```

Where "SimSciDbs.Database.81" is the "progid" of the specific version of PRO/II COM Server to be created.

Since multiple versions of PRO/II may coexist on the same machine, the application must specify the exact version of the PRO/II COM Server to be used. The specific value of "progid" depends on the version of PRO/II to be used and is outlined in table 3.

| Table 3: Progid - Progid   | Table 3: Progid - PRO/II version   |
|----------------------------|------------------------------------|
| SimSciDbs.Database.81      | PRO/II 8.1.x                       |
| SimSciDbs.Database.80      | PRO/II 8.0.x                       |
| SimSciDbs.Database.71      | PRO/II 7.1.x                       |
| SimSciDbs.Database.70      | PRO/II 7.0.x                       |
| SimSciDbs.Database.601     | PRO/II 6.01                        |

After the Server object has been created, it must be initialized using the Initialize method. The simple form of this method is:

```
P2SRV.Initialize
```

The full form of this method is

```
p2ConfigFile$ = "c: \SimSci\proii81\User\proii.ini" dbsSchemaFile$ = "c:\SimSci\proii81\System\Schema.sdf" debugFile$ = "c:\SimSci\proii81\User\dbsdebug.txt" P2SRV.Initialize p2ConfigFile$, dbsSchemaFile$, debugFile$
```

The simple form will use default values of all arguments. The full form allows the application to specify individual values for the PRO/II configuration file ("proii.ini"), the database schema file, and the debug output file. The full form is typically used for advanced diagnostic and debugging only.

Once the PRO/II COM Server has been created and initialized, a simulation database can be opened.

## 4.3 Open a PRO/II Database

To open an existing PRO/II database, use the Visual Basic code:

```
Dim P2DB As Object p2Database$ = "c:\SimSci\proii81\user\Applib\R3R.prz" Set P2DB = P2SRV.OpenDatabase(p2Database$)
```

This statement will open the PRO/II database file "R3R.prz". Note that file names must be specified with full path.

<!-- image -->

Only one database can be open at any given time. If the application needs to access a second database, it must first close the one opened earlier.

Once the database has been opened, the application can then load data objects into memory.

## 4.4 Load Data Objects into Memory

To load a data object into memory, use the ActivateObject method. The following Visual Basic code loads the data object "1" of the "Stream" class into memory:

```
Dim P2OBJ As Object Set P2OBJ = P2DB.ActivateObject("Stream", "1")
```

The first argument is the name of the data object class. The second argument is the name of the object. The PRO/II COM Server Reference Guide lists all the object classes available.

Once the object is in memory, its information can be accessed and modified using the GetAttribute and PutAttribute methods.

## 4.5 Read and Write Attributes

Data in an object can be scalar or an array. To read the value of a scalar attribute, use the GetAttribute method. Normally the GetAttribute method requires an index. For a scalar data value, however, enter a dummy index (which will be ignored) or do not supply the index at all:

```
dTemp = P2OBJ.GetAttribute("Temperature")
```

To get the value of a single element of an array attribute:

```
dFrac = P2OBJ.GetAttribute("TotalComposition", 0)
```

To get an entire array attribute in one call, supply an index of -1:

```
dFracArray = P2OBJ.GetAttribute("TotalComposition", -1) for i% = LBound(dFracArray) to UBound(dFracArray) dFracValue = dFracArray(i%) next
```

To modify data, use the PutAttribute method. This method also uses an index to specify the element of a vector attribute. To change the value of a scalar attribute, supply a dummy index (which will be ignored) or do not supply the index at all:

```
P2OBJ.PutAttribute(NewValue, "ScalarAttribute")
```

To change the value of a single element of an array attributes:

```
P2OBJ.PutAttribute(NewValue, "ArrayAttribute", index)
```

(In these two examples, "ScalarAttribute" and "ArrayAttribute" are used as examples, and do not represent actual attributes of the "Stream" object.) The available attribute names for each object class and their data types (Real, Integer, String, Scalar, Array) are listed in the PRO/II COM Server Reference Guide.

Please see "Modifying Information in the Database" section at the end of the chapter for complexities in writing data to the database to be used in future simulations.

## 4.6 Perform Units-of-Measure Conversion

Floating-point data, such as temperatures, pressures, and flowrates, is stored in PRO/II "internal units-of-measure". This data can be converted to the input units or output units, as defined by the user using the ConvertValue method. To get the printable string of the unit-of-measure, use the method GetUOMString.

For example, the following code reads the stream temperature and displays it in a message box:

```
Set P2OBJ = P2DB.ActivateObject("Stream","1") dTemp = P2OBJ.GetAttribute("Temperature") dTemp2 = P2DB.ConvertValue(dTemp, "TEMP", "internal", "output") uomT$ = P2DB.GetUOMString("TEMP", "output") i = MsgBox("Temperature is " & Format$(dTemp2) & _ " " & uomT$, vbOkOnly, "Output") Set P2OBJ = Nothing
```

The string "TEMP" refers to the "Temperature" unit of measure class. The complete list of recognizable Unit of Measure classes is given in Appendix A of the PRO/II COM Server Reference Guide.

## 4.7 Commit and Free Objects

To save a modified object back to the database, use the "commit" method:

```
P2OBJ.Commit
```

When the application has finished interacting with the data object, it should release the object from memory by assigning "Nothing" to the object variable:

<!-- image -->

If the object is released without first being committed to the database, then all the changes will be lost.

```
Set P2OBJ = Nothing C Note
```

## 4.8 Save and Close the Database

To save and close a database, assign the "Nothing" value to the object variable:

```
Set P2DB = Nothing
```

where P2DB is the object variable returned by the original OpenDatabase method.

## 4.9 Shut down the PRO/II COM Server

At the end of the application, shut down the PRO/II COM server by assigning the value of "Nothing" to the object variable:

```
Set P2SRV = Nothing
```

At this point, all objects and database files will be released from memory and the database will be closed.

## 4.10 Modifying the Simulation Database

The PRO/II COM Server allows an application to modify data in a simulation database. However, the underlying data structure of the simulation objects can be complex as outlined below:

- Along with the actual input values, many of the PRO/II objects contain one or more flags that must be properly initialized for a valid simulation file to be created
- The COM server does not automatically handle inter-object side effects of modified data. For instance, if you delete a stream, you must remove all references to that stream from other objects
- The COM Server does perform some automatic resizing of objects based on the values of other attributes. But reducing the size of an array attribute always discards data from the end of the array. If you want to remove entries from the middle of an array, then you must perform the required "packing" operations

Normally, this complexity is hidden by the PROVISION interface and the keyword input processing.

A complete PRO/II simulation comprises many interrelated objects in the database. It is beyond the scope of this document to describe all the steps required to generate a consistent database ready for a flowsheet calculation. For the best results, it is recommended that the PRO/II PROVISION GUI or keyword input file be used to define a simulation database; then the COM application be used to perform simple modifications. For example, a common activity is to perform a "case study" by making multiple simulation runs after varying some flowsheet attribute.
