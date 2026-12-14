from typing import Any
import pythoncom
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import sqlite3
import pandas as pd
from P2com import instantiate_P2DB, cleanup_P2DB
import json
from prettytable import PrettyTable
from p2_base import P2Base
from cleanup_utils import cleanup_excel_com

class Compressors(P2Base):
    """
    A class to represent and process compressor data from a P2DB object.
    Attributes
    ----------
    P2DB : Any
        The P2DB object containing compressor data.
    compressor_data : dict
        A dictionary to store processed compressor data.
    df_compressors : pd.DataFrame
        A DataFrame to store compressor data in tabular form.
    Methods
    -------
    compressor_calc():
        Processes and calculates compressor data from the P2DB object.
    create_dataframe():
        Creates a DataFrame from the processed compressor data.
    write_to_excel(file_path: str):
        Writes the compressor data to an Excel file.
    """
    
    def __init__(self, P2DB: Any, log_callback=None):
        """Initialize Compressors class with P2DB connection and optional logging.
        
        Args:
            P2DB: PRO/II database connection
            log_callback: Optional callback function for logging
        """
        super().__init__(P2DB, log_callback)
        self.number_of_compressors = self.P2DB.GetObjectCount("Compressor")
        self.log(f"Found {self.number_of_compressors} compressor units")
        self.compressor_calc()
        self.df_compressors = self.create_dataframe()

    def compressor_calc(self):
        """Process compressor data and store in dictionary."""
        self.log("Creating compressor dictionary...")
        self.compressor_data = {}
        nCompressor = self.P2DB.GetObjectCount("Compressor")
        oThermoGlob = self.P2DB.ActivateObject("ThermoGlob", "THERMOGLOB")
        DefaultMethod = oThermoGlob.GetAttribute("DfltMethCal")

        if nCompressor != 0:
            for i in range(nCompressor):
                CompressorName = self.P2DB.GetObjectNames("Compressor", i)
                oCompressor = self.P2DB.ActivateObject("Compressor", CompressorName)
                UnitName = oCompressor.GetAttribute("UnitName")
                CalcMethodFlag = oCompressor.GetAttribute("CalcMethodFlag")
                CalcMethod = 'GPSA' if CalcMethodFlag == 1 else 'ASTM'
                CurrentFeeds = oCompressor.GetAttribute("CurrentFeeds")
                CurrentProducts = oCompressor.GetAttribute("CurrentProducts")
                ActVolVapFlow = oCompressor.GetAttribute("ActVolVapFlow")
                TempCalc = oCompressor.GetAttribute("TempCalc")
                PressCalc = oCompressor.GetAttribute("PressCalc")
                PressOutCalc = oCompressor.GetAttribute("PressOutCalc")
                PressDropCalc = oCompressor.GetAttribute("PressDropCalc")
                PressRatioCalc = oCompressor.GetAttribute("PressRatioCalc")
                HeadCalc = oCompressor.GetAttribute("HeadCalc")
                AdiabaticHead = oCompressor.GetAttribute("AdiabaticHead")
                PolytropicHead = oCompressor.GetAttribute("PolytropicHead")
                WorkActualCalc = oCompressor.GetAttribute("WorkActualCalc")
                WorkAdiaCalc = oCompressor.GetAttribute("WorkAdiaCalc")
                WorkPolyCalc = oCompressor.GetAttribute("WorkPolyCalc")
                WorkTheoCalc = oCompressor.GetAttribute("WorkTheoCalc")
                IsenCoeffCalc = oCompressor.GetAttribute("IsenCoeffCalc")
                PolyCoeffCalc = oCompressor.GetAttribute("PolyCoeffCalc")
                EffAdiaIn = oCompressor.GetAttribute("EffAdiaIn")
                EffAdiaCalc = oCompressor.GetAttribute("EffAdiaCalc")
                EffPolyIn = oCompressor.GetAttribute("EffPolyIn")
                EffPolyCalc = oCompressor.GetAttribute("EffPolyCalc")
                AfterCoolerFlag = oCompressor.GetAttribute("AfterCoolerFlag")
                if AfterCoolerFlag == 1:
                    AftCoolerUsed = 'Yes'
                    AcDutyCalc = oCompressor.GetAttribute("AcDutyCalc")
                    AcTempCalc = oCompressor.GetAttribute("AcTempCalc")
                    AcPressDropCalc = oCompressor.GetAttribute("AcPressDropCalc")
                else:
                    AftCoolerUsed = 'No'
                    AcDutyCalc = 'n/a'
                    AcTempCalc = 'n/a'
                    AcPressDropCalc = 'n/a'

                ThermoMethod = oCompressor.GetAttribute("MethodData", 0) or DefaultMethod

                self.compressor_data[CompressorName] = {
                    "UnitName": UnitName,
                    "CalcMethod": CalcMethod,
                    "CurrentFeeds": CurrentFeeds,
                    "CurrentProducts": CurrentProducts,
                    "ActVolVapFlow": ActVolVapFlow,
                    "TempCalc": TempCalc,
                    "PressCalc": PressCalc,
                    "PressOutCalc": PressOutCalc,
                    "PressDropCalc": PressDropCalc,
                    "PressRatioCalc": PressRatioCalc,
                    "HeadCalc": HeadCalc,
                    "AdiabaticHead": AdiabaticHead,
                    "PolytropicHead": PolytropicHead,
                    "WorkActualCalc": WorkActualCalc,
                    "WorkAdiaCalc": WorkAdiaCalc,
                    "WorkPolyCalc": WorkPolyCalc,
                    "WorkTheoCalc": WorkTheoCalc,
                    "IsenCoeffCalc": IsenCoeffCalc,
                    "PolyCoeffCalc": PolyCoeffCalc,
                    "EffAdiaIn": EffAdiaIn,
                    "EffAdiaCalc": EffAdiaCalc,
                    "EffPolyIn": EffPolyIn,
                    "EffPolyCalc": EffPolyCalc,
                    "AftCoolerUsed": AftCoolerUsed,
                    "AcDutyCalc": AcDutyCalc,
                    "AcTempCalc": AcTempCalc,
                    "AcPressDropCalc": AcPressDropCalc,
                    "ThermoMethod": ThermoMethod
                }
        self.log(f"Processed {len(self.compressor_data)} compressors")

    def create_dataframe(self):
        return pd.DataFrame.from_dict(self.compressor_data, orient='index')
         
    def write_to_csv(self, file_path: str):
        self.df_compressors.to_csv(file_path, index=True)

    def write_to_json(self, file_path: str):
        """Write compressor data to a JSON file."""
        self.log("Writing data to JSON file...")
        try:
            self.df_compressors.to_json(file_path, orient='index', indent=4)
            self.log(f"Successfully wrote data to {file_path}")
        except Exception as e:
            self.log(f"Error writing to JSON file: {e}")

    def write_to_text(self, file_path: str):
        table = PrettyTable()
        table.field_names = ["CompressorName"] + list(next(iter(self.compressor_data.values())).keys())
        
        for compressor_name, data in self.compressor_data.items():
            row = [compressor_name] + list(data.values())
            table.add_row(row)
        
        with open(file_path, 'w') as file:
            file.write(table.get_string())

    def write_to_sql(self, db_path: str):
        """Write compressor data to an SQLite database."""
        self.log("Writing data to SQLite database...")
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS compressors (
                    sim_name TEXT,
                    CompressorName TEXT,
                    UnitName TEXT,
                    CalcMethod TEXT,
                    CurrentFeeds INTEGER,
                    CurrentProducts INTEGER,
                    ActVolVapFlow REAL,
                    TempCalc REAL,
                    PressCalc REAL,
                    PressOutCalc REAL,
                    PressDropCalc REAL,
                    PressRatioCalc REAL,
                    HeadCalc REAL,
                    AdiabaticHead REAL,
                    PolytropicHead REAL,
                    WorkActualCalc REAL,
                    WorkAdiaCalc REAL,
                    WorkPolyCalc REAL,
                    WorkTheoCalc REAL,
                    IsenCoeffCalc REAL,
                    PolyCoeffCalc REAL,
                    EffAdiaIn REAL,
                    EffAdiaCalc REAL,
                    EffPolyIn REAL,
                    EffPolyCalc REAL,
                    AftCoolerUsed TEXT,
                    AcDutyCalc REAL,
                    AcTempCalc REAL,
                    AcPressDropCalc REAL,
                    ThermoMethod TEXT
                )
            ''')
            for compressor_name, data in self.compressor_data.items():
                cursor.execute('''
                    INSERT OR REPLACE INTO compressors (
                        sim_name,CompressorName, UnitName, CalcMethod, CurrentFeeds, CurrentProducts, ActVolVapFlow, TempCalc, 
                        PressCalc, PressOutCalc, PressDropCalc, PressRatioCalc, HeadCalc, AdiabaticHead, PolytropicHead, 
                        WorkActualCalc, WorkAdiaCalc, WorkPolyCalc, WorkTheoCalc, IsenCoeffCalc, PolyCoeffCalc, EffAdiaIn, 
                        EffAdiaCalc, EffPolyIn, EffPolyCalc, AftCoolerUsed, AcDutyCalc, AcTempCalc, AcPressDropCalc, ThermoMethod
                    ) VALUES (?,?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    self.SimName,compressor_name, data['UnitName'], data['CalcMethod'], data['CurrentFeeds'], data['CurrentProducts'], 
                    data['ActVolVapFlow'], data['TempCalc'], data['PressCalc'], data['PressOutCalc'], data['PressDropCalc'], 
                    data['PressRatioCalc'], data['HeadCalc'], data['AdiabaticHead'], data['PolytropicHead'], data['WorkActualCalc'], 
                    data['WorkAdiaCalc'], data['WorkPolyCalc'], data['WorkTheoCalc'], data['IsenCoeffCalc'], data['PolyCoeffCalc'], 
                    data['EffAdiaIn'], data['EffAdiaCalc'], data['EffPolyIn'], data['EffPolyCalc'], data['AftCoolerUsed'], 
                    data['AcDutyCalc'], data['AcTempCalc'], data['AcPressDropCalc'], data['ThermoMethod']
                ))
            conn.commit()
            conn.close()
            self.log(f"Successfully wrote {len(self.compressor_data)} compressors to database")
        except Exception as e:
            self.log(f"Error writing to database: {e}")

    def write_to_excel(self, workbook=None, sheet_name="Compressors"):
        """Write compressor data to an Excel workbook with improved formatting."""
        self.log("Starting Excel export...")
        
        if workbook is None:
            workbook = Workbook()
            
        worksheet = workbook.create_sheet(sheet_name)
        
        # Define styles
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="305496", end_color="305496", fill_type="solid")
        alt_fill =  PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")
        unit_font = Font(italic=True, size=10)
        
        # Define headers and units
        headers_and_units = {
            'Compressor name': '',
            'Description': '',
            'Calculation Method': '',
            'Current Feeds': '',
            'Current Products': '', 
            'Actual Volume Vapor Flowrate (at inlet)': 'M3/SEC',
            'Outlet Temperature': 'K',
            'Inlet Pressure': 'KPA',
            'Outlet Pressure': 'KPA',
            'Pressure Rise': 'KPA',
            'Pressure Ratio': '',
            'Actual Head': 'M',
            'Adiabatic Head': 'M',
            'Polytropic Head': 'M',
            'Actual Work': 'KW',
            'Adiabtic Work': 'KW',
            'Polytropic Work': 'KW',
            'Theoretical Work': 'KW',
            'Isentropic coefficient': '',
            'Polytropic coefficient': '',
            'Thermo Set': '',
            'Adiabatic efficiency (user entry)': '%',
            'Adiabatic efficiency (PRO/II calculation)': '%',
            'Polytropic efficiency (user entry)': '%',
            'Polytropic efficiency (PRO/II calculation)': '%',
            'Aftercooler used?': '',
            'Aftercooler duty': 'KW',
            'Aftercooler outlet temperature': 'K',
            'Aftercooler outlet pressure': 'KPA'
        }

        # Write headers and units with formatting
        for idx, (header, unit) in enumerate(headers_and_units.items(), 1):
            # Write header
            cell = worksheet.cell(row=idx, column=1, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell = worksheet.cell(row=idx, column=2, value=unit)
            cell.font = header_font
            cell.fill = header_fill
        

        # Set initial column widths
        worksheet.column_dimensions['A'].width = 40
        worksheet.column_dimensions['B'].width = 15

        # Write data for each compressor
        col_start = 3
        for compressor_name, data in self.compressor_data.items():
            # Set column width
            worksheet.column_dimensions[get_column_letter(col_start)].width = 20
            
            data_mapping = {
                1: compressor_name,
                2: data['UnitName'],
                3: data['CalcMethod'],
                4: data['CurrentFeeds'],
                5: data['CurrentProducts'],
                6: data['ActVolVapFlow'],
                7: data['TempCalc'],
                8: data['PressCalc'],
                9: data['PressOutCalc'],
                10: data['PressDropCalc'],
                11: data['PressRatioCalc'],
                12: data['HeadCalc'],
                13: data['AdiabaticHead'],
                14: data['PolytropicHead'],
                15: data['WorkActualCalc'],
                16: data['WorkAdiaCalc'],
                17: data['WorkPolyCalc'],
                18: data['WorkTheoCalc'],
                19: data['IsenCoeffCalc'],
                20: data['PolyCoeffCalc'],
                21: data['ThermoMethod'],
                22: data['EffAdiaIn'],
                23: data['EffAdiaCalc'],
                24: data['EffPolyIn'],
                25: data['EffPolyCalc'],
                26: data['AftCoolerUsed'],
                27: data['AcDutyCalc'],
                28: data['AcTempCalc'],
                29: data['AcPressDropCalc']
            }

            # Write data with formatting


            for row, value in data_mapping.items():
                cell = worksheet.cell(row=row, column=col_start, value=value)
                # Apply number formatting for numerical values
                if isinstance(value, (int, float)):
                    cell.number_format = '#,##0.00'
                # Apply alternating row colors
                cell.fill = alt_fill
                cell.alignment = Alignment(horizontal='center')
            
            col_start += 1

            for i in range(1, len(self.compressor_data) + 3):
                cell = worksheet.cell(row=1, column=i)
                cell.font = header_font
                cell.fill = header_fill

        # Add borders
        thin_border = Border(left=Side(style='thin'), right=Side(style='thin'),
                            top=Side(style='thin'), bottom=Side(style='thin'))
        
        for row in worksheet.iter_rows(min_row=1, max_row=worksheet.max_row, 
                                     max_col=worksheet.max_column):
            for cell in row:
                cell.border = thin_border
                
        num_compressors =len(self.compressor_data)
        # Set column widths for data columns
        if num_compressors > 0:
            for col in range(3, num_compressors + 3):
                worksheet.column_dimensions[get_column_letter(col)].width = 35

        # Freeze panes
        worksheet.freeze_panes = 'C1'

        self.log(f"Successfully exported {len(self.compressor_data)} compressors to worksheet")
        return workbook

    def write_to_excel_com(self, workbook, sheet_name="Compressors"):
        """Export compressor data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        # Convert DataFrame to list of lists for writing
        df_values = [self.df_compressors.columns.tolist()] + self.df_compressors.values.tolist()

        # Write header row with formatting
        for col, header in enumerate(df_values[0], 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text
            cell.WrapText = True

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
        # Set a maximum column width
        for col in range(1, len(df_values[0]) + 1):
            if sheet.Columns(col).ColumnWidth > 50:
                sheet.Columns(col).ColumnWidth = 50
                sheet.Columns(col).WrapText = True

        self.log(f"Compressor data exported to sheet: {sheet_name}")


if __name__ == '__main__':
    pass

