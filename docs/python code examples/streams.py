import pythoncom
from stream import Stream
from streamComposition import StreamsComposition
from streams_UoM import  (dict_UoM_Vapor, dict_UoM_Liquid, dict_UoM_Refinery,
                          dict_UoM_Total,dict_UoM_Other)
from P2com import instantiate_P2DB, cleanup_P2DB
from p2_base import P2Base
from cleanup_utils import cleanup_excel_com
import json
from openpyxl.utils import get_column_letter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill


class Streams(P2Base):
    def __init__(self, P2DB, excel_file: str = "streams_data.xlsx", log_callback=None):
        super().__init__(P2DB, log_callback)
        self.excel_file = excel_file
        self.get_all_streams()

    def get_stream_names(self):
        """Get all stream names from the PRO/II database"""
        
        self.number_of_streams = self.P2DB.GetObjectCount("Stream")
        self.stream_names = []
        for i in range(0,self.number_of_streams):
            self.stream_names.append(self.P2DB.GetObjectNames("Stream", i))
    
    def get_all_streams(self):
        """
        Creates a dictionary of Stream objects for all streams in the PRO/II database.
        
        Returns:
            dict: A dictionary with stream names as keys and Stream objects as values.
        """
        # First, get all stream names
        self.get_stream_names()
        
        # Create the streams dictionary
        self.streams = {}
        self.stream_compositions = {}
        self.stream_warning_details = []
        self.stream_warning_count = 0
        self.stream_warning_streams = 0
        
        # Loop through each stream name and create a Stream object
        for stream_name in self.stream_names:
            try:
                # Create a new Stream object for each stream
                stream = Stream(self.P2DB, stream_name)
                # Add it to the dictionary with the stream name as the key
                self.streams[stream_name] = stream.Stream_Data
                if getattr(stream, "warning_count", 0) > 0:
                    self.stream_warning_streams += 1
                    self.stream_warning_count += stream.warning_count
                    self.stream_warning_details.extend(getattr(stream, "stream_warnings", []))
                    self.log(
                        f"Stream {stream_name} created with {stream.warning_count} warning(s)"
                    )

                try:
                    self.stream_compositions[stream_name] = StreamsComposition(self.P2DB, stream_name)
                except Exception as comp_exc:
                    self.stream_compositions[stream_name] = None
                    self.stream_warning_streams += 1
                    self.stream_warning_count += 1
                    self.stream_warning_details.append(
                        {
                            "stream": stream_name,
                            "stage": "composition",
                            "message": str(comp_exc),
                        }
                    )
                    self.log(
                        f"Composition warning for {stream_name}: {comp_exc}"
                    )

                self.log(f"Stream object created for {stream_name}")
            except Exception as e:
                self.stream_warning_streams += 1
                self.stream_warning_count += 1
                self.stream_warning_details.append(
                    {
                        "stream": stream_name,
                        "stage": "stream object",
                        "message": str(e),
                    }
                )
                self.log(f"Error creating Stream object for {stream_name}: {e}")

        if self.stream_warning_count > 0:
            self.log(
                "Stream extraction warnings summary: "
                f"{self.stream_warning_count} warning(s) across "
                f"{self.stream_warning_streams} stream(s)."
            )
        
        return self.streams
    
    def export_streams_to_excel(self, workbook=None, sheet_name="Streams"):
        """Export streams data to Excel workbook.
        
        Args:
            workbook: Optional existing workbook to write to
            sheet_name: Name of the worksheet
        """
        created_workbook = workbook is None
        if created_workbook:
            workbook = Workbook()
        
        worksheet = workbook.create_sheet(sheet_name)
        
        try:
            self.log("Starting streams export to Excel...")
            # Define sections to export in order
            sections = [
                'General Data',
                'Total Stream Properties', 
                'Vapor Properties',
                'Liquid Properties',
                'Refinery Properties',
                'Other Properties',
                'Distillation curves',
                'Compositions'  # Add new section for compositions
            ]

            col = 3
            # Write each section
            for stream_name, stream_data in self.streams.items():
                row = 1
                for section in sections:
                    # Add section header
                    worksheet.cell(row=row, column=1, value=section)
                    worksheet.cell(row=row, column=1).style = 'Headline 1'
                    row += 1

                    if section == 'Compositions':
                        # Reuse precomputed StreamComposition for this stream
                        stream_comp = self.stream_compositions.get(stream_name)
                        if stream_comp is None:
                            self.log(f"Missing precomputed composition data for {stream_name}; skipping composition export.")
                            continue
                        
                        # Handle phases one at a time
                        phases = ["Total Composition", "Vapor Composition", "Liquid Composition"]
                        comp_types = ["mol%", "wt%", "LV%"]
                        
                        for phase in phases:
                            # Write phase header
                            worksheet.cell(row=row, column=1, value=phase)
                            worksheet.cell(row=row, column=1).font = Font(bold=True, size=12)
                            row += 1
                            
                            # Get component names
                            comp_names = stream_comp.compositions[phase]["mol%"]["SimSciLib Component Names"]
                            
                            # Write data grouped by composition type
                            for comp_type in comp_types:
                                # Write composition type header
                                if col == 3:
                                    worksheet.cell(row=row, column=1, value=f"{phase} ({comp_type})")
                                    worksheet.cell(row=row, column=1).font = Font(bold=True)
                                row += 1
                                
                                # Write component data for this composition type
                                for i, comp_name in enumerate(comp_names):
                                    if col == 3:
                                        # Define phase prefix mapping
                                        phase_prefixes = {
                                            "Total Composition": "Total",
                                            "Vapor Composition": "Vapor", 
                                            "Liquid Composition": "Liquid"
                                        }
    
                                        # Get prefix from mapping, with fallback to empty string
                                        prefix = phase_prefixes.get(phase, "")
                                        
                                        worksheet.cell(row=row, column=1, value=f'{prefix} {comp_name} ({comp_type})')
                                        worksheet.cell(row=row, column=1).style = 'Output'
                                    
                                    value = stream_comp.compositions[phase][comp_type]["Composition Percentages"][i]
                                    try:
                                        # Convert to float and write numerical value
                                        worksheet.cell(row=row, column=col, value=float(value))
                                    except (ValueError, TypeError):
                                        # Fallback to string if conversion fails
                                        worksheet.cell(row=row, column=col, value="0.00")
                                    worksheet.cell(row=row, column=col).number_format = '0.00'  # Format to 2 decimal places
                                    worksheet.cell(row=row, column=col).style = 'Note'
                                    row += 1
                                
                                # Write plus cuts for this composition type
                                for plus_cut in ["C5+", "C6+", "C7+"]:
                                    if col == 3:
                                        worksheet.cell(row=row, column=1, value=f'{prefix} {plus_cut} ({comp_type})')
                                        worksheet.cell(row=row, column=1).style = 'Output'
                                    
                                    value = stream_comp.compositions[phase][comp_type].get(plus_cut, 0)
                                    try:
                                        # Convert to float and write numerical value
                                        worksheet.cell(row=row, column=col, value=float(value))
                                    except (ValueError, TypeError):
                                        # Fallback to string if conversion fails
                                        worksheet.cell(row=row, column=col, value=0.00)
                                    worksheet.cell(row=row, column=col).number_format = '0.00'  # Format to 2 decimal places
                                    worksheet.cell(row=row, column=col).style = 'Note'
                                    row += 1
                                
                                row += 1  # Add space between composition types
                            
                            row += 1  # Add space between phases
                    
                    elif section != 'Distillation curves':
                        # Handle regular sections as before
                        for key, value in stream_data[section].items():
                            if col == 3:
                                worksheet.cell(row=row, column=1, value=key)
                                worksheet.cell(row=row, column=1).style = 'Output'
                                if section == 'Total Stream Properties':
                                    # Add units of measurement for total properties
                                    unit = dict_UoM_Total.get(key, '')
                                    worksheet.cell(row=row, column=2, value=unit)
                                    worksheet.cell(row=row, column=2).style = 'Output'
                                if section == 'Vapor Properties':
                                    # Add units of measurement for vapor properties
                                    unit = dict_UoM_Vapor.get(key, '')
                                    worksheet.cell(row=row, column=2, value=unit)
                                    worksheet.cell(row=row, column=2).style = 'Output'
                                if section == 'Liquid Properties':
                                    # Add units of measurement for liquid properties
                                    unit = dict_UoM_Liquid.get(key, '')
                                    worksheet.cell(row=row, column=2, value=unit)
                                    worksheet.cell(row=row, column=2).style = 'Output'
                                if section == 'Refinery Properties':
                                    # Add units of measurement for refinery properties
                                    unit = dict_UoM_Refinery.get(key, '')
                                    worksheet.cell(row=row, column=2, value=unit)
                                    worksheet.cell(row=row, column=2).style = 'Output'   
                                if section == 'Other Properties':
                                    # Add units of measurement for other properties
                                    unit = dict_UoM_Other.get(key, '')
                                    worksheet.cell(row=row, column=2).style = 'Output'     

                            worksheet.cell(row=row, column=col, value=value)
                            worksheet.cell(row=row, column=col).style = 'Note'
                            row += 1
                    else:
                        # Handle distillation curves as before
                        for curve_type, curve_data in stream_data[section].items():
                            worksheet.cell(row=row, column=1, value=curve_type)
                            worksheet.cell(row=row, column=1).style = 'Headline 2'
                            row += 1
                            
                            for point, value in curve_data.items():
                                if col == 3:
                                    txt = f"{curve_type}-{point}"
                                    worksheet.cell(row=row, column=1, value=txt)
                                    worksheet.cell(row=row, column=1).style = 'Output'
                                    worksheet.cell(row=row, column=2,value='K')
                                    worksheet.cell(row=row, column=2).style = 'Output'

                                worksheet.cell(row=row, column=col, value=str(value))
                                worksheet.cell(row=row, column=col).style = 'Note'
                                row += 1
                            row += 1
                    
                    # Add space between sections
                    row += 1
                    worksheet.column_dimensions[get_column_letter(col)].width = 30
                
                col += 1
                
            # Format worksheet
            worksheet.column_dimensions['A'].width = 50
            worksheet.column_dimensions['B'].width = 15

            if created_workbook:
                workbook.save(self.excel_file)
                workbook.close()
            self.log(f"Successfully exported {len(self.streams)} streams to worksheet")
            
        except Exception as e:
            self.log(f"Error exporting streams to Excel: {str(e)}")
    
    def export_streams_to_excel_com(self, workbook, sheet_name="Streams"):
        """Export stream data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        # Write headers
        headers = [
            "Stream Name", "Temperature", "Pressure", "Vapor Fraction",
            "Mass Flow", "Molar Flow", "Std Gas Flow", "Heat Flow",
            "Molecular Weight", "Mass Density", "Molar Volume",
            "Mass Enthalpy", "Molar Enthalpy", "Mass Entropy", "Molar Entropy",
            "Mass Heat Capacity", "Molar Heat Capacity",
            "Thermal Conductivity", "Viscosity", "Surface Tension"
        ]

        # Write header row with formatting
        for col, header in enumerate(headers, 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0xFFFF00  # Yellow background        # Write stream data
        row = 2
        for stream_name, stream_data in self.streams.items():
            if not stream_data:
                continue

            general = stream_data.get("General Data", {})
            total = stream_data.get("Total Stream Properties", {})

            values = [
                stream_name,
                total.get("Temperature", "n/a"),
                total.get("Pressure", "n/a"),
                total.get("Vapor Molar Fraction", "n/a"),
                total.get("Total Mass Rate", "n/a"),
                total.get("Total Molar Rate", "n/a"),
                total.get("Total Standard Vapor Rate (User)", "n/a"),
                total.get("Total Enthalpy", "n/a"),
                total.get("Total Molecular Weight", "n/a"),
                total.get("Total Actual Density", "n/a"),
                total.get("Total Standard Liquid Rate", "n/a"),
                total.get("Total Specific Enthalpy", "n/a"),
                total.get("Total Enthalpy", "n/a"),
                total.get("Total Specific Entropy", "n/a"),
                total.get("Total Entropy", "n/a"),
                total.get("Vapor Heat Capacity", "n/a"),
                total.get("Liquid Heat Capacity", "n/a"),
                total.get("Vapor Thermal Conductivity", "n/a"),
                total.get("Vapor Viscosity", "n/a"),
                general.get("Stream Name", "n/a"),
            ]

            for col, value in enumerate(values, 1):
                sheet.Cells(row, col).Value = value
            row += 1

        # Auto-fit columns
        for col in range(1, len(headers) + 1):
            sheet.Columns(col).AutoFit()

        # Add border lines to all cells in the used range
        used_range = sheet.UsedRange
        for border_id in range(1, 5):  # 1=Left, 2=Right, 3=Top, 4=Bottom
            used_range.Borders(border_id).LineStyle = 1
            used_range.Borders(border_id).Weight = 2

        if self.log_callback:
            self.log_callback(f"Stream data exported to sheet: {sheet_name}")


if __name__ == "__main__":
    # Initialize P2DB connection
    file_path = r"C:\Users\franc\OneDrive\Desktop\PRO_SIMULATIN\HDS\A3G_HDS_Reactor_section.prz"
    workbook_path = r"C:\Users\franc\OneDrive\Desktop\PRO_SIMULATIN\HDS\Sim_Stream_Data.xlsx"
    sheet_name = "-Strm"
    try:
        P2DB, P2SRV = instantiate_P2DB(file_path)
        print("Successfully connected to P2DB")
    except ConnectionError as e:
        print(e)
        exit(1)

    # Create Streams and StreamsComposition objects
    excel_file = "streams_data3.xlsx"
    streams = Streams(P2DB, excel_file)
    streams.export_streams_to_excel(workbook_path=workbook_path, sheet_name=sheet_name)
    print("Stream data exported successfully.")


