# Introduction

> Source: `PROII Com Server Reference Guide.pdf`; original PDF pages 11-12. Docling detected 0 table(s) in this section.

## Introduction

## Overview

This guide describes the Application Programming Interface (API) to the PRO/II COM Server. The PRO/II COM Server allows full read/write access to PRO/II simulation databases using Microsoft COM technology. Any language or application that supports COM can use the methods and properties described here. This includes Microsoft Visual Basic, Microsoft Excel, and C++ applications written using the Win32 API, the MFC (Microsoft Foundation Classes) framework, or the ATL (ActiveX Template Library) framework. The examples in this document are written in Visual Basic (VB).

There are three types of objects available in the PRO/II COM Server:

Server Object: This singleton object is used to initialize and manage interaction with the PRO/II COM Server.

Database Object: This object is used to interact with a specific simulation database.

<!-- image -->

Note

- The PRO/II COM Server can open only one database at a time.

Data Object: Each "data object" is used to interact with a specific object in PRO/II: components, thermodynamic systems, streams, and unit operations. Data are read from and written to these objects using the GetAttribute and PutAttribute methods.

## Notes on Syntax

In this document, the syntax of the properties and methods is expressed in the Visual Basic 6.0 language. This language is also used as the macro language for Microsoft Excel.

Visual Basic allows the developer to implicitly define the data type of a variable by ending it with a special character. This syntax is used in a number of the examples in this document.

A variable name ending in a percent symbol, such asLevel% indicates that the variable is of Integer type.

A variable name ending in a "dollar" symbol ($), such asobjName$indicates that the variable is of String type.

The term "Nothing" is also used when referring to object variables.

"Nothing" is a reserved keyword in Visual Basic that is used to indicate that an object variable is not assigned. When you assign the value of "Nothing" to an existing object variable, Visual Basic will decrement the reference count of the COM object associated with that variable by calling the COM function IUnknown::Release. When the reference count drops to zero, the COM object will be deleted from memory.

## Notes on Examples

Each example is a complete Visual Basic program. You can copy these code examples into your own Visual Basic or Excel macros and subroutines. The examples use simulation databases that can be created with the keyword files supplied with the PRO/II installation in the "user" and "user\applib" directories. Before running one of the Visual Basic examples, you should start PRO/II with PROVISION, import the keyword file, solve, save, and exit. At that point, the simulation database (*.prz) will be ready.

The examples also assume that PRO/II 8.3 has been installed in the directory "c:\simsci\proii83". Modify the directory names in the examples if your installation is different.

## Further Reference

## For further reference, see the following documents:

PRO/II COM Server Programmer's Guide and Tutorial: Provides an overview of using Visual Basic to interact with the PRO/II COM Server.
