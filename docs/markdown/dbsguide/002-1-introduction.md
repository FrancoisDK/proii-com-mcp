# 1 Introduction

> Source: `Dbsguide.pdf`; original PDF pages 7-8. Docling detected 1 table(s) in this section.

|   7.2 | Accessing Calculated Stream Conditions ............................. 31         |
|-------|---------------------------------------------------------------------------------|
|   7.3 | Calculating Stream Properties .............................................. 31 |
|   7.4 | Accessing Calculated Column Data ...................................... 34      |
|   7.5 | Invoking an Excel macro from the PRO/II GUI ...................... 36           |
|   7.6 | Performing a Flash Calculation ............................................. 40 |
|   7.7 | Flash Drum Outlet Conditions ...............................................    |

## 1 Introduction

## 1.1 Summary

The PRO/II COM Server provides read/write access to information in a PRO/II simulation database from COM-aware applications and languages. You can write applications to access data (both input and calculated) in PRO/II simulation databases using Microsoft Excel, Microsoft Visual Basic, and C++ (using the MFC or ATL frameworks).

Applications created using the PRO/II COM server interface can:

- Create specialized reports and datasheets
- Transfer data between PRO/II and other applications or databases, or
- Define case management scenarios where results are analyzed based on changes to different types of inputs

The PRO/II COM server also provides calculation utilities, which allow a client application to:

- Perform flash calculations
- Calculate stream properties, and
- Solve the flowsheet

Client applications can also modify information in the PRO/II simulation database and rerun the flowsheet simulation. However, the PRO/II COM Server is not intended as a complete replacement for using the PROVISION GUI or PRO/II keyword file to define a complete simulation. Additional information on the effects of modifying an existing database using the PRO/II COM Server is explained in Chapter 4 under the "Modifying information in the Database."

## 1.2 Component Object Model

The Component Object Model (COM) is the Microsoft-developed architecture for defining and building reusable software components. It is the foundation for many other technologies, including OLE (Object Linking and Embedding), "OLE Automation", ActiveX, and OPC (OLE for Process Control). It is also used as implementation architecture for industry standards such as CAPE-OPEN.

## 1.3 About this Document

The purpose of this document is to provide information on using the PRO/II COM Server.

Visual Basic is a common language used for COM application development and is included in many Microsoft products, including Excel. The examples in this document are written primarily in Visual Basic.

Chapter 2 describes the programming prerequisites necessary to develop applications for the PRO/II COM Server.

Chapter 3 describes the overall structure of the PRO/II COM Server.

Chapter 4 describes the basic programming steps required to create an application to access data in a PRO/II simulation database. Each step is illustrated with a simple Visual Basic code example.

Chapter 5 provides a short, complete example application implemented in different programming languages.

Chapter 6 contains many example applications for performing common operations with the PRO/II COM Server.

## 1.4 Additional Documentation

For additional information on the PRO/II COM Server, refer to these documents, included with the Database Server Programming documentation:

- PRO/II COM Server Reference Guide
- The primary reference materials for Visual Basic, Excel, and other Microsoft Technology are the documents and reference material included with the Microsoft products. The website msdn.microsoft.com is the primary starting point for developers needing more information on specific Microsoft technologies.
