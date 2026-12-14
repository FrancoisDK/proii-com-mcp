# 3 COM Server Overview

> Source: `Dbsguide.pdf`; original PDF pages 11-14. Docling detected 2 table(s) in this section.

## 3 COM Server Overview

## 3.1 Structure of the PRO/II COM Server

Figure 1 shows the basic structure of the PRO/II COM Server and the applications that use it.

Figure 1. PRO/II COM Server Architecture

<!-- image -->

The PRO/II COM Server consists of the following parts:

- The PRO/II COM Server provides the support for the COM interface into PRO/II. COM applications written in Excel, Visual Basic, C++, and other COM-aware languages interact with this interface. The COM Server is called p2oledbs.exe and is located in the BIN directory under the PRO/II installation path
- The PRO/II Server consists of the various DLLs used by PRO/II with PROVISION for GUI and keyword support. This support includes the functions that access and manage the PRO/II data objects. It also includes many calculation features of PRO/II such as solving a flowsheet, calculating stream properties, and performing flash calculations
- The PRO/II Database (with extension "prz") contains the simulation data

The various client applications, which can access the PRO/II COM server, include the following:

- VB Script

- Visual Basic (Standalone)
- Visual Basic for Application: VBA is the macro language of Microsoft Office and certain other applications. Microsoft Office components Excel and Access would be typical applications to use the PRO/II COM Server
- C++, C#, or other COM applications: many languages provide support for access to COM objects and methods
- PRO/II Class Library: The PRO/II Class Library is another COM Server that can be used to access information in the PRO/II Server. This server is called p2wrap81.dll (for PRO/II 8.1). Excel macros, Visual Basic applications, and applications written in other COM-aware languages can access the PRO/II Class library to ultimately gain access to the PRO/II COM Server

## 3.2 PRO/II Data Organization

Simulation data in PRO/II are stored as "Data objects" in the database. A data object contains integer, real, and text data ("Attributes") accessible by individual attribute names. Data objects are organized into "Classes"; each class defines a common set of attributes. For example, the data object class "Flash" defines the data attributes used by all Flash Drum unit operations. The PRO/II COM Server Reference Guide provides the list of data classes and attribute names that are available through the PRO/II COM Server.

Most simple unit operations store all their data into a data object of one class. For example, the Mixer unit operation stores all of its data, input and calculated, into the "Mixer" data object class. Complex unit operations and streams, however, store their data into multiple data object classes. A stream, for example, stores its input data in the "StreamIn" class, the calculated process conditions in the "Stream" class, and the calculated stream properties in several additional data classes (such as the "StrBulkProp" class). Refer to the PRO/II COM Server Reference Guide to identify the specific data object classes containing the desired input or calculated data.

There is a common set of methods in the PRO/II COM Server to access the PRO/II data objects. The common tasks for these data objects are as follows:

- Creating a new data object
- Loading ("activating") an existing data object from the database into memory
- Reading and writing attribute data from and to the data object
- Saving ("committing") the data object back to the database
- Deleting a data object

The methods to perform these tasks are described briefly in this document and in detail in the PRO/II COM Server Reference Guide.

## 3.3 Data Types

The actual data in the PRO/II "Data Objects" is stored as "integer", "real", or "text". The "integer" data is 32-bit; the "real" data always contain double precision floating point numbers.

Text data is divided into subcategories. Raw text data, such as the "NotesIn" attribute of unit operations, contains simple text. Other text data is considered as a type of "identifier", or ID type.

PRO/II uses several ID data types described in the following table. These "ID" datatypes are used to identify text strings as being names of actual objects in the database. These names typically have syntax limitations, such as string length, as described in the table below.

| Table 1: Syntax Limitations - PRO/II ID Data Type   |   Table 1: Syntax Limitations - Character string length | Table 1: Syntax Limitations - Notes                                                                                                                                                                                                                     |
|-----------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Component ID                                        |                                                      16 |                                                                                                                                                                                                                                                         |
| Thermodynamic method ID                             |                                                      12 |                                                                                                                                                                                                                                                         |
| Stream ID                                           |                                                      12 |                                                                                                                                                                                                                                                         |
| Unit Operation ID                                   |                                                      12 |                                                                                                                                                                                                                                                         |
| Specification object ID                             |                                                      12 |                                                                                                                                                                                                                                                         |
| Reaction Set ID                                     |                                                      12 |                                                                                                                                                                                                                                                         |
| Reaction ID                                         |                                                      24 | The first 12 characters represent the reaction ID; the last 12 characters represent the reaction set ID to which it belongs. For example, "REACTION1 SET1" (Contd.)                                                                                     |
| Procedure ID                                        |                                                      12 |                                                                                                                                                                                                                                                         |
| Recycle loop ID                                     |                                                      12 |                                                                                                                                                                                                                                                         |
| Unit of Measure                                     |                                                      26 | The first four characters represent the UOM class; the 5 th character is a blank space, followed by the measurement unit. For example, a temperature in Kelvin would be represented as "TEMP K", a pressure in psia would be represented as "PRES PSIA" |

PRO/II uses several special values to indicate missing data, or data that was not supplied by the user in the keyword file or in the GUI or data that was not calculated. The following table summarizes the missing values for various data types:

| Table 2: Missing values for various data types - Data Type   | Table 2: Missing values for various data types - Missing Value   |
|--------------------------------------------------------------|------------------------------------------------------------------|
| Integer                                                      | -2111111111                                                      |
| Real (Double precision by default)                           | -1.5 E+35                                                        |
| Character string                                             | Blank string                                                     |
| PRO/II ID types                                              | Blank string                                                     |

<!-- image -->

Note To test for a missing real value, use the following code.

```
If (value < -1.0 E+35) Then ' Value is missing End If
```
