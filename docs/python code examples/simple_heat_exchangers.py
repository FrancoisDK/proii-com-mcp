from typing import Any
import pythoncom
import pandas as pd
import json
from pathlib import Path
from P2com import instantiate_P2DB, cleanup_P2DB
from p2_base import P2Base
from cleanup_utils import cleanup_excel_com
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl import load_workbook
from openpyxl.styles import Border, Side


SimSciLib_loc = Path(__file__).parent / "SimSciLib.json"
with open(SimSciLib_loc, 'r') as _f:
    _SimSciLib_json = json.load(_f)
_df_SimSciLib: pd.DataFrame = pd.DataFrame.from_dict(_SimSciLib_json)

class SimpleHex(P2Base):
    def __init__(self, P2DB: Any, log_callback=None):
        """Initialize SimpleHex class with P2DB connection and optional logging.
        
        Args:
            P2DB: PRO/II database connection
            log_callback: Optional callback function for logging
        """
        super().__init__(P2DB, log_callback)
        self.number_of_hex = self.P2DB.GetObjectCount("Hx")
        self.log(f"Found {self.number_of_hex} heat exchanger units")
        self.SimSciLib()
        self.log("Created SimSci library reference")
        self.df_SimpleHex = self.SimpleHex()

    def ColdHot(self, val: int) -> str:
        dict = {1: "Hot side present",
                2: "Cold side present",
                3: "Bothsides present"}
        return dict.get(val, "None")

    def IsNAPro(self, val):
        if val is None:
            return 'n/a'
        elif isinstance(val, (int, float)) and val <= -1E30:
            return 'n/a'
        elif val == -2111111111:
            return 'n/a'
        else:
            return val

    def HxFlag(self, val: int) -> str:
        s = "&"
        dict = {0: "Hot Product Temp.",
                1: "Hot Product Liq. Frac.",
                2: "Hot Product Temp. Drop below Bubble Point",
                3: "Hot Product Temp. Rise above Dew Point",
                4: "Cold Product Temp.",
                5: "Cold Product Liquid Fraction",
                6: "Cold Product Temp. Drop below Bubble Point",
                7: "Cold Product Temp. Rise above Dew Point",
                8: "Duty",
                9: "HOCI Temp. Approach",
                10: "HICO Temp. Approach",
                11: "HOCO Temp. Approach",
                12: "Min. of HOCI and HICO",
                13: "Min. Internal Temp. Approach",
                14: "UA (Lumped)",
                15: f'U {s} A (Separated)'}
        return dict.get(val, "None")

    def UtilityYN(self, val: int) -> str:
        dict = {0: "No Utility",
                1: "Hot Side Utility",
                2: "Cold Side Utility"}
        return dict.get(val, "None")

    def UtilityFluid(self, val: int) -> str:
        dict = {0: "None",
                1: "Water",
                2: "Air",
                3: "Steam",
                4: "Refrigerant",
                5: "Heating Medium",
                6: "Oil",
                7: "Gas"}
        return dict.get(val, "None")

    def CompMW(self, Component: str):
        oCompCalc = self.P2DB.ActivateObject("CompCalc", "CompCalc")
        ComponentId = list(oCompCalc.GetAttribute("ComponentId", -1))
        MolWeight = list(oCompCalc.GetAttribute("MolWeight", -1))
        dict1 = dict(zip(ComponentId, MolWeight))
        return dict1.get(Component, "not found")

    def SimSciLib(self) -> pd.DataFrame:
        """
        Return the module-level cached SimSciLib DataFrame (built once at import).
        """
        self.df_SimSciLib = _df_SimSciLib
        return self.df_SimSciLib

    def Lib_Id(self, Component: str) -> str:
        oCompCalc = self.P2DB.ActivateObject("CompCalc", "CompCalc")
        ProIICompId = list(oCompCalc.GetAttribute("ComponentId", -1))
        LibraryNumber = list(oCompCalc.GetAttribute("LibraryNumber", -1))
        ComponentId_Name = []
        for i, Id in enumerate(ProIICompId):
            if LibraryNumber[i] == -2111111111:
                ComponentId_Name.append(ProIICompId[i])
            else:
                ix = self.df_SimSciLib.loc[self.df_SimSciLib['SimSci ID'] == LibraryNumber[i]]
                name = ix['Name'].values[0]
                ComponentId_Name.append(name)
        dict1 = dict(zip(ProIICompId, ComponentId_Name))
        return dict1.get(Component, "not found")

    def SimpleHex(self) -> pd.DataFrame:
        """Process heat exchanger data and create a robust, consistent DataFrame."""
        self.log("Processing heat exchanger data...")
        MWWater = 18
        nHx: int = self.P2DB.GetObjectCount("Hx")
        oThermoGlob = self.P2DB.ActivateObject("ThermoGlob", "THERMOGLOB")
        DefaultMethod = oThermoGlob.GetAttribute("DfltMethCal")
        data = []
        all_keys = set()
        if nHx != 0:
            for i in range(nHx):
                HxName = self.P2DB.GetObjectNames("Hx", i)
                oHx = self.P2DB.ActivateObject("Hx", HxName)
                # Always-present attributes
                UnitName = self.IsNAPro(oHx.GetAttribute("UnitName"))
                AreaCalc = self.IsNAPro(oHx.GetAttribute("AreaCalc"))
                AreaIn = self.IsNAPro(oHx.GetAttribute("AreaIn"))
                CurrentFeeds = self.IsNAPro(oHx.GetAttribute("CurrentFeeds"))
                CurrentMethods = self.IsNAPro(oHx.GetAttribute("CurrentMethods"))
                CurrentProducts = self.IsNAPro(oHx.GetAttribute("CurrentProducts"))
                CurrentSides = self.IsNAPro(oHx.GetAttribute("CurrentSides"))
                HxSides = oHx.GetAttribute("HxSides")
                HxSidesDesc = self.ColdHot(HxSides)
                UtilityFluidFlag = oHx.GetAttribute("UtilityFluidFlag")
                row = {
                    'Hx name': HxName,
                    'Description': UnitName,
                    'Area (Calculated by PRO/II)': AreaCalc,
                    'Area in (User entry)': AreaIn,
                    'Current Feeds': CurrentFeeds,
                    'Current Methods': CurrentMethods,
                    'Current Products': CurrentProducts,
                    'Current Sides': CurrentSides,
                    'Hx Sides': HxSidesDesc,
                    'Duty': self.IsNAPro(oHx.GetAttribute("DutyCalc")),
                    'FT': self.IsNAPro(oHx.GetAttribute("LmtdFactorCalc")),
                    'Number of Shell Passes': self.IsNAPro(oHx.GetAttribute("NumberOfShellPass")),
                    'Number of Tube Passes': self.IsNAPro(oHx.GetAttribute("NumberOfTubePass")),
                    'Specification Type': self.HxFlag(oHx.GetAttribute("SpecTypeFlag")),
                    'Utility ID': self.UtilityYN(oHx.GetAttribute("UtilitySideFlag")),
                    'Utility Molar Rate': self.IsNAPro(oHx.GetAttribute("UtilityFlowRate")),
                    'Utility Type': self.UtilityFluid(oHx.GetAttribute("UtilityFluidFlag")),
                    'Utility Pressure': self.IsNAPro(oHx.GetAttribute("UtilityPresCalc")),
                    'Utility Heat Capacity': self.IsNAPro(oHx.GetAttribute("UtilityHeatValue")),
                    'U Value (Calculated)': self.IsNAPro(oHx.GetAttribute("UvalueCalc")),
                    'U Value (User Entry)': self.IsNAPro(oHx.GetAttribute("UvalueIn")),
                    'Thermo set for Hot Side': oHx.GetAttribute("MethodData", 0) or DefaultMethod,
                    'Thermo set for Cold Side': oHx.GetAttribute("MethodData", 1) or DefaultMethod,
                    'Temperature Crossover': 'Yes' if -9 <= (oHx.GetAttribute("ZoneLmtdCalc") or 0) < 0 else 'No',
                }
                # Conditional attributes
                if HxSides == 1:
                    row['Feed stream - Hot Side'] = str(oHx.GetAttribute("FeedData", 0))
                    row['Product stream - Hot Side'] = str(oHx.GetAttribute("ProductData", 0))
                elif HxSides == 2:
                    row['Feed stream - Cold Side'] = str(oHx.GetAttribute("FeedData", 0))
                    row['Product stream - Cold Side'] = str(oHx.GetAttribute("ProductData", 0))
                elif HxSides == 3:
                    Feed0 = oHx.GetAttribute("FeedData", 0)
                    oStream = self.P2DB.ActivateObject("Stream", Feed0)
                    FeedTemp0 = oStream.GetAttribute("Temperature")
                    Feed1 = oHx.GetAttribute("FeedData", 1)
                    oStream = self.P2DB.ActivateObject("Stream", Feed1)
                    FeedTemp1 = oStream.GetAttribute("Temperature")
                    Product0 = oHx.GetAttribute("ProductData", 0)
                    oStream = self.P2DB.ActivateObject("Stream", Product0)
                    Product1 = oHx.GetAttribute("ProductData", 1)
                    oStream = self.P2DB.ActivateObject("Stream", Product1)
                    if FeedTemp0 > FeedTemp1:
                        row['Feed stream - Hot Side'] = Feed0
                        row['Feed stream - Cold Side'] = Feed1
                        row['Product stream - Hot Side'] = Product0
                        row['Product stream - Cold Side'] = Product1
                    else:
                        row['Feed stream - Hot Side'] = Feed1
                        row['Feed stream - Cold Side'] = Feed0
                        row['Product stream - Hot Side'] = Product1
                        row['Product stream - Cold Side'] = Product0
                if CurrentFeeds > 1 or UtilityFluidFlag > 0:
                    row['MTD (FT x LMTD)'] = oHx.GetAttribute("LmtdCalc")
                else:
                    row['MTD (FT x LMTD)'] = 'n/a'
                if row['MTD (FT x LMTD)'] == 'n/a':
                    row['UA (Calculated)'] = 'n/a'
                else:
                    row['UA (Calculated)'] = self.IsNAPro(oHx.GetAttribute("UaCalc"))
                UtilSatrnOption = self.IsNAPro(oHx.GetAttribute("UtilSatrnOption"))
                if UtilSatrnOption == 1:
                    row['Utility Temperature In'] = self.IsNAPro(oHx.GetAttribute("UtilityTempCalc"))
                    row['Utility Temperature Out'] = self.IsNAPro(oHx.GetAttribute("UtilityTempCalc"))
                else:
                    row['Utility Temperature In'] = self.IsNAPro(oHx.GetAttribute("UtilityTempCalc"))
                    row['Utility Temperature Out'] = self.IsNAPro(oHx.GetAttribute("UtilityTempOutCalc"))
                UtilCompIDCalc = oHx.GetAttribute("UtilCompIDCalc")
                UtilCompIDCalc1 = oHx.GetAttribute("Hx_UtilCompID ")
                self.log_callback(f"HexName: {HxName}, UtilCompIDCalc: {UtilCompIDCalc}, UtilCompIDCalc1: {UtilCompIDCalc1}")
                if len(UtilCompIDCalc) > 0:
                    row['Utility Component ID (used in calcs)'] = UtilCompIDCalc
                else:
                    row['Utility Component ID (used in calcs)'] = 'n/a'
                # Collect all keys for consistency
                all_keys.update(row.keys())
                data.append(row)
        # Ensure all rows have all columns, fill missing with 'n/a'
        all_keys = sorted(all_keys)
        formatted_data = []
        # Ensure every row in the data has all possible columns.
        # For each row, create a new dictionary with all keys from all_keys.
        # If a key is missing in the row, fill it with 'n/a'.
        # This guarantees a consistent column structure for the DataFrame.
        for row in data:
            formatted_row = {key: row.get(key, 'n/a') for key in all_keys}
            formatted_data.append(formatted_row)
        df = pd.DataFrame.from_records(formatted_data, columns=all_keys)
        self.log(f"Processed {len(df)} heat exchangers with {len(all_keys)} columns")
        return df

    def export_to_excel(self, workbook=None, sheet_name="HeatExchangers"):
        """Export heat exchanger data to Excel workbook.
        
        Args:
            workbook: Optional existing workbook to write to
            sheet_name: Name of the worksheet
        """
        self.log("Starting Excel export...")
        
        if workbook is None:
            workbook = Workbook()
            
        worksheet = workbook.create_sheet(sheet_name)
        # Define border style
        thin_border = Border(
            left=Side(style="thin"),
            right=Side(style="thin"),
            top=Side(style="thin"),
            bottom=Side(style="thin")
        )

        # Add the DataFrame to the worksheet
        for r_idx, row in enumerate(dataframe_to_rows(self.df_SimpleHex, index=False, header=True), start=1):
            for c_idx, value in enumerate(row, start=1):
                cell = worksheet.cell(row=r_idx, column=c_idx, value=value)

                # Apply formatting
                if r_idx == 1:  # Header row
                    cell.font = Font(bold=True, color="FFFFFF")
                    cell.fill = PatternFill(start_color="305496", end_color="305496", fill_type="solid")
                elif c_idx == 1:  # First column
                    cell.font = Font(bold=True, color="FFFFFF")
                    cell.fill = PatternFill(start_color="305496", end_color="305496", fill_type="solid")
                else:  # Other columns
                    cell.fill = PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")

                # Apply border to all cells
                cell.border = thin_border

        # Autofit column widths
        for col in worksheet.columns:
            max_length = 0
            col_letter = col[0].column_letter  # Get the column letter
            for cell in col:
                try:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass
            adjusted_width = max_length + 2  # Add some padding
            worksheet.column_dimensions[col_letter].width = adjusted_width

        self.log(f"Successfully exported {len(self.df_SimpleHex)} heat exchangers to worksheet")
        return workbook

    def export_to_excel_com(self, workbook, sheet_name="Heat Exchangers"):
        """Export heat exchanger data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        # Convert DataFrame to list of lists for writing
        df_values = [self.df_SimpleHex.columns.tolist()] + self.df_SimpleHex.values.tolist()

        # Write header row with formatting
        for col, header in enumerate(df_values[0], 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text

        # Write data rows
        for row_idx, row_data in enumerate(df_values[1:], 2):
            for col_idx, value in enumerate(row_data, 1):
                cell = sheet.Cells(row_idx, col_idx)
                cell.Value = value
                # Apply alternate row coloring
                if row_idx % 2 == 0:
                    cell.Interior.Color = 0xFFFFCC  # Light yellow background

        # Auto-fit columns
        sheet.UsedRange.Columns.AutoFit()
        self.log(f"Heat exchanger data exported to sheet: {sheet_name}")


if __name__ == "__main__":
    # Test script for SimpleHex class
    import os
    from P2com import instantiate_P2DB

    # Define a log callback function
    def log_callback(message):
        print(message)

    # Path to save the test Excel file
    output_file = os.path.join(os.path.dirname(__file__), "test_heat_exchangers.xlsx")

    try:
        # Instantiate the PRO/II database connection
        P2DB, P2SRV = instantiate_P2DB("path_to_your_proii_file.pfd")  # Replace with your PRO/II file path

        # Create an instance of SimpleHex
        simple_hex = SimpleHex(P2DB, log_callback=log_callback)

        # Export data to an Excel file
        workbook = simple_hex.export_to_excel(sheet_name="HeatExchangers")

        # Save the workbook
        workbook.save(output_file)
        print(f"Excel file saved successfully: {output_file}")

    except Exception as e:
        print(f"An error occurred: {str(e)}")

    finally:
        # Release the PRO/II COM object
        if P2SRV is not None:
            P2SRV = None
            print("PRO/II connection closed.")