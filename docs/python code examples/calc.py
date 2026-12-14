from typing import Any, Dict
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
from P2com import instantiate_P2DB
import sqlite3
import json
import csv
import os
from prettytable import PrettyTable
from p2_base import P2Base


class Calculator(P2Base):
    def __init__(self, P2DB, log_callback=None):
        """Initialize Calculator class with P2DB connection and optional logging.
        
        Args:
            P2DB: PRO/II database connection
            log_callback: Optional callback function for logging
        """
        super().__init__(P2DB, log_callback)
        self.number_of_calculators = self.P2DB.GetObjectCount("Calculator")
        self.calculators = []  # Initialize calculators list
        self.create_calculator_dictionary()

    def IsNAPro(self, val: Any) -> Any:
        """
        Checks if a value is considered 'Not Available' (n/a) based on specific conditions.
        Args:
            val (Any): The value to check.
        Returns:
            Any: 'n/a' if the value meets the conditions for being not available, otherwise the original value.
        """
        if val is None or val <= -1E30 or val == -2111111111:
                return 'n/a'
        return val
    
    def create_calculator_dictionary(self) -> Dict[str, Dict[str, Any]]:
        """
        Creates a dictionary containing data for each calculator object in the P2DB.
        The dictionary includes the unit name, results, constants, and parameters for each calculator.
        The results, constants, and parameters are stored in nested dictionaries with their respective names as keys.
        Returns:
            dict: A dictionary where each key is a calculator name and the value is another dictionary containing:
                - "UnitName" (str): The unit name of the calculator.
                - "Results" (dict): A dictionary of result names and their corresponding values.
                - "Constants" (dict): A dictionary of constant names and their corresponding values.
                - "Parameters" (dict): A dictionary of parameter names and their corresponding values.
        """
        self.calculator_dict: Dict[str, Dict[str, Any]] = {}
        nCalc = self.P2DB.GetObjectCount("Calculator")
        if nCalc > 0:
            for i in range(nCalc):
                CalcName = self.P2DB.GetObjectNames("Calculator", i)
                oCalc = self.P2DB.ActivateObject("Calculator", CalcName)
                UnitName = oCalc.GetAttribute("UnitName")
                ResultDimension = oCalc.GetAttribute("ResultDimension")
                ConstDimension = oCalc.GetAttribute("ConstDimension")
                ParaDimension = oCalc.GetAttribute("ParaDimension")

                calc_data: Dict[str, Any] = {
                    "UnitName": UnitName,
                    "Results": {},
                    "Constants": {},
                    "Parameters": {}
                }

                for j in range(1, ResultDimension + 1):
                    ResultNames = oCalc.GetAttribute("ResultNames", j - 1)
                    if len(ResultNames) == 0:
                        ResultNames = f'R({j})'
                    Results = self.IsNAPro(oCalc.GetAttribute("Results", j - 1))
                    calc_data["Results"][ResultNames] = Results

                for j in range(1, ConstDimension + 1):
                    ConstNames = f'C({j})'
                    Constants = self.IsNAPro(oCalc.GetAttribute("Constants", j + 2 - 1))
                    calc_data["Constants"][ConstNames] = Constants

                for j in range(1, ParaDimension + 1):
                    ParaNames = f'P({j})'
                    Parameters = self.IsNAPro(oCalc.GetAttribute("Parameters", j - 1))
                    calc_data["Parameters"][ParaNames] = Parameters

                self.calculator_dict[CalcName] = calc_data

        return self.calculator_dict

    def write_to_json(self, file_path: str) -> None:
        """Writes the calculator dictionary to a JSON file."""
        self.log("Writing data to JSON file...")
        try:
            with open(file_path, 'w') as json_file:
                json.dump(self.calculator_dict, json_file, indent=4)
            self.log(f"JSON file successfully written to {file_path}")
        except Exception as e:
            self.log(f"Error saving JSON file: {e}")

    def write_to_csv(self, file_path: str) -> None:
        """
        Writes the calculator dictionary to a CSV file.
        
        Args:
            file_path (str): The path to the CSV file where the data will be written.
        """
        self.log("Writing data to CSV file...")
        try:
            with open(file_path, mode='w', newline='') as csv_file:
                writer = csv.writer(csv_file)
                # Write headers
                writer.writerow(["Calculator Name", "Unit Name", "Type", "Name", "Value"])
                # Write data
                for calc_name, calc_data in self.calculator_dict.items():
                    unit_name = calc_data["UnitName"]
                    for result_name, result_value in calc_data["Results"].items():
                        writer.writerow([calc_name, unit_name, "Result", result_name, result_value])
                    for const_name, const_value in calc_data["Constants"].items():
                        writer.writerow([calc_name, unit_name, "Constant", const_name, const_value])
                    for para_name, para_value in calc_data["Parameters"].items():
                        writer.writerow([calc_name, unit_name, "Parameter", para_name, para_value])
            self.log(f"CSV file successfully written to {file_path}")
        except Exception as e:
            self.log(f"Error saving CSV file: {e}")

    def write_to_text(self, file_path: str) -> None:
        """
        Writes the calculator dictionary to a text file using PrettyTable.
        
        Args:
            file_path (str): The path to the text file where the data will be written.
        """
        self.log("Writing data to text file...")
        try:
            table = PrettyTable()
            table.field_names = ["Calculator Name", "Unit Name", "Type", "Name", "Value"]
            for calc_name, calc_data in self.calculator_dict.items():
                unit_name = calc_data["UnitName"]
                for result_name, result_value in calc_data["Results"].items():
                    table.add_row([calc_name, unit_name, "Result", result_name, result_value])
                for const_name, const_value in calc_data["Constants"].items():
                    table.add_row([calc_name, unit_name, "Constant", const_name, const_value])
                for para_name, para_value in calc_data["Parameters"].items():
                    table.add_row([calc_name, unit_name, "Parameter", para_name, para_value])
            with open(file_path, 'w') as text_file:
                text_file.write(str(table))
            self.log(f"Text file successfully written to {file_path}")
        except Exception as e:
            self.log(f"Error saving text file: {e}")

    def write_to_excel(self, workbook=None, sheet_name="Calculators"):
        """Write calculator data to Excel workbook."""
        self.log("Starting Excel export...")
        
        if workbook is None:
            workbook = Workbook()
        
        worksheet = workbook.create_sheet(sheet_name)
        # Write headers with formatting
        headers = ["Calculator Name", "Unit Name", "Type", "Name", "Value"]
        worksheet.append(headers)
        header_font = Font(bold=True, size=12)
        header_fill = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
        
        for cell in worksheet[1]:
            cell.font = header_font
            cell.fill = header_fill

        # Set column widths
        column_widths = [30, 20, 15, 30, 15]
        for i, width in enumerate(column_widths, 1):
            worksheet.column_dimensions[chr(64 + i)].width = width

        # Write data with alternating row colors
        row_num = 2
        prev_calc = None
        # Aqua Accent 5, Lighter 60% (Hex: #D9F0FF)
        alt_fill = PatternFill(start_color="D9F0FF", end_color="D9F0FF", fill_type="solid")

        for calc_name, calc_data in self.calculator_dict.items():
            unit_name = calc_data["UnitName"]
            
            # Group data by calculator
            if prev_calc != calc_name:
                prev_calc = calc_name

            # Write Results
            for result_name, result_value in calc_data["Results"].items():
                row = [calc_name, unit_name, "Result", result_name, result_value]
                worksheet.append(row)
                # Apply alternating row color
                if row_num % 2 == 0:
                    for cell in worksheet[row_num]:
                        cell.fill = alt_fill
                row_num += 1

            # Write Constants
            for const_name, const_value in calc_data["Constants"].items():
                row = [calc_name, unit_name, "Constant", const_name, const_value]
                worksheet.append(row)
                if row_num % 2 == 0:
                    for cell in worksheet[row_num]:
                        cell.fill = alt_fill
                row_num += 1

            # Write Parameters
            for para_name, para_value in calc_data["Parameters"].items():
                row = [calc_name, unit_name, "Parameter", para_name, para_value]
                worksheet.append(row)
                if row_num % 2 == 0:
                    for cell in worksheet[row_num]:
                        cell.fill = alt_fill
                row_num += 1

        # Auto-filter for headers
        worksheet.auto_filter.ref = f"A1:E{row_num-1}"

        # Freeze panes for headers
        worksheet.freeze_panes = "A2"

        self.log(f"Successfully exported {len(self.calculator_dict)} calculators to worksheet")
        return workbook

    def write_to_sqlite(self, db_path: str) -> None:
        """Writes the calculator dictionary to an SQLite database."""
        self.log("Writing data to SQLite database...")
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()

            # Create table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS calculator_data (
                    sim_name TEXT,
                    calculator_name TEXT,
                    unit_name TEXT,
                    type TEXT,
                    name TEXT,
                    value TEXT
                )
            ''')

            # Insert data
            for calc_name, calc_data in self.calculator_dict.items():
                unit_name = calc_data["UnitName"]
                for result_name, result_value in calc_data["Results"].items():
                    cursor.execute('''
                        INSERT INTO calculator_data (sim_name, calculator_name, unit_name, type, name, value)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (self.SimName, calc_name, unit_name, "Result", result_name, result_value))
                for const_name, const_value in calc_data["Constants"].items():
                    cursor.execute('''
                        INSERT INTO calculator_data (sim_name, calculator_name, unit_name, type, name, value)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (self.SimName, calc_name, unit_name, "Constant", const_name, const_value))
                for para_name, para_value in calc_data["Parameters"].items():
                    cursor.execute('''
                        INSERT INTO calculator_data (sim_name, calculator_name, unit_name, type, name, value)
                        VALUES (?, ?, ?, ?, ?, ?)
                    ''', (self.SimName, calc_name, unit_name, "Parameter", para_name, para_value))

            conn.commit()
            conn.close()
            self.log(f"Successfully wrote data to {db_path}")
        except Exception as e:
            self.log(f"Error writing to database: {e}")   

    def write_to_excel_com(self, workbook, sheet_name="Calculators"):
        """Export calculator data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        if not hasattr(self, 'calculator_dict'):
            if self.log_callback:
                self.log_callback("No calculator data available")
            return

        # Write headers
        headers = ["Name", "Expression", "Value", "Units"]

        # Write header row with formatting
        for col, header in enumerate(headers, 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text

        # Write data rows
        row = 2
        for calc_name, calc_data in self.calculator_dict.items():
            try:
                sheet.Cells(row, 1).Value = calc_name
                sheet.Cells(row, 2).Value = calc_data.get("Expression", "N/A")
                value = calc_data.get("Value")
                sheet.Cells(row, 3).Value = value if value is not None else "N/A"
                sheet.Cells(row, 4).Value = calc_data.get("Units", "N/A")
                row += 1
            except Exception as e:
                if self.log_callback:
                    self.log_callback(f"Error writing calculator {calc_name}: {str(e)}")
                continue

        # Write calculator data
        row = 2
        for calc_name, calc_data in self.calculator_dict.items():
            col = 1
            # Calculator name
            sheet.Cells(row, col).Value = calc_name; col += 1
            # Description
            sheet.Cells(row, col).Value = calc_data.get("Description", ""); col += 1
            # Expression
            sheet.Cells(row, col).Value = calc_data.get("Expression", ""); col += 1
            # Value
            sheet.Cells(row, col).Value = calc_data.get("Value", ""); col += 1
            # Units
            sheet.Cells(row, col).Value = calc_data.get("Units", "")
            row += 1

        # Auto-fit columns
        for col in range(1, len(headers) + 1):
            sheet.Columns(col).AutoFit()

        # Add borders
        used_range = sheet.UsedRange
        for border_id in range(1, 5):  # 1=Left, 2=Right, 3=Top, 4=Bottom
            used_range.Borders(border_id).LineStyle = 1
            used_range.Borders(border_id).Weight = 2

        if self.log_callback:
            self.log_callback(f"Calculator data exported to sheet: {sheet_name}")

    def format_value(self, value):
        """Format calculator value for Excel display"""
        if value is None:
            return "N/A"
        try:
            if isinstance(value, (int, float)):
                if value > 1e10 or (value < 1e-10 and value != 0):
                    return f"{value:.2e}"
                return f"{value:.4f}".rstrip('0').rstrip('.')
            return str(value)
        except:
            return "N/A"



if __name__ == '__main__':
    pass