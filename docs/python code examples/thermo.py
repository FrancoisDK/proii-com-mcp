from typing import Any, Dict, List
from openpyxl import Workbook
from P2com import instantiate_P2DB
import sqlite3
import re
import json
import csv
from prettytable import PrettyTable
from thermo_pack import thermo_pack_name

class Thermo:
    def __init__(self,P2DB: Any):
        self.P2DB = P2DB
        self.SimName = self.get_simname_from_P2DB()
        self.Thermo()

    def get_simname_from_P2DB(self):
        match = re.search(r'\\([^\\]+\.pr[1z])$', self.P2DB.Name)
        if match:
            return match.group(1).rsplit('.', 1)[0]
        else:
            return "Unknown" 

    @staticmethod
    def ThermoPack(value: int)->str:
        """
        Return Thermo method based on value.
        """
        return thermo_pack_name(value, 'None')

    def ThermoList(self) -> List[str]:
        tList = ['Thermo package','K-Value VLE','K-Value LLE','K-Value SLE','K-Value VLE Sec.','K-Value LLE Sec.','Liquid Enthalpy',
                'Vapor Enthalpy','Liquid Density','Vapor Density','Liquid Entropy','Vapor Entropy','Liquid Viscosity',
                'Vapor Viscosity','Liquid Thermal Conductivity','Vapor Thermal Conductivity','Liquid Surface Tension',
                'Fugacity (Phi)',"Henry's law coefficient",'Liquid Diffusivity','Default Thermo Set']
        
        return tList
    
    def ThermoSet(self)->List[str]:
            thermo_list= ['K-Value VLE','K-Value LLE','K-Value SLE','K-Value VLE Sec.','K-Value LLE Sec.','Liquid Enthalpy',
                'Vapor Enthalpy','Liquid Density','Vapor Density','Liquid Entropy','Vapor Entropy','Liquid Viscosity',
                'Vapor Viscosity','Liquid Thermal Conductivity','Vapor Thermal Conductivity','Liquid Surface Tension',
                'Fugacity (Phi)',"Henry's law coefficient",'Liquid Diffusivity']
            return thermo_list
    
    def Thermo(self):
        """
        Returns details of Thermo packages used in PRO/II simulation as a dictionary.
        """
        nThermo = self.P2DB.GetObjectCount("ThermoSet")
        oThermoGlob = self.P2DB.ActivateObject("ThermoGlob", "THERMOGLOB")
        DefaultMethod = oThermoGlob.GetAttribute("DfltMethCal")
        
        thermo_set = self.ThermoSet()
        self.thermoDict = {}

        for i in range(nThermo):
            ThermoName = self.P2DB.GetObjectNames("ThermoSet", i)
            oThermo = self.P2DB.ActivateObject("ThermoSet", ThermoName)
            Default = 'Yes' if ThermoName == DefaultMethod else 'No'
            thermoMeth_list = []

            for j in range(19):
                method_int = oThermo.GetAttribute("MethodNumber", j)
                method_int = 0 if method_int is None else method_int
                method = self.ThermoPack(method_int)
                thermoMeth_list.append(method)

            self.thermoDict[ThermoName] = {
                thermo_set[k]: thermoMeth_list[k] for k in range(len(thermoMeth_list))
            }
            
            self.thermoDict[ThermoName]['Default'] = Default

    def write_to_excel(self, filename: str):
        wb = Workbook()
        ws = wb.active
        ws.title = "Thermo Data"
        
        headers = ["Thermo Set"] + self.ThermoSet() + ["Default"]
        ws.append(headers)
        
        for thermo_set, data in self.thermoDict.items():
            row = [thermo_set] + [data[key] for key in self.ThermoSet()] + [data["Default"]]
            ws.append(row)
        
        wb.save(filename)

    def write_to_csv(self, filename: str):
        headers = ["Thermo Set"] + self.ThermoSet() + ["Default"]
        
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            
            for thermo_set, data in self.thermoDict.items():
                row = [thermo_set] + [data[key] for key in self.ThermoSet()] + [data["Default"]]
                writer.writerow(row)

    def write_to_json(self, filename: str):
        with open(filename, 'w') as file:
            json.dump(self.thermoDict, file, indent=4)

    def write_to_text(self, filename: str):
        table = PrettyTable()
        table.field_names = ["Thermo Set"] + self.ThermoSet() + ["Default"]
        
        for thermo_set, data in self.thermoDict.items():
            row = [thermo_set] + [data[key] for key in self.ThermoSet()] + [data["Default"]]
            table.add_row(row)
        
        with open(filename, 'w') as file:
            file.write(str(table))

    def write_to_sqlite(self, db_filename: str):
        conn = sqlite3.connect(db_filename)
        cursor = conn.cursor()
        
        cursor.execute(f"""
            CREATE TABLE IF NOT EXISTS thermo_data (
                simname TEXT,
                thermo_set TEXT,
                {', '.join([f'"{item}" TEXT' for item in self.ThermoSet()])},
                default_thermo_set TEXT
            )
        """)
        
        for thermo_set, data in self.thermoDict.items():
            cursor.execute(f"""
                INSERT INTO thermo_data (simname, thermo_set, {', '.join([f'"{item}"' for item in self.ThermoSet()])}, default_thermo_set)
                VALUES (?, ?, {', '.join(['?' for _ in self.ThermoSet()])}, ?)
            """, [self.SimName, thermo_set] + [data[key] for key in self.ThermoSet()] + [data["Default"]])
        
        conn.commit()
        conn.close()
   

if __name__ == "__main__":
    file_path = r"C:\Users\franc\proII\HEFA\HEFA 25_02_24\HEFA\C.pr1"
    write_to_file_path = r"C:\Users\franc\Documents"
    try:
        P2DB, P2SRV = instantiate_P2DB(file_path)
        thermo = Thermo(P2DB)
        thermo.write_to_excel(f"{write_to_file_path}/thermo_data.xlsx")
        thermo.write_to_csv(f"{write_to_file_path}/thermo_data.csv")
        thermo.write_to_json(f"{write_to_file_path}/thermo_data.json")
        thermo.write_to_text(f"{write_to_file_path}/thermo_data.txt")
        thermo.write_to_sqlite(f"{write_to_file_path}/thermo_data.db")
    except ConnectionError as e:
        print(e)         