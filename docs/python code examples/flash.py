from openpyxl import Workbook
from openpyxl.utils.cell import get_column_letter 
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from prettytable import PrettyTable
import pythoncom
import json
import sqlite3
import pandas as pd
from P2com import instantiate_P2DB, cleanup_P2DB
from p2_base import P2Base
from cleanup_utils import cleanup_excel_com


class Flash(P2Base):
    def __init__(self, P2DB, log_callback=None):
        """Initialize Flash class with P2DB connection and optional logging.
        
        Args:
            P2DB: PRO/II database connection
            log_callback: Optional callback function for logging
        """
        super().__init__(P2DB, log_callback)
        self.number_of_flashes = self.P2DB.GetObjectCount("Flash")
        self.log(f"Found {self.number_of_flashes} flash units")
        self.flash_data_format()
        self.flash_calculate()

    def FlashType(self, value: int):
        dict = {
            1: 'Isothermal',
            2: 'Adiabatic',
            3: 'Isentropic',
            8: 'Dew Point',
            9: 'Water Dew Point',
            10: 'HC Dew Point',
            11: 'Bubble',
            12: 'Spec'
        }
        return dict.get(value, "None")

    def flash_calculate(self):
        """Calculate flash parameters and store in dictionary."""
        self.log("Starting flash calculations...")
        
        oThermoGlob = self.P2DB.ActivateObject("ThermoGlob", "THERMOGLOB")
        DefaultMethod = oThermoGlob.GetAttribute("DfltMethCal")
        self.flash_dict = {}
        maxFeedCount = 1

        for i in range(0, self.number_of_flashes):
            FlashName = self.P2DB.GetObjectNames("Flash", i)
            self.log(f"Processing flash unit: {FlashName}")
            oFlash = self.P2DB.ActivateObject("Flash", FlashName)
            UnitName = oFlash.GetAttribute("UnitName")
            TempCalc = oFlash.GetAttribute("TempCalc")
            PressCalc = oFlash.GetAttribute("PressCalc")
            PressDropCalc = oFlash.GetAttribute("PressDropCalc")
            DutyCalc = oFlash.GetAttribute("DutyCalc")
            CurrentFeeds = oFlash.GetAttribute("CurrentFeeds")
            CurrentProducts = oFlash.GetAttribute("CurrentProducts")
            ThermoMethodInt = oFlash.GetAttribute("MethodData", 0)
            if ThermoMethodInt == '':
                ThermoMethod = DefaultMethod
            else:
                ThermoMethod = ThermoMethodInt
            FlashMethod = self.FlashType(oFlash.GetAttribute("Type"))

            self.flash_dict[FlashName] = {
                "UnitName": UnitName,
                "TempCalc": TempCalc,
                "PressCalc": PressCalc,
                "PressDropCalc": PressDropCalc,
                "DutyCalc": DutyCalc,
                "CurrentFeeds": CurrentFeeds,
                "CurrentProducts": CurrentProducts,
                "ThermoMethod": ThermoMethod,
                "FlashMethod": FlashMethod,
                "ProductStoreData": [],
                "ProductData": [],
                "FeedData": []
            }

            for n in range(0, CurrentProducts):
                ProdStoreData = oFlash.GetAttribute("ProductStoreData", n)
                ProdData = oFlash.GetAttribute("ProductData", n)
                self.flash_dict[FlashName]["ProductStoreData"].append(ProdStoreData)
                self.flash_dict[FlashName]["ProductData"].append(ProdData)

            for n in range(0, CurrentFeeds):
                FeedData = oFlash.GetAttribute("FeedData", n)
                self.flash_dict[FlashName]["FeedData"].append(FeedData)

            if CurrentFeeds > maxFeedCount:
                maxFeedCount = CurrentFeeds

        self.log("Flash calculations completed")

    def flash_data_format(self):
        self.flash_data_structure = {
            'A1': 'Flash name',
            'A2': 'Description',
            'A3': 'Temperature',
            'B3': 'K',
            'A4': 'Pressure',
            'B4': 'KPA',
            'A5': 'Pressure Drop',
            'B5': 'KPA',
            'A6': 'Duty',
            'B6': 'KW',
            'A7': 'Current Feeds',
            'A8': 'Current Products',
            'A9': 'Thermo Set',
            'A10': 'Flash Type',
            'A11': 'Vapor Product',
            'A12': 'Liquid (light) Product',
            'A13': 'Water or heavy liquid Product',
            'A14': 'Solid Product',
            'A15': 'Vapor + Liquid Product',
            'A16': 'Undefined Product'
        }           

    def write_to_excel(self, workbook=None, sheet_name="Flash"):
        """Write flash data to an Excel workbook with enhanced formatting."""
        if workbook is None:
            workbook = Workbook()
        
        self.log("Processing flash data...")
        worksheet = workbook.create_sheet(sheet_name)

        # Define styles
        alt_fill = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")  # Light gray
        
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )

        # Write headers
        headers = [
            "Flash Name",
            "Description",
            "Temperature (K)",
            "Pressure (KPA)",
            "Pressure Drop (KPA)",
            "Duty (KW)",
            "Current Feeds",
            "Current Products",
            "Thermo Set",
            "Flash Type",
            "Vapor Product",
            "Liquid (light) Product",
            "Water or heavy liquid Product",
            "Solid Product",
            "Vapor + Liquid Product",
            "Undefined Product"
        ]
        for col_idx, header in enumerate(headers, 1):
            cell = worksheet.cell(row=1, column=col_idx, value=header)
            cell.border = thin_border
            cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")
            worksheet.column_dimensions[get_column_letter(col_idx)].width = 20

        # Write data for each flash
        for row_idx, (flash_name, data) in enumerate(self.flash_dict.items(), start=2):
            row_values = [
                flash_name,
                data['UnitName'],
                data['TempCalc'],
                data['PressCalc'],
                data['PressDropCalc'],
                data['DutyCalc'],
                data['CurrentFeeds'],
                data['CurrentProducts'],
                data['ThermoMethod'],
                data['FlashMethod']
            ]
            # Add up to 6 product data (pad with empty string if less)
            products = data['ProductData']
            row_values.extend(products[:6] + [''] * (6 - len(products)))

            for col_idx, value in enumerate(row_values, 1):
                cell = worksheet.cell(row=row_idx, column=col_idx, value=value)
                cell.border = thin_border
                cell.alignment = Alignment(horizontal='center', vertical='center')
                if isinstance(value, (int, float)):
                    cell.number_format = '#,##0.00'
                if row_idx % 2 == 0:
                    cell.fill = alt_fill

        # Freeze panes
        worksheet.freeze_panes = 'B2'

        self.log(f"Successfully exported {len(self.flash_dict)} flash units to worksheet")
        return workbook

    def create_pretty_table(self) -> PrettyTable:
        """Create a formatted table of flash data using PrettyTable.
       
        Returns:
            PrettyTable: A formatted table containing all flash data.
       
        The method:
        1. Creates a PrettyTable with headers based on flash_data_structure
        2. Adds data from flash_dict for each flash unit
        3. Returns the formatted table
        """
        # Initialize PrettyTable with headers
        table = PrettyTable()
       
        # Define headers based on flash_data_structure
        headers = [
            "Flash Name",
            "Description",
            "Temperature (K)",
            "Pressure (KPA)",
            "Pressure Drop (KPA)",
            "Duty (KW)",
            "Current Feeds",
            "Current Products",
            "Thermo Set",
            "Flash Type"
        ]
       
        # Add product type headers
        product_types = [
            "Vapor Product",
            "Liquid (light) Product",
            "Water or heavy liquid Product",
            "Solid Product",
            "Vapor + Liquid Product",
            "Undefined Product"
        ]
        headers.extend(product_types)
       
        # Set the field names
        table.field_names = headers
       
        # Add rows for each flash unit
        for flash_name, flash_info in self.flash_dict.items():
            row = [
                flash_name,
                flash_info["UnitName"],
                flash_info["TempCalc"],
                flash_info["PressCalc"],
                flash_info["PressDropCalc"],
                flash_info["DutyCalc"],
                flash_info["CurrentFeeds"],
                flash_info["CurrentProducts"],
                flash_info["ThermoMethod"],
                flash_info["FlashMethod"]
            ]
           
            # Add product data (padding with empty strings if needed)
            products = flash_info["ProductData"]
            row.extend(products + [''] * (6 - len(products)))
           
            table.add_row(row)
       
        # Configure table appearance
        table.align = 'l'  # Left align text
        table.max_width = 20  # Maximum column width
        table.hrules = True  # Horizontal lines
        table.vrules = True  # Vertical lines
       
        return table

    def write_to_text(self, file_path: str):
        """Write flash data to a text file using PrettyTable formatting.
       
        Args:
            file_path (str): The path where the text file will be saved.
        """
        table = self.create_pretty_table()
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(str(table))
            print(f"Text file successfully written to {file_path}")
        except Exception as e:
            print(f"Error saving text file: {e}")

    def write_to_json(self, file_path: str):
        """Write flash data to a JSON file.
       
        Args:
            file_path (str): The path where the JSON file will be saved.
        """
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.flash_dict, f, indent=4)
            print(f"JSON file successfully written to {file_path}")
        except Exception as e:
            print(f"Error saving JSON file: {e}")

    def write_to_sql(self, db_path: str):
        """Write flash data to a SQLite database.
       
        Args:
            db_path (str): The path where the SQLite database will be saved.
        """
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
       
        # Create table if it doesn't exist
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS flash_units (
                flash_name TEXT PRIMARY KEY,
                unit_name TEXT,
                temp_calc REAL,
                press_calc REAL,
                press_drop_calc REAL,
                duty_calc REAL,
                current_feeds INTEGER,
                current_products INTEGER,
                thermo_method TEXT,
                flash_method TEXT
            )
        ''')
       
        # Create products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS flash_products (
                flash_name TEXT,
                product_index INTEGER,
                product_data TEXT,
                product_store_data TEXT,
                FOREIGN KEY (flash_name) REFERENCES flash_units (flash_name),
                PRIMARY KEY (flash_name, product_index)
            )
        ''')
       
        # Create feeds table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS flash_feeds (
                flash_name TEXT,
                feed_index INTEGER,
                feed_data TEXT,
                FOREIGN KEY (flash_name) REFERENCES flash_units (flash_name),
                PRIMARY KEY (flash_name, feed_index)
            )
        ''')
       
        try:
            # Insert flash unit data
            for flash_name, flash_info in self.flash_dict.items():
                cursor.execute('''
                    INSERT OR REPLACE INTO flash_units VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    flash_name,
                    flash_info["UnitName"],
                    flash_info["TempCalc"],
                    flash_info["PressCalc"],
                    flash_info["PressDropCalc"],
                    flash_info["DutyCalc"],
                    flash_info["CurrentFeeds"],
                    flash_info["CurrentProducts"],
                    flash_info["ThermoMethod"],
                    flash_info["FlashMethod"]
                ))
               
                # Insert product data
                for idx, (prod_data, store_data) in enumerate(zip(
                    flash_info["ProductData"],
                    flash_info["ProductStoreData"]
                )):
                    cursor.execute('''
                        INSERT OR REPLACE INTO flash_products VALUES (?, ?, ?, ?)
                    ''', (flash_name, idx, str(prod_data), str(store_data)))
               
                # Insert feed data
                for idx, feed_data in enumerate(flash_info["FeedData"]):
                    cursor.execute('''
                        INSERT OR REPLACE INTO flash_feeds VALUES (?, ?, ?)
                    ''', (flash_name, idx, str(feed_data)))
           
            conn.commit()
            print(f"SQLite database successfully written to {db_path}")
        except Exception as e:
            conn.rollback()
            print(f"Error writing to SQLite database: {e}")
        finally:
            conn.close()

    def write_to_excel_com(self, workbook, sheet_name="Flash"):
        """Export flash data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        # Headers for flash data
        headers = [
            "Flash Name", "Flash Type", "Temperature (°C)", "Pressure (barg)",
            "Vapor Fraction", "Heat Duty (kW)", "Inlet Streams", "Outlet Streams"
        ]

        # Write header row with formatting
        for col, header in enumerate(headers, 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text

        # Write flash data
        row = 2
        for flash_name, flash_data in self.flash_dict.items():
            col = 1
            sheet.Cells(row, col).Value = flash_name; col += 1
            sheet.Cells(row, col).Value = flash_data.get("Flash Type", ""); col += 1
            sheet.Cells(row, col).Value = flash_data.get("Temperature", ""); col += 1
            sheet.Cells(row, col).Value = flash_data.get("Pressure", ""); col += 1
            sheet.Cells(row, col).Value = flash_data.get("Vapor Fraction", ""); col += 1
            sheet.Cells(row, col).Value = flash_data.get("Heat Duty", ""); col += 1
            sheet.Cells(row, col).Value = ", ".join(flash_data.get("Inlet Streams", [])); col += 1
            sheet.Cells(row, col).Value = ", ".join(flash_data.get("Outlet Streams", []))

            # Apply alternate row coloring
            if row % 2 == 0:
                rng = sheet.Range(sheet.Cells(row, 1), sheet.Cells(row, len(headers)))
                rng.Interior.Color = 0xFFFFCC  # Light yellow background
            row += 1

        # Auto-fit columns
        sheet.UsedRange.Columns.AutoFit()
        # Set a maximum column width and enable text wrapping for wide columns
        for col in range(1, len(headers) + 1):
            if sheet.Columns(col).ColumnWidth > 50:
                sheet.Columns(col).ColumnWidth = 50
                sheet.Columns(col).WrapText = True

        self.log(f"Flash data exported to sheet: {sheet_name}")

if __name__ == '__main__':
    pass