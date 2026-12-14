# 6 Using the Operator Interface

> Source: `Dbsguide.pdf`; original PDF pages 26-32. Docling detected 2 table(s) in this section.

## 6 Using the Operator Interface

## 6.1 Introduction

The Configurable Excel interface to PRO/II will enable the users to solve the flowsheet using a third party application such as Microsoft Excel in the absence of considerable knowledge on the simulator. Underlying macros uses cell comments for customization while developing the excel spreadsheet. This feature has been illustrated using OperatorInterface.xls spreadsheet for the following examples located in Applib folder.

- G2\_Deethanizer
- G5\_Expander\_plant

The example excel spreadsheet that have been developed will enable the users

- To work with excel spreadsheet in VBA and various built-in functions.
- In customizing the spreadsheet based on the requirement.

The steps explained below will help the users in customizing the spreadsheet.

1. Initial setting of an excel application
2. Viewing the inbuilt example
3. Creating a new operator interface
4. Editing comments
5. Running the simulation

## 6.2 Initial setting of Excel application

- Open an excel application and Click File/Open.
- Locate OperatorInterface.xls file (\Proii81\User\Applib)
- Click Open. A dialog box may pop-up requesting the users to Enable or Disable Macros depending upon the internal setting of your excel application. Click Disable Macros.

## 6.3 Viewing the inbuilt Example

- By default, users can view G2\_Deethanizer spreadsheet with comments indicator enabled.

Figure 3. Example: Operator Interface

<!-- image -->

Note: Users need to ensure that "Comments Indicator Only" option is checked under View Tab of Options dialog box. (Tools/Options). Based on comments, the information is read from the database and written into the database.

## 6.4 Creating a new operator interface

- From the menu bar, select Insert\Worksheet to add a new worksheet.
- Identify the flowsheet for which new operator interface needs to be created through excel. Rename the newly created sheet to the name of the identified .prz file. For example, if the identified flowsheet is 'Crude Column.prz', then the excel sheet should be renamed to 'Crude Column'.

Note: The simulation database should be in the same directory as the Excel spreadsheet in order for it to open automatically when the sheet is selected. If this is not the case, Excel will ask for the location of a simulation with that name. Once an alternate file location is chosen, it becomes the default file path.

- On the sheet, design the layout of the interface similar to the sheet as shown above (Figure 3).

Note: There is no size limitation, but all should fit on one sheet. It is recommended for the user to understand the simulation input data and output results thoroughly before attempting to build the Excel Interface.

- Add comments to the cells by clicking Insert/Comments from the menu bar.
- Edit the comment window before entering the syntax as shown below.

## 6.5 Editing Comments

The comment should be in a certain format in order for the information to be retrieved or displayed correctly in operator interface excel sheet.

Note: The Unix pipe symbol or vertical bar symbol ( | ) is used as the delimiter in the comment statement.

The format (or syntax) is as follows:

|Read|Write|Class|Name|Attribute|Index|UOM|Location

## Where:

| Syntax   | Description                                                                                                                                                                                                                                                                                    |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Read     | Information should be read from the simulation database on file open or read the simulation results after the simulation has converged.                                                                                                                                                        |
| Write    | Write cell contents (input data) to the simulation database. "Write" is not relevant for simulation results, but the embedded vertical bar should be present to maintain proper sequential order of information.                                                                               |
| Class    | Class of information object in simulation database. In some cases like stream object, there is an input class "StreamIn" to write and read input data and there is an output class "Stream" to read simulation results back from the PRO/II database. Refer PRO/II COM Server Reference Guide. |

| Name      | Name of information object in simulation database.                                                                                                                                                                                                                                                                                                                                                                                                   |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Attribute | Information to be retrieved from/written to object in simulation database. Refer PRO/II COM Server Reference Guide                                                                                                                                                                                                                                                                                                                                   |
| Index     | Optional. Number of the element in Attribute vector if data is in the form of an array. Most attributes have only one element (value), but some attributes like Stream Composition have an index indicating the component number for which the composition has to be retrieved. "Index" is not relevant where the attribute is a single element, but the embedded vertical bar should be present to maintain proper sequential order of information. |
| UOM       | Optional. Units of Measure (UOM) class to be used in converting the value retrieved/written. See Appendix A of PRO/II COM Server Reference Guide for Units of Measure Class codes. For example, the UOM for temperature is TEMP.                                                                                                                                                                                                                     |
| Location  | Optional. If present, the printable version of the UOM will be displayed in a cell relative to the one the comment belongs to. For example, if the location value is C1, the UOM (E.g. "C" for Temperature in English Units) will be placed one cell to the right of the cell with the comment and if the location value is C-1, then the UOM will be placed one cell to the left of the cell with the comment.                                      |

## Examples:

## |Read|Write|StreamIn|100|Composition|0

The above syntax indicates will read and write the first (0) component from the composition of object StreamIn named 100.

## |Read||Expander|X1|WorkActualCalc||WORK|C2

Reads the actual work parameter from the X1 expander. Convert the retrieved value using UOM class WORK and display the printed version of the UOM (e.g. HP) two cells towards the right of the current cell with the comment.

## |Read|Write|Spec|COL1SPEC1|SpecValue

Both read and write the spec value for spec COL1SPEC1.

It is possible to nest this syntax. For example, this is useful when retrieving the name of a specification from a column. Subsequently, use the name and retrieve or write a value.

## |Read|Write|Spec|(|Read||ColumnIn|T1|IntSpecData)|SpecValue

From column T1, read the name of the spec object in the Spec Class corresponding to the column T1 specification. Subsequently, use this name to retrieve and write the value from this object.

## |Read|Write|Define|(|Read||Compressor|C1|DefineData)|RefValue

From compressor C1, read the name of the define object. Subsequently, use this name to retrieve and write the reference value from this object.

## 6.6 Running the Simulation

- Right-click on the toolbar and select the Control Toolbox. Select a Command button and add it to the sheet as shown in figure 3.
- Click on the Properties icon on the Control Toolbox to view the dialog box as shown below. Change the name of the Button to "cmdRunSimulation" and the Caption to "Run Simulation".

Figure 4. Properties

<!-- image -->

- Double-click on the "Run Simulation" button and the Microsoft Visual Basic Editor will open up. Delete all the code that is currently in the "Sheet2 ". To copy all the codes from "Sheet1" into "Sheet2 " follow the steps below.
- Double-click on Sheet1.
- Click on Edit\Select All and Edit\Copy.
- Double-click on Sheet2.
- Click on Edit\Paste.
- Test to make sure the subroutine "cmdRunSimulation" is called by doubleclicking on the "Run Simulation" button in the Excel Sheet.
- Select the area of the worksheet that contains only input data.
- Click on Insert\Name\Define and label this area according to the sheet with the suffix '\_Input'. (e.g. Flash\_Input and click on OK)
- Carry out the same steps for the area with results only (suffix '\_Results'). E.g. Flash\_Results. This will clean and update these areas properly. If the name of the sheet contains a space, it should be replaced with an underscore character ('\_'). For example, the input area for the sheet 'Crude Column' should be named 'Crude\_Column\_Input'.
- Finally, save the file. Your customized Operator Interface is now ready for use.

## Common Errors in Comment Statements

- If the value for an attribute is retrieved as Zero from the PRO/II database while it is not the desired value, then the attribute name is incorrect. Check the spelling for the attribute name carefully.
- If database operations such as Read, Write are not working properly, then carefully check for syntax and spelling mistakes.
- The COM Server would automatically shut down when an error is encountered in the information provided. In such cases the error should be rectified and the operator interface application should be re-opened.

·
