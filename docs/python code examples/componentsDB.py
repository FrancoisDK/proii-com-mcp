import pandas as pd
import json
from pathlib import Path
from typing import Any
from P2com import instantiate_P2DB
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

UNDEFINED_LIBRARY_NUMBER = -2111111111
SimSciLib_loc = Path(__file__).parent / "SimSciLib.json"
with open(SimSciLib_loc, 'r') as _f:
    _SimSciLib_json = json.load(_f)
_df_SimSciLib: pd.DataFrame = pd.DataFrame.from_dict(_SimSciLib_json)

class Components:
    def __init__(self, P2DB: Any, log_callback=None):
        """ 
        Initialize a Components object with a PRO/II database connection.
        
        Attributes:
        ----------
        file_path : Any
            The path to the PRO/II database file.
        
        Methods:
        -------
        instantiate_P2DB(file_path: Any)
            Initializes the PRO/II database connection.
        SimSciLib()
            Converts the SimSciLib JSON file into a pandas DataFrame.
        _headers()
            Sets up the headers for the DataFrame.
        Component_Calc()
            Calculates component attributes from the PRO/II database.
        create_dataframe()
            Creates a DataFrame from the component information.
        write_to_excel(workbook, sheet_name: str = "Components")
            Exports components data to an Excel worksheet.
        """            
        self.P2DB = P2DB
        self.log_callback = log_callback
        self.SimSciLib()
        self._headers()
        self.Component_Calc()
        self.df_components = self.create_dataframe()

    def Component_Calc(self):
        oCompCalc = self.P2DB.ActivateObject("CompCalc","CompCalc") 
        self.ProIICompId = list(oCompCalc.GetAttribute("ComponentId",-1))
        self.LibraryNumber = list(oCompCalc.GetAttribute("LibraryNumber",-1))
        self.ComponentId_Name = []
        self.databank = []
        self.ComponentId_Name = []
        self.databank = []
        self.libr = []
        self.familyNames = []
        self.CarbonNum = list(oCompCalc.GetAttribute("CarbonNum",-1))   
        self.ComponentType = list(oCompCalc.GetAttribute("ComponentType",-1))
        self.Phase = [self.phase_flag(val) for val in list(oCompCalc.GetAttribute("Phase",-1))]
        i = 0
        for Id in self.ProIICompId:
            if self.LibraryNumber[i] == UNDEFINED_LIBRARY_NUMBER:
                self.ComponentId_Name.append(self.ProIICompId[i])
                self.databank.append('Assay Pseudocomponent')
                self.libr.append('n/a')
            else:
                ix = self.df_SimSciLib.loc[self.df_SimSciLib['SimSci ID'] == self.LibraryNumber[i]]
                name = ix['Name'].values[0]
                self.ComponentId_Name.append(name)
                self.databank.append('Library')
                self.libr.append(self.LibraryNumber[i])
            self.familyNames.append(self.family(self.ComponentType[i], self.CarbonNum[i]))

            i += 1
       
        self.MolWeight = list(oCompCalc.GetAttribute("MolWeight",-1)) 
        raw_watsonK = list(oCompCalc.GetAttribute("WatsonK",-1))
        self.WatsonK = [val if val > 0 else None for val in raw_watsonK]
        self.SpecGravity = list(oCompCalc.GetAttribute("SpecGravity",-1))
        self.NormBoilPt = list(oCompCalc.GetAttribute("NormBoilPt",-1))
        self.CritTemp = list(oCompCalc.GetAttribute("CritTemp",-1))
        self.CritPress = list(oCompCalc.GetAttribute("CritPress",-1))
        self.HydrogenDef = list(oCompCalc.GetAttribute("HydrogenDef",-1))

    def _headers(self):   
        self.headers = [
            "Component Name",
            "Databank",
            "Phase",
            "Molecular Weight",
            "Specific Gravity",
            "Normal Boiling Point",
            "Critical Temperature",
            "Critical Pressure",
            "Watson K",
            "Carbon Number",
            "Hydrogen Deficiency",
            "Component Type",
            "Family Name",
            "Library Number"
        ]

    @staticmethod
    def family(comptype: int, cnum: object) -> str:
        if not isinstance(cnum, (float, int)):
            return "Missing"

        family_dict = {
            201: "Non Library Component",
            301: "PETRO Component",
            401: "Assay Pseudocomponent",
            501: "SynComp Component",
            601: "SynLiq Component",
            101: "Acids",
            102: "Alcohols",
            103: "Aldehydes",
            104: "Acids",
            105: "Amines",
            106: "Ethers",
            107: "Esters",
            108: "Hologenated Compounds",
            109: "Paraffins",
            110: "Naphthenes",
            111: "Unsaturated Hydrocarbons",
            112: "Aromatics",
            113: "Ketones",
            114: "Nitrogen Derivatives",
            115: "Sulfur Derivatives",
            116: "Miscellaneous",
            117: "Silanes/Siloxanes",
            118: "Salts/Minerals",
            119: "Elements",
            120: "Special Library"
        }

        if str(comptype).startswith('4'):
            return "Assay Pseudocomponent"

        return family_dict.get(comptype, "Unknown")
    

    def SimSciLib(self) -> pd.DataFrame:
        """
        Return the module-level cached SimSciLib DataFrame (built once at import).
        """
        self.df_SimSciLib = _df_SimSciLib
        return self.df_SimSciLib

    
        
    def phase_flag(self, flag: int) -> str:
        phase_dict = {
            1: "Vap",
            2: "Liq",
            3: "Vap/Liq",
            4: "Sol",
            6: "Liq/Sol",
            7: "Vap/Liq/Sol"
        }
        return phase_dict.get(flag, "n/a")
    

    def create_dataframe(self) -> pd.DataFrame:
        """
        Create a DataFrame from the component information.
        """
        data = {
            "Component Name": self.ComponentId_Name,
            "Databank": self.databank,
            "Phase": self.Phase,
            "Molecular Weight": self.MolWeight,
            "Specific Gravity": self.SpecGravity,
            "Normal Boiling Point": self.NormBoilPt,
            "Critical Temperature": self.CritTemp,
            "Critical Pressure": self.CritPress,
            "Watson K": self.WatsonK,
            "Carbon Number": self.CarbonNum,
            "Hydrogen Deficiency": self.HydrogenDef,
            "Component Type": self.ComponentType,
            "Family Name": self.familyNames,
            "Library Number": self.libr
        }
        df = pd.DataFrame(data, columns=self.headers)
        return df

    def write_to_excel(self, workbook, sheet_name: str = "Components"):
        """Export components data to Excel worksheet with consistent formatting."""
        if self.log_callback:
            self.log_callback(f"Writing components data to sheet: {sheet_name}")
        
        # Create a new worksheet
        if sheet_name in workbook.sheetnames:
            ws = workbook[sheet_name]
        else:
            ws = workbook.create_sheet(sheet_name)
        
        # Define styles
        header_font = Font(bold=True, color="FFFFFF")  # Bold white text for headers
        header_fill = PatternFill(start_color="0000FF", end_color="0000FF", fill_type="solid")  # Blue background for headers
        data_font = Font(color="000000")  # Black text for data rows
        light_yellow_fill = PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")  # Light yellow background
        thin_black_border = Border(
            left=Side(style="thin", color="000000"),
            right=Side(style="thin", color="000000"),
            top=Side(style="thin", color="000000"),
            bottom=Side(style="thin", color="000000")
        )
        
        # Write headers with formatting
        for col, header in enumerate(self.headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = thin_black_border
        
        # Write data with formatting
        for row_idx, row in enumerate(self.df_components.values, 2):
            for col_idx, value in enumerate(row, 1):
                cell = ws.cell(row=row_idx, column=col_idx, value=value)
                cell.font = data_font  # Set text color to black
                cell.fill = light_yellow_fill
                cell.border = thin_black_border
        
        # Auto-adjust column widths
        for col_idx, col_cells in enumerate(ws.columns, 1):
            max_length = 0
            for cell in col_cells:
                try:
                    max_length = max(max_length, len(str(cell.value)) if cell.value else 0)
                except:
                    pass
            adjusted_width = max_length + 2
            ws.column_dimensions[chr(64 + col_idx)].width = adjusted_width
        
        # Freeze the header row
        ws.freeze_panes = "A2"
        
        if self.log_callback:
            self.log_callback(f"Completed writing {len(self.df_components)} components to {sheet_name} with formatting.")
        
        return workbook

    def write_to_excel_com(self, workbook, sheet_name="Components"):
        """Export components data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        # Convert DataFrame to list of lists for writing
        df_values = [self.df_components.columns.tolist()] + self.df_components.values.tolist()

        # Write header row with formatting
        for col, header in enumerate(df_values[0], 1):
            cell = sheet.Cells(1, col)
            cell.Value = str(header)  # Convert header to string to handle any non-string headers
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text
            cell.WrapText = True

        # Write data rows
        for row_idx, row_data in enumerate(df_values[1:], 2):
            for col_idx, value in enumerate(row_data, 1):
                cell = sheet.Cells(row_idx, col_idx)
                # Handle different data types appropriately
                if pd.isna(value):  # Check for NaN/None values
                    cell.Value = ""
                else:
                    cell.Value = value

                # Apply alternate row coloring
                if row_idx % 2 == 0:
                    cell.Interior.Color = 0xFFFFCC  # Light yellow background

        # Auto-fit columns
        sheet.UsedRange.Columns.AutoFit()
        # Set a maximum column width and enable text wrapping for wide columns
        for col in range(1, len(df_values[0]) + 1):
            if sheet.Columns(col).ColumnWidth > 50:
                sheet.Columns(col).ColumnWidth = 50
                sheet.Columns(col).WrapText = True

        self.log(f"Components data exported to sheet: {sheet_name}")


    def log(self, message: str):
        """Helper method to handle logging"""
        if self.log_callback:
            self.log_callback(message)
        else:
            print(message)


if __name__ == "__main__":    
    file_path = r"C:\Users\franc\proII\HEFA\HEFA 25_02_24\HEFA\C.pr1"
    P2DB, P2SRV = instantiate_P2DB(file_path)
    components = Components(P2DB)
    print(components.df_components)


