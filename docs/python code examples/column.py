from typing import Any
from openpyxl import Workbook
from openpyxl.utils.cell import get_column_letter  # Changed this import
import win32com.client as win32
import pythoncom
import sqlite3
import pandas as pd
from pprint import pprint
import json
from P2com import instantiate_P2DB, cleanup_P2DB
from p2_base import P2Base
from thermo_pack import thermo_pack_name
from cleanup_utils import cleanup_excel_com


class Column(P2Base):
    def __init__(self, P2DB, log_callback=None):
        """Initialize Column class with P2DB connection and optional logging.
        
        Args:
            P2DB: PRO/II database connection
            log_callback: Optional callback function for logging
        """
        super().__init__(P2DB, log_callback)
        self.number_of_columns = self.P2DB.GetObjectCount("TrayTower")
        self.columns = []
        self.column_dict = {}
        self._uom_internal_map = None
        
        self.log(f"Found {self.number_of_columns} column units")
            
        try:
            self.create_column_dict()
            self.log(f"Successfully initialized {len(self.column_dict)} columns")
        except Exception as e:
            self.log(f"Error initializing columns: {str(e)}")
        
    def ThermoPack(self,val:int)->str:
        """
        Return Thermo method based on flag.
        """
        return thermo_pack_name(val, '')



    def IsNAPro(self,val):

        if val is None:
            return 'n/a'
        elif val <=-1E30:
            return 'n/a'
        elif val == -2111111111:
            return 'n/a'
        else:
            return val

    def Internal_UOM(self,Par:str)->str:
        if self._uom_internal_map is None:
            uomTEMP=self.P2DB.GetUOMString("TEMP","internal")
            uomTDIF=self.P2DB.GetUOMString("TDIF","internal")
            uomPRES=self.P2DB.GetUOMString("PRES","internal")
            uomPDIF=self.P2DB.GetUOMString("PDIF","internal")
            uomTIME=self.P2DB.GetUOMString("TIME","internal")
            uomLDEN=self.P2DB.GetUOMString("LDEN","internal")
            uomVDEN=self.P2DB.GetUOMString("VDEN","internal")
            uomENER=self.P2DB.GetUOMString("ENER","internal")
            uomWORK=self.P2DB.GetUOMString("WORK","internal")
            uomDUTY=self.P2DB.GetUOMString("DUTY","internal")
            if uomDUTY == 'KJ/SEC':
                uomDUTY = 'KW'
            uomENTH=self.P2DB.GetUOMString("ENTH","internal")
            uomCP=self.P2DB.GetUOMString("CP","internal")
            uomMRAT=self.P2DB.GetUOMString("MRAT","internal")
            uomWTRA=self.P2DB.GetUOMString("WTRA","internal")
            uomLTRA=self.P2DB.GetUOMString("LVRA","internal")
            uomGVRA=self.P2DB.GetUOMString("GVRA","internal")
            uomCOND=self.P2DB.GetUOMString("COND","internal")
            uomHTCO=self.P2DB.GetUOMString("HTCO","internal")
            uomFOUL=self.P2DB.GetUOMString("FOUL","internal")
            uomUA=self.P2DB.GetUOMString("UA","internal")
            uomSPHE=self.P2DB.GetUOMString("SPHE","internal")
            uomVISC=self.P2DB.GetUOMString("VISC","internal")
            uomSURF=self.P2DB.GetUOMString("SURF","internal")
            uomHVAL=self.P2DB.GetUOMString("HVAL","internal")
            uomLENG=self.P2DB.GetUOMString("LENG","internal")
            uomAREA=self.P2DB.GetUOMString("AREA","internal")
            uomFLEN=self.P2DB.GetUOMString("FLEN","internal")
            uomFARE=self.P2DB.GetUOMString("FARE","internal")
            uomVELO=self.P2DB.GetUOMString("VELO","internal")
            uomKVIS=self.P2DB.GetUOMString("KVIS","internal")
            uomTABS=self.P2DB.GetUOMString("TABS","internal")
            uomPABS=self.P2DB.GetUOMString("PABS","internal")
            uomLIQV=self.P2DB.GetUOMString("LIQV","internal")
            uomWT=self.P2DB.GetUOMString("WT","internal")
            uomENTR=self.P2DB.GetUOMString("ENTR","internal")

            self._uom_internal_map = {"Temperature":uomTEMP,"Temperature Difference":uomTDIF,"Pressure":uomPRES,"Pressure Difference": uomPDIF,"Time":uomTIME,"Liquid Density":uomLDEN,"Vapor Density":uomVDEN,
                                      "Energy":uomENER,"Work":uomWORK,"Duty":uomDUTY,"Enthalpy":uomENTH,"Heat Capacity":uomCP,"Molar Flowrate":uomMRAT,"Mass Flowrate":uomWTRA,"LV Flowrate":uomLTRA ,"GV Flowrate":uomGVRA,
                                      "Thermal Conductivity": uomCOND,"Heat Transfer Coefficient": uomHTCO,"Fouling": uomFOUL,"Heat Transfer Coefficient Area": uomUA,"Specific Heat": uomSPHE,"Viscosity": uomVISC,
                                      "Surface Tension": uomSURF,"Heating Value": uomHVAL,"Length": uomLENG,"Area": uomAREA,"Fine Length": uomFLEN,"Velocity":uomVELO,"Fine Area":uomFARE,"Kinematic Viscosity": uomKVIS,
                                      "Absolute Temperature":uomTABS,"Absolute Pressuer":uomPABS,"Liquid Volume":uomLIQV,"Mass":uomWT,"Entropy":uomENTR
                                      }
        return self._uom_internal_map.get(Par,"not found")



    def IEG(self,val:int)->str:
        dict={0:"Simple",1:"Conventional",2:"Refinery",3:"Chemical",4:"Electrolyte"}
        return dict.get(val,'Not found')   

    def ColAlgo(self,val:int)->str:
        dict={1:'Sure',2:'ChemDist',3:'Liq-Liq',4:'Electrolytic',5:'RateFrac'}
        return dict.get(val,'Not found')

    def ColType(self,val:int)->str:
        dict={0:'Main Column',1:'Side-Stripper',2:'Side-Rectifier',3:'Side-Column'}
        return dict.get(val,'Main Column')

    def EffT(self,val:int)->str:
        dict={1:"No tray efficiency",2:"Murphree efficiency",3:"Equilibrium efficiency",4:"Vaporization efficiency",5:"Not used",6:"Overall",
            7:"Hansen",8:"Mass transfer",9:"Shell overall",98:"Error - TEFF not allowed for SURE",99: "Error - Multiple methods"}
        return dict.get(val,'not found')

    def CondenserType(self,val:int)->str:
        dict={0:"No condenser",1:"Partial with vapor",2:"Partial with vapor and liquid",3:"Total at bubble point",4:"Total with liquid at given T",
            5:"Total with liquid at DT below bubble point"}
        return dict.get(val,'No condenser')

    def ReboilerType(self,val:int)->str:
        dict={0:"No reboiler",1:"Side heater/Reboiler & Feed on bottom tray",2:"Reboiler"}
        return dict.get(val,'not found')

    def ThermoReb(self,val:int)->str:
        dict={0:"No thermosyphon reboiler present",1:"Thermosyphon reboiler w/o baffles",2:"Thermosyphon reboiler w/baffles"}
        return dict.get(val,'No thermosyphon reboiler present')

    def ProdTip(self,val:int)->str:
        dict={1 :"Vapor draw",2 :"Liquid draw",3 :"Overhead vapor",4 :"Overhead liquid",5 :"Bottoms",6 :"Water decant",11: "L1 total draw",
            12: "L2 total draw",13: "L1 partial draw",14: "L2 partial draw",15: "L1 overhead prod",16: "L2 overhead prod"}
        return dict.get(val,'not found')

    def Guion(self,val):
        if val == "" or val is None:
            return '-'
        else:

            return val
        
    def PAType(self,val:int)->str:
        dict={1:"Rate & Temp or DT or Liq. Frac. given",2:"Duty & Temp or DT or Liq. Frac. given",3:"Rate and Duty given",4:"Duty given",
            12:"Temp or DT or Liq. Frac. given",13:"Rate given"}
        return dict.get(val,'not found')

    def Tray(self,val:int)->str:
        dict={1:"Valve",2:"Sieve",3:"Bubble Cap"}
        return dict.get(val,'not found')

    def Column_MaxValues(self)->dict:
        
        MaxFeed:int=0
        MaxProd:int=0
        MaxTray:int=0
        MaxPump:int=0
        MaxHeat:int=0
        MaxSpec:int=0
        MaxPseu:int=0

        nColumn:int = self.P2DB.GetObjectCount("Column")
        nSideColumn:int = self.P2DB.GetObjectCount("SideColumn")
        nTrayProp:int = self.P2DB.GetObjectCount("TrayProp")
        clsLabel = 'Column'
        if nColumn > 0:
            for i in range(0,nTrayProp):

                if i >= nColumn:
                    clsLabel ='SideColumn'
                    j = i - nColumn
                else:
                    j=i
                ColName = self.P2DB.GetObjectNames(clsLabel, j)
                oCol = self.P2DB.ActivateObject(clsLabel,ColName) 
                oColIn = self.P2DB.ActivateObject('ColumnIn',ColName) 
                UnitName = oCol.GetAttribute("UnitName")
                NumberOfTrays = oCol.GetAttribute("NumberOfTrays")
                CurrentFeeds = oCol.GetAttribute("CurrentFeeds")
                CurrentProducts = oCol.GetAttribute("CurrentProducts")
                NumberOfWaterProds = oCol.GetAttribute("NumberOfWaterProds")
                NumberOfPumparounds = oCol.GetAttribute("NumberOfPumparounds")
                NumberOfHeaters = oCol.GetAttribute("NumberOfHeaters")
                NumberOfSpecs = oCol.GetAttribute("NumberOfSpecs")
                CurrentPseudoProds = oCol.GetAttribute("CurrentPseudoProds")
                if CurrentPseudoProds is None or CurrentPseudoProds == '':
                    CurrentPseudoProds = 0
                
                if MaxTray < NumberOfTrays:
                    MaxTray = NumberOfTrays
                if MaxFeed < CurrentFeeds:
                    MaxFeed = CurrentFeeds
                if MaxProd < CurrentProducts:
                    MaxProd = CurrentProducts    
                if MaxPump < NumberOfPumparounds:
                    MaxPump = NumberOfPumparounds
                if MaxHeat < NumberOfHeaters:
                    MaxHeat = NumberOfHeaters
                if MaxSpec < NumberOfSpecs:
                    MaxSpec = NumberOfSpecs               
                if MaxPseu < CurrentPseudoProds:
                    MaxPseu = CurrentPseudoProds
                    
        dict={'MaxTray':MaxTray,'MaxFeed':MaxFeed,'MaxProd':MaxProd,'MaxPump':MaxPump,'MaxHeat':MaxHeat,'MaxSpec':MaxSpec,'MaxPseu':MaxPseu}
        return dict
        
    def create_column_dict(self):
        """Create a nested dictionary containing all column data."""
        try:
            for i in range(1, self.number_of_columns + 1):
                col_name = self.P2DB.GetTagValueS(f"TrayTower_{i}", "Name")
                if not col_name:
                    continue

                col_data = {
                    "Name": col_name,
                    "Number of Stages": self.P2DB.GetTagValueI(f"TrayTower_{i}", "Number of Stages"),
                    "Feed Stage": self.P2DB.GetTagValueI(f"TrayTower_{i}", "Feed Stage"),
                    "Product Stage": self.P2DB.GetTagValueI(f"TrayTower_{i}", "Product Stage"),
                    "Top Temperature": self.P2DB.GetTagValueR(f"TrayTower_{i}", "Top Temperature"),
                    "Bottom Temperature": self.P2DB.GetTagValueR(f"TrayTower_{i}", "Bottom Temperature"),
                    "Top Pressure": self.P2DB.GetTagValueR(f"TrayTower_{i}", "Top Pressure"),
                    "Bottom Pressure": self.P2DB.GetTagValueR(f"TrayTower_{i}", "Bottom Pressure")
                }
                
                self.column_dict[col_name] = col_data
                if self.log_callback:
                    self.log_callback(f"Loaded data for column: {col_name}")
        except Exception as e:
            if self.log_callback:
                self.log_callback(f"Error creating column dictionary: {str(e)}")
            raise
        self.log("Creating column dictionary...")
        self.column_dict = {}
        
        nColumn = self.P2DB.GetObjectCount("Column")
        nSideColumn = self.P2DB.GetObjectCount("SideColumn")
        nTrayProp = self.P2DB.GetObjectCount("TrayProp")
        oThermoGlob = self.P2DB.ActivateObject("ThermoGlob", "THERMOGLOB")
        DefaultMethod = oThermoGlob.GetAttribute("DfltMethCal")
        
        if nColumn > 0:
            for i in range(nTrayProp):
                clsLabel = 'SideColumn' if i >= nColumn else 'Column'
                j = i - nColumn if i >= nColumn else i
                
                ColName = self.P2DB.GetObjectNames(clsLabel, j)
                self.log(f"Processing column: {ColName}")
                
                oCol = self.P2DB.ActivateObject(clsLabel, ColName)
                oColIn = self.P2DB.ActivateObject('ColumnIn', ColName)
                
                # Get actual number of feeds and products for this column
                current_feeds = oCol.GetAttribute("CurrentFeeds") or 0
                current_products = oCol.GetAttribute("CurrentProducts") or 0
                
                # Initialize dictionary for this column
                self.column_dict[ColName] = {
                    'basic_info': {
                        'unit_name': oCol.GetAttribute("UnitName"),
                        'number_of_trays': oCol.GetAttribute("NumberOfTrays"),
                        'current_feeds': current_feeds,
                        'current_products': current_products,
                        'water_products': oCol.GetAttribute("NumberOfWaterProds"),
                        'pumparounds': oCol.GetAttribute("NumberOfPumparounds"),
                        'heaters': oCol.GetAttribute("NumberOfHeaters"),
                        'specs': oCol.GetAttribute("NumberOfSpecs"),
                        'pseudo_products': oCol.GetAttribute("CurrentPseudoProds") or 0
                    },
                    'configuration': {
                        'calculation_method': self.ColAlgo(oCol.GetAttribute("CalculationMethod")),
                        'initial_estimate': self.IEG(oColIn.GetAttribute("InitialEstimModel")),
                        'column_type': self.ColType(oCol.GetAttribute("ColumnType")),
                        'tray_efficiency': self.EffT(oCol.GetAttribute("TrayEfficFlag")),
                        'damping_factor': oCol.GetAttribute("DampingFactor"),
                        'condenser_type': self.CondenserType(oCol.GetAttribute("CondenserType")),
                        'reboiler_type': self.ReboilerType(oCol.GetAttribute("ReboilerFlag")),
                        'thermosiphon_type': self.ThermoReb(oCol.GetAttribute("ThermosiphonRebFlag")),
                        'multiple_thermo': 'Yes' if oCol.GetAttribute("ColMultThermoFlag") else 'No',
                        'thermo_method': self.ThermoPack(oCol.GetAttribute("ColThermoMethod")) or 'Default'
                    },
                    'feeds': {},
                    'products': {},
                    'pseudo_products': {},
                    'pumparounds': {},
                    'tray_data': {}
                }
                
                # Add feed data using actual number of feeds
                for j in range(current_feeds):
                    try:
                        feed_data = oColIn.GetAttribute("FeedData", j)
                        feed_tray = oColIn.GetAttribute("FeedTrays", j)
                        if feed_data:
                            self.column_dict[ColName]['feeds'][f'feed_{j+1}'] = {
                                'name': feed_data,
                                'tray': feed_tray
                            }
                    except Exception as e:
                        print(f"Error retrieving feed data for column {ColName}, feed {j+1}: {e}")
                        continue
                
                # Add product data using actual number of products
                for j in range(current_products):
                    try:
                        prod_data = oColIn.GetAttribute("ProductData", j)
                        prod_tray = oColIn.GetAttribute("ProdTrays", j)
                        prod_type = self.ProdTip(oColIn.GetAttribute("ProdType", j))
                        if prod_data:
                            self.column_dict[ColName]['products'][f'product_{j+1}'] = {
                                'name': prod_data,
                                'tray': prod_tray,
                                'type': prod_type
                            }
                    except Exception as e:
                        print(f"Error retrieving product data for column {ColName}, product {j+1}: {e}")
                        continue
                        
                # Add tray data
                NumberOfTrays = oCol.GetAttribute("NumberOfTrays")
                for j in range(NumberOfTrays):
                    TP = self.P2DB.ActivateObject("TrayProp", ColName)
                    self.column_dict[ColName]['tray_data'][f'tray_{j+1}'] = {
                        'temperature': oCol.GetAttribute("TrayTemperatures", j),
                        'pressure': self.IsNAPro(oCol.GetAttribute("TrayPressures", j)),
                        'vapor': {
                            'volume_flow': self.IsNAPro(TP.GetAttribute("WetVapActVolumeFlow", j)),
                            'molecular_weight': self.IsNAPro(TP.GetAttribute("WetVapMW", j)),
                            'density': self.IsNAPro(TP.GetAttribute("WetVapActDensity", j)),
                            'viscosity': self.IsNAPro(TP.GetAttribute("WetVapViscosity", j)),
                            'thermal_conductivity': self.IsNAPro(TP.GetAttribute("WetVapThermCond", j))
                        },
                        'liquid': {
                            'volume_flow': self.IsNAPro(TP.GetAttribute("WetLiqActVolumeFlow", j)),
                            'molecular_weight': self.IsNAPro(TP.GetAttribute("WetLiqMW", j)),
                            'density': self.IsNAPro(TP.GetAttribute("WetLiqActDensity", j)),
                            'viscosity': self.IsNAPro(TP.GetAttribute("WetLiqViscosity", j)),
                            'thermal_conductivity': self.IsNAPro(TP.GetAttribute("WetLiqThermCond", j)),
                            'surface_tension': self.IsNAPro(TP.GetAttribute("WetLiqSurfTens", j))
                        }
                    }
        
        self.log(f"Processed {len(self.column_dict)} columns")
        return self.column_dict

    def write_to_excel(self, workbook=None, sheet_name="Columns", log_callback=None):
        """Write column data to an Excel workbook."""
        self.log("Starting Excel export...")
        
        if workbook is None:
            workbook = Workbook()
        
        worksheet = workbook.create_sheet(sheet_name)

        # Define headers and units
        headers_and_units = {
            'Column Name': '',
            'Column Description': '',
            'Number of stages': '',
            'Number of feeds': '',
            'Number of products': '',
            'Number of water products': '',
            'Number of pumparounds': '',
            'Number of heaters': '',
            'Number of specifications': '',
            'Iterations': '',
            'Calculation Method': '',
            'Initial Estimates Generator': '',
            'Column Type': '',
            'Tray Efficiency Method': '',
            'Damping Factor': '',
            'Condenser Type': '',
            'Reboiler Type': '',
            'Thermosiphon Present': '',
            'Multiple Thermo Methods': '',
            'Thermo Method': '',
            'Number of pseudoproducts': '',
            'Condenser Duty': self.Internal_UOM('Duty'),
            'Reboiler Duty': self.Internal_UOM('Duty')
        }

        # Write headers and units
        for idx, (header, unit) in enumerate(headers_and_units.items(), 1):
            worksheet.cell(row=idx, column=1, value=header)
            if unit:
                worksheet.cell(row=idx, column=2, value=unit)

        # Get maximum values for layout
        max_vals = self.Column_MaxValues()
        
        # Write data for each column
        col = 3
        for col_name, data in self.column_dict.items():
            basic_info = data['basic_info']
            config = data['configuration']
            
            # Map data to rows
            data_mapping = {
                1: col_name,
                2: basic_info['unit_name'],
                3: basic_info['number_of_trays'],
                4: basic_info['current_feeds'],
                5: basic_info['current_products'],
                6: basic_info['water_products'],
                7: basic_info['pumparounds'],
                8: basic_info['heaters'],
                9: basic_info['specs'],
                10: config.get('iterations', ''),
                11: config['calculation_method'],
                12: config['initial_estimate'],
                13: config['column_type'],
                14: config['tray_efficiency'],
                15: config['damping_factor'],
                16: config['condenser_type'],
                17: config['reboiler_type'],
                18: config['thermosiphon_type'],
                19: config['multiple_thermo'],
                20: config['thermo_method'],
                21: basic_info['pseudo_products']
            }

            # Write the mapped data
            for row, value in data_mapping.items():
                worksheet.cell(row=row, column=col, value=value)

            # Write feed data
            row = len(headers_and_units) + 2
            for feed_name, feed_data in data['feeds'].items():
                worksheet.cell(row=row, column=1, value=f"Feed {feed_name}")
                worksheet.cell(row=row, column=col, value=feed_data['name'])
                worksheet.cell(row=row+1, column=col, value=feed_data['tray'])
                row += 2

            # Write product data
            for prod_name, prod_data in data['products'].items():
                worksheet.cell(row=row, column=1, value=f"Product {prod_name}")
                worksheet.cell(row=row, column=col, value=prod_data['name'])
                worksheet.cell(row=row+1, column=col, value=prod_data['tray'])
                worksheet.cell(row=row+2, column=col, value=prod_data['type'])
                row += 3

            # Write tray data
            for tray_name, tray_data in data['tray_data'].items():
                worksheet.cell(row=row, column=1, value=f"{tray_name} Temperature")
                worksheet.cell(row=row, column=2, value=self.Internal_UOM('Temperature'))
                worksheet.cell(row=row, column=col, value=tray_data['temperature'])
                row += 1

                worksheet.cell(row=row, column=1, value=f"{tray_name} Pressure")
                worksheet.cell(row=row, column=2, value=self.Internal_UOM('Pressure'))
                worksheet.cell(row=row, column=col, value=tray_data['pressure'])
                row += 1

            col += 1

        # Adjust column widths
        for column in worksheet.columns:
            max_length = 0
            column = list(column)
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = max_length + 2
            worksheet.column_dimensions[get_column_letter(column[0].column)].width = adjusted_width
            
        self.log(f"Successfully exported {len(self.column_dict)} columns to worksheet")
        return workbook

    def write_to_json(self, file_path: str):
        """Write column data to a JSON file."""
        self.log("Writing data to JSON file...")
        try:
            with open(file_path, 'w') as json_file:
                json.dump(self.column_dict, json_file, indent=4)
            self.log(f"JSON file successfully written to {file_path}")
        except Exception as e:
            self.log(f"Error saving JSON file: {e}")                

    def write_to_excel_com(self, workbook, sheet_name="Columns"):
        """Export column data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        if not self.column_dict:
            if self.log_callback:
                self.log_callback("No column data available")
            return

        # Headers - adjust based on your column data structure
        headers = ["Column Name", "Number of Stages", "Feed Stage", "Product Stage", 
                  "Top Temperature", "Bottom Temperature", "Top Pressure", "Bottom Pressure"]

        # Write header row with formatting
        for col, header in enumerate(headers, 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text

        # Write data rows
        row = 2
        for col_name, col_data in self.column_dict.items():
            sheet.Cells(row, 1).Value = col_name
            sheet.Cells(row, 2).Value = col_data.get("Number of Stages", "N/A")
            sheet.Cells(row, 3).Value = col_data.get("Feed Stage", "N/A")
            sheet.Cells(row, 4).Value = col_data.get("Product Stage", "N/A")
            sheet.Cells(row, 5).Value = col_data.get("Top Temperature", "N/A")
            sheet.Cells(row, 6).Value = col_data.get("Bottom Temperature", "N/A")
            sheet.Cells(row, 7).Value = col_data.get("Top Pressure", "N/A")
            sheet.Cells(row, 8).Value = col_data.get("Bottom Pressure", "N/A")
            row += 1

        # Autofit columns
        for col in range(1, len(headers) + 1):
            sheet.Columns(col).AutoFit()

        if self.log_callback:
            self.log_callback(f"Column data exported to sheet: {sheet_name}")
        """Export column data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        # Write headers
        headers = ["Column Name", "Number of Stages", "Feed Stages", "Product Stages", 
                  "Pressure Profile", "Temperature Profile"]
        for col, header in enumerate(headers, 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text

        # Write data
        current_row = 2
        for col_data in self.columns:
            sheet.Cells(current_row, 1).Value = col_data["Name"]
            sheet.Cells(current_row, 2).Value = col_data["Number of Stages"]
            sheet.Cells(current_row, 3).Value = str(col_data["Feed Stages"])
            sheet.Cells(current_row, 4).Value = str(col_data["Product Stages"])
            sheet.Cells(current_row, 5).Value = str(col_data["Pressure Profile"])
            sheet.Cells(current_row, 6).Value = str(col_data["Temperature Profile"])
            current_row += 1

        # Auto-fit columns
        for col in range(1, len(headers) + 1):
            sheet.Columns(col).AutoFit()
        """Export column data using Excel COM automation"""
        try:
            sheet = workbook.Worksheets(sheet_name)
        except:
            sheet = workbook.Worksheets.Add()
            sheet.Name = sheet_name

        # Headers for main column data
        main_headers = [
            "Column Name", "Number of Stages", "Operating Pressure (barg)",
            "Condenser Type", "Reboiler Type", "Feed Stages", "Product Stages",
            "Energy Streams", "Condenser Duty (kW)", "Reboiler Duty (kW)"
        ]

        # Write main header row with formatting
        for col, header in enumerate(main_headers, 1):
            cell = sheet.Cells(1, col)
            cell.Value = header
            cell.Font.Bold = True
            cell.Interior.Color = 0x305496  # Blue background
            cell.Font.Color = 0xFFFFFF  # White text

        # Write column data
        row = 2
        for col_name, col_data in self.column_dict.items():
            # Main column data
            col_idx = 1
            sheet.Cells(row, col_idx).Value = col_name; col_idx += 1
            sheet.Cells(row, col_idx).Value = col_data.get("Number of Stages", ""); col_idx += 1
            sheet.Cells(row, col_idx).Value = col_data.get("Operating Pressure", ""); col_idx += 1
            sheet.Cells(row, col_idx).Value = col_data.get("Condenser Type", ""); col_idx += 1
            sheet.Cells(row, col_idx).Value = col_data.get("Reboiler Type", ""); col_idx += 1
            sheet.Cells(row, col_idx).Value = ", ".join(col_data.get("Feed Stages", [])); col_idx += 1
            sheet.Cells(row, col_idx).Value = ", ".join(col_data.get("Product Stages", [])); col_idx += 1
            sheet.Cells(row, col_idx).Value = ", ".join(col_data.get("Energy Streams", [])); col_idx += 1
            sheet.Cells(row, col_idx).Value = col_data.get("Condenser Duty", ""); col_idx += 1
            sheet.Cells(row, col_idx).Value = col_data.get("Reboiler Duty", "")

            # Apply alternate row coloring
            if row % 2 == 0:
                rng = sheet.Range(sheet.Cells(row, 1), sheet.Cells(row, len(main_headers)))
                rng.Interior.Color = 0xFFFFCC  # Light yellow background
            row += 1

        # Auto-fit columns
        sheet.UsedRange.Columns.AutoFit()
        # Set a maximum column width and enable text wrapping for wide columns
        for col in range(1, len(main_headers) + 1):
            if sheet.Columns(col).ColumnWidth > 50:
                sheet.Columns(col).ColumnWidth = 50
                sheet.Columns(col).WrapText = True

        self.log(f"Column data exported to sheet: {sheet_name}")

 
    def _get_feed_stages(self, col_idx):
        """Get feed stages for a column"""
        try:
            feeds = []
            # Implementation to get feed stages
            return feeds
        except:
            return []

    def _get_product_stages(self, col_idx):
        """Get product stages for a column"""
        try:
            products = []
            # Implementation to get product stages
            return products
        except:
            return []

    def _get_pressure_profile(self, col_idx):
        """Get pressure profile for a column"""
        try:
            pressures = []
            # Implementation to get pressure profile
            return pressures
        except:
            return []

    def _get_temperature_profile(self, col_idx):
        """Get temperature profile for a column"""
        try:
            temperatures = []
            # Implementation to get temperature profile
            return temperatures
        except:
            return []

if __name__ == '__main__':
   pass

