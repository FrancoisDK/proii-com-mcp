from typing import Any
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import sqlite3
import pandas as pd
import os
from P2com import instantiate_P2DB
from p2_base import P2Base

class Pumps(P2Base):
    def __init__(self, P2DB: Any, log_callback=None):
        """Initialize Pumps class with P2DB connection and optional logging.
        
        Args:
            P2DB: PRO/II database connection
            log_callback: Optional callback function for logging
        """
        super().__init__(P2DB, log_callback)
        self.number_of_pumps = self.P2DB.GetObjectCount("Pump")
        self.log(f"Found {self.number_of_pumps} pump units")
        self.pump_information()
        self.pump()

    def write_to_excel(self, workbook=None, sheet_name="Pumps"):
        """Write pump data to an Excel workbook with improved formatting."""
        self.log("Starting Excel export...")
        
        if workbook is None:
            workbook = Workbook()
            
        worksheet = workbook.create_sheet(sheet_name)
        
        # Define styles
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="305496", end_color="305496", fill_type="solid")
        alt_fill = PatternFill(start_color="FFFFCC", end_color="FFFFCC", fill_type="solid")
        unit_font = Font(italic=True, size=10)
        
        # Define headers and units
        headers_and_units = {
            'Pump name': '',
            'Description': '',
            'Temperature': 'K',
            'Pressure': 'KPA',
            'Pressure gain': 'KPA',
            'Pressure ratio': '',
            'Work': 'KW',
            'Head': 'M',
            'Efficiency (User entry)': '%',
            'Efficiency used by PRO/II': '%',
            'Actual Volumetric Flow': 'M3/SEC',
            'Actual Volumetric Outlet Flow': 'M3/SEC',
            'Thermo Set': '',
            'Current Feeds': '',
            'Current Products': ''
        }

        # Write headers and units with formatting
        for idx, (header, unit) in enumerate(headers_and_units.items(), 1):
            cell = worksheet.cell(row=idx, column=1, value=header)
            cell.font = header_font
            cell.fill = header_fill
            cell = worksheet.cell(row=idx, column=2, value=unit)
            cell.font = header_font
            cell.fill = header_fill

        # Set initial column widths
        worksheet.column_dimensions['A'].width = 40
        worksheet.column_dimensions['B'].width = 15

        # Write data for each pump
        col_start = 3
        for pump_name, data in self.pump_data.items():
            # Set column width
            worksheet.column_dimensions[get_column_letter(col_start)].width = 20
            
            data_mapping = {
                1: pump_name,
                2: data['UnitName'],
                3: data['TempCalc'],
                4: data['PressCalc'],
                5: data['PressDropCalc'],
                6: data['PressRatioCalc'],
                7: data['WorkCalc'],
                8: data['HeadCalc'],
                9: data['EffIn'],
                10: data['EffCalc'],
                11: data['FlowInletCalc'],
                12: data['FlowOutletCalc'],
                13: data['ThermoMethod'],
                14: ', '.join(data['Feeds']),
                15: ', '.join(data['Products'])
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

        for i in range(1, len(self.pump_data) + 3):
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

        num_pumps =len(self.pump_data)
        # Set column widths for data columns
        if num_pumps > 0:
            for col in range(3, num_pumps + 3):
                worksheet.column_dimensions[get_column_letter(col)].width = 35

        # Freeze panes
        worksheet.freeze_panes = 'C1'

        self.log(f"Successfully exported {len(self.pump_data)} pumps to worksheet")
        return workbook

    def write_to_sqlite(self, db_path: str):
        """Write pump data to an SQLite database."""
        self.log("Writing data to SQLite database...")
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Create table for pump data
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS pumps (
                    sim_name TEXT,
                    pump_name TEXT,
                    unit_name TEXT,
                    temp_calc REAL,
                    press_calc REAL,
                    press_drop_calc REAL,
                    press_ratio_calc REAL,
                    work_calc REAL,
                    head_calc REAL,
                    eff_in REAL,
                    eff_calc REAL,
                    flow_inlet_calc REAL,
                    flow_outlet_calc REAL,
                    thermo_method TEXT
                )
            ''')
            
            # Create table for feed data
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS feeds (
                    sim_name TEXT,
                    pump_name TEXT,
                    feed_name TEXT
                )
            ''')
            
            # Create table for product data
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS products (
                    sim_name TEXT,
                    pump_name TEXT,
                    product_name TEXT
                )
            ''')
            
            # Insert pump data
            for pump_name, pump_info in self.pump_data.items():
                cursor.execute('''
                    INSERT INTO pumps (
                        sim_name, pump_name, unit_name, temp_calc, press_calc, press_drop_calc, press_ratio_calc,
                        work_calc, head_calc, eff_in, eff_calc, flow_inlet_calc, flow_outlet_calc, thermo_method
                    ) VALUES (?,?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    self.SimName, pump_name, pump_info["UnitName"], pump_info["TempCalc"], pump_info["PressCalc"],
                    pump_info["PressDropCalc"], pump_info["PressRatioCalc"], pump_info["WorkCalc"],
                    pump_info["HeadCalc"], pump_info["EffIn"], pump_info["EffCalc"], pump_info["FlowInletCalc"],
                    pump_info["FlowOutletCalc"], pump_info["ThermoMethod"]
                ))
                
                # Insert feed data
                for feed_name in pump_info["Feeds"]:
                    cursor.execute('''
                        INSERT INTO feeds (sim_name, pump_name, feed_name) VALUES (?, ?, ?)
                    ''', (self.SimName, pump_name, feed_name))
                
                # Insert product data
                for product_name in pump_info["Products"]:
                    cursor.execute('''
                        INSERT INTO products (sim_name, pump_name, product_name) VALUES (?, ?, ?)
                    ''', (self.SimName, pump_name, product_name))
            
            conn.commit()
            conn.close()
            self.log(f"Successfully wrote {len(self.pump_data)} pumps to database")
        except Exception as e:
            self.log(f"Error writing to database: {e}")

    def csv_write(self, file_path: str):
        """Write pump data to a CSV file."""
        self.log("Writing data to CSV file...")
        try:
            # Create a list of dictionaries to hold the pump data
            pump_data_list = []
            for pump_name, pump_info in self.pump_data.items():
                pump_data = {
                    "SimName": self.SimName,
                    "PumpName": pump_name,
                    "UnitName": pump_info["UnitName"],
                    "TempCalc": pump_info["TempCalc"],
                    "PressCalc": pump_info["PressCalc"],
                    "PressDropCalc": pump_info["PressDropCalc"],
                    "PressRatioCalc": pump_info["PressRatioCalc"],
                    "WorkCalc": pump_info["WorkCalc"],
                    "HeadCalc": pump_info["HeadCalc"],
                    "EffIn": pump_info["EffIn"],
                    "EffCalc": pump_info["EffCalc"],
                    "FlowInletCalc": pump_info["FlowInletCalc"],
                    "FlowOutletCalc": pump_info["FlowOutletCalc"],
                    "ThermoMethod": pump_info["ThermoMethod"],
                    "Feeds": ", ".join(pump_info["Feeds"]),
                    "Products": ", ".join(pump_info["Products"])
                }

                
                pump_data_list.append(pump_data)
            
            # Convert the list of dictionaries to a DataFrame
            df = pd.DataFrame(pump_data_list)
            
            # Write the DataFrame to a CSV file
            df.to_csv(file_path, index=False)
            self.log(f"Successfully wrote {len(self.pump_data)} pumps to CSV")
        except Exception as e:
            self.log(f"Error writing to CSV: {e}")

    def pump_information(self):
        self.excel_pump_structure={"A1":"Pump name",
                                   "A2":"Description",
                                   "A3":"Temperature",
                                   "B3":"K",
                                   "A4":"Pressure",
                                   "B4":"KPA",
                                   "A5":"Pressure gain",
                                   "B5":"KPA",
                                   "A6":"Pressure ratio",
                                   "B6":"",
                                   "A7":"Work",
                                   "B7":"KW",
                                   "A8":"Head",
                                   "B8":"M",
                                   "A9":"Efficiency (User entry)",
                                   "B9":"%",
                                   "A10":"Efficiency used by PRO/II",
                                   "B10":"%",
                                   "A11":"Actual Volumetric Flow",
                                   "B11":"M3/SEC",
                                   "A12":"Actual Volumetric Outlet Flow",
                                   "B12":"M3/SEC",
                                   "A13":"Thermo Set",
                                   "A14":"Current Feeds",
                                   "A15":"Current Products"}
       

    def pump(self):     
        """
        Retrieves and processes pump data from the P2DB database.

        This method initializes the pump data by querying the P2DB database for pump objects,
        activating each pump object, and extracting relevant attributes. The extracted data
        is stored in the `self.pump_data` dictionary, with each pump's name as the key and
        its attributes as the value.

        Attributes:
            self.nPump (int): The number of pump objects in the database.
            self.oThermoGlob: The activated ThermoGlob object.
            self.pump_data (dict): A dictionary containing pump data, where each key is a pump name
                       and its attributes as the value.

        Pump Attributes:
            UnitName (str): The unit name of the pump.
            TempCalc (float): The calculated temperature of the pump.
            PressCalc (float): The calculated pressure of the pump.
            PressDropCalc (float): The calculated pressure drop of the pump.
            PressRatioCalc (float): The calculated pressure ratio of the pump.
            WorkCalc (float): The calculated work of the pump.
            HeadCalc (float): The calculated head of the pump.
            EffIn (float): The input efficiency of the pump.
            EffCalc (float): The calculated efficiency of the pump.
            FlowInletCalc (float): The calculated inlet flow of the pump.
            FlowOutletCalc (float): The calculated outlet flow of the pump.
            CurrentFeeds (int): The number of current feeds to the pump.
            CurrentProducts (int): The number of current products from the pump.
            ThermoMethod (str): The thermodynamic method used, defaulting to `self.DefaultMethod` if not specified.
            Feeds (list): A list of feed names to the pump.
            Products (list): A list of product names from the pump.
        """
        self.log("Creating pump dictionary...")
        self.nPump: int = 0
        self.nPump = self.P2DB.GetObjectCount("Pump")
        self.oThermoGlob = self.P2DB.ActivateObject("ThermoGlob","THERMOGLOB")
        self.DefaultMethod =self.oThermoGlob.GetAttribute("DfltMethCal")
        self.pump_data = {}
        for i in range(0, self.nPump):
            PumpName = self.P2DB.GetObjectNames("Pump", i)
            self.log(f"Processing pump: {PumpName}")
            oPump = self.P2DB.ActivateObject("Pump", PumpName)
            pump_info = {
                "UnitName": oPump.GetAttribute("UnitName"),
                "TempCalc": oPump.GetAttribute("TempCalc"),
                "PressCalc": oPump.GetAttribute("PressCalc"),
                "PressDropCalc": oPump.GetAttribute("PressDropCalc"),
                "PressRatioCalc": oPump.GetAttribute("PressRatioCalc"),
                "WorkCalc": oPump.GetAttribute("WorkCalc"),
                "HeadCalc": oPump.GetAttribute("HeadCalc"),
                "EffIn": oPump.GetAttribute("EffIn"),
                "EffCalc": oPump.GetAttribute("EffCalc"),
                "FlowInletCalc": oPump.GetAttribute("FlowInletCalc"),
                "FlowOutletCalc": oPump.GetAttribute("FlowOutletCalc"),
                "CurrentFeeds": oPump.GetAttribute("CurrentFeeds"),
                "CurrentProducts": oPump.GetAttribute("CurrentProducts"),
                "ThermoMethod": oPump.GetAttribute("MethodData", 0) or self.DefaultMethod,
                "Feeds": [],
                "Products": []
            }
            for n in range(0, pump_info["CurrentFeeds"]):
                feedName = oPump.GetAttribute("FeedData", n)
                pump_info["Feeds"].append(feedName)
            for n in range(0, pump_info["CurrentProducts"]):
                productName = oPump.GetAttribute("ProductData", n)
                pump_info["Products"].append(productName)
            self.pump_data[PumpName] = pump_info

        self.log(f"Processed {len(self.pump_data)} pumps")

    def write_to_excel_com(self, workbook, sheet_name="Pumps"):
        """Export pump data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        # Define headers with units
        headers = [
            "Pump Name", "Flow Rate (m³/h)", "Inlet Pressure (barg)",
            "Outlet Pressure (barg)", "Pressure Rise (barg)", "Efficiency (%)",
            "Power (kW)", "NPSH Required (m)", "NPSH Available (m)",
            "Inlet Temperature (°C)", "Outlet Temperature (°C)",
            "Head (m)", "Head Required (m)", "Curve Reference"
        ]

        # Write header row with formatting
        for col, header in enumerate(headers, 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text

        # Write pump data
        row = 2
        for pump_name, pump_data in self.pump_data.items():
            col = 1
            # Pump name
            sheet.Cells(row, col).Value = pump_name; col += 1
            # Flow rate
            sheet.Cells(row, col).Value = pump_data.get("Flow Rate", ""); col += 1
            # Inlet pressure
            sheet.Cells(row, col).Value = pump_data.get("Inlet Pressure", ""); col += 1
            # Outlet pressure
            sheet.Cells(row, col).Value = pump_data.get("Outlet Pressure", ""); col += 1
            # Pressure rise
            sheet.Cells(row, col).Value = pump_data.get("Pressure Rise", ""); col += 1
            # Efficiency
            sheet.Cells(row, col).Value = pump_data.get("Efficiency", ""); col += 1
            # Power
            sheet.Cells(row, col).Value = pump_data.get("Power", ""); col += 1
            # NPSH required
            sheet.Cells(row, col).Value = pump_data.get("NPSH Required", ""); col += 1
            # NPSH available
            sheet.Cells(row, col).Value = pump_data.get("NPSH Available", ""); col += 1
            # Inlet temperature
            sheet.Cells(row, col).Value = pump_data.get("Inlet Temperature", ""); col += 1
            # Outlet temperature
            sheet.Cells(row, col).Value = pump_data.get("Outlet Temperature", ""); col += 1
            # Head
            sheet.Cells(row, col).Value = pump_data.get("Head", ""); col += 1
            # Head required
            sheet.Cells(row, col).Value = pump_data.get("Head Required", ""); col += 1
            # Curve reference
            sheet.Cells(row, col).Value = pump_data.get("Curve Reference", "")

            # Apply alternate row coloring
            if row % 2 == 0:
                rng = sheet.Range(sheet.Cells(row, 1), sheet.Cells(row, len(headers)))
                rng.Interior.Color = 0xFFFFCC  # Light yellow background
            row += 1

        # Auto-fit columns
        sheet.UsedRange.Columns.AutoFit()
        self.log(f"Pump data exported to sheet: {sheet_name}")


if __name__ == '__main__':
    pass



