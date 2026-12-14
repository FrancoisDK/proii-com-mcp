import pandas as pd
import json
from pathlib import Path
from typing import Any
from P2com import instantiate_P2DB
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

# Constants
AUTHOR = "Francois de Klerk"
VERSION = "1.0"
UNDEFINED_LIBRARY_NUMBER = -2111111111

SimSciLib_loc = Path(__file__).parent / "SimSciLib.json"
with open(SimSciLib_loc, 'r') as _f:
    _SimSciLib_json = json.load(_f)
_df_SimSciLib: pd.DataFrame = pd.DataFrame.from_dict(_SimSciLib_json)

CompTypes = ["mol%", "wt%", "LV%"]    
	
class StreamsComposition:
            
        def __init__(self, P2DB: Any, stream_name: str) -> None:
                        
            """
            Initialize Stream object with PRO/II database connection.

            Parameters:
            -----------
            file_name : Any
                The file name or path to the PRO/II database file.
            stream_name : str
                The name of the stream to be analyzed.
            """
            self.P2DB = P2DB
            self.stream_name = stream_name
            self.SimSciLib()
            self.component_IDs = self.component_ids()
            self.component_carbon_number = self.components_carbon_number()
            self.compositions = self.stream_all_phases_composition()

        def stream_all_phases_composition(self) -> dict:
            """
            Generates a dictionary of stream compositions for all phases based on the SimSciLib file.
            
            Parameters:
            -----------
            CompTypes : list
                A list of composition types. Options are "mol%", "wt%", and "LV%".
            
            Returns:
            --------
            dict
                A dictionary containing:
                - "PII Component Names": List of all reported component IDs.
                - "SimSciLib Component Names": List of component names based on SimSci Library alias names.
                - "Component MW": List of molecular weights for each component used in the simulation.
                - "Carbon Number": List of carbon counts for each component.
                - "PlaceHolder": List of unit of measure for each component.
                - Composition percentages for each stream based on the specified phase type and composition type.
            
            Notes:
            ------
            - The function uses a global object `P2DB` which is accessible to all functions and is instantiated with the function `instantiate_P2DB(file_path)`.
            - The function calculates the composition percentages for the total stream, vapor phase, and liquid phase.
            - The function handles different composition types ("mol%", "wt%", "LV%") and converts the composition percentages accordingly.
            """
            compositions = {
                "Total Composition": {},
                "Vapor Composition": {},
                "Liquid Composition": {}
            }
            # Get compositions for all composition types
            for comp_type in CompTypes:
                # Get total, vapor, and liquid compositions including C5+,C6+,C7+ for each composition type
                total_comp = self.stream_dict(SimSciLib=self.df_SimSciLib, PhaseType="TotalComposition", CompType=comp_type)
                total_comp_C5=self.CarbCount(total_comp, 5, total_comp["Composition Percentages"])
                total_comp_C6=self.CarbCount(total_comp, 6, total_comp["Composition Percentages"])
                total_comp_C7=self.CarbCount(total_comp, 7, total_comp["Composition Percentages"])
                total_comp["C5+"] = total_comp_C5
                total_comp["C6+"] = total_comp_C6
                total_comp["C7+"] = total_comp_C7

                # Get vapor compositions including C5+,C6+,C7+ for each composition type
                vapor_comp = self.stream_dict(SimSciLib=self.df_SimSciLib, PhaseType="VaporComposition", CompType=comp_type)
                vapor_comp_C5=self.CarbCount(vapor_comp, 5, vapor_comp["Composition Percentages"])
                vapor_comp_C6=self.CarbCount(vapor_comp, 6, vapor_comp["Composition Percentages"])
                vapor_comp_C7=self.CarbCount(vapor_comp, 7, vapor_comp["Composition Percentages"])
                vapor_comp["C5+"] = vapor_comp_C5
                vapor_comp["C6+"] = vapor_comp_C6
                vapor_comp["C7+"] = vapor_comp_C7


                # Get liquid compositions including C5+,C6+,C7+ for each composition type
                liquid_comp = self.stream_dict(SimSciLib=self.df_SimSciLib, PhaseType="LiquidComposition", CompType=comp_type)
                liquid_comp_C5=self.CarbCount(liquid_comp, 5, liquid_comp["Composition Percentages"])
                liquid_comp_C6=self.CarbCount(liquid_comp, 6, liquid_comp["Composition Percentages"])
                liquid_comp_C7=self.CarbCount(liquid_comp, 7, liquid_comp["Composition Percentages"])
                liquid_comp["C5+"] = liquid_comp_C5
                liquid_comp["C6+"] = liquid_comp_C6
                liquid_comp["C7+"] = liquid_comp_C7

                
                compositions["Total Composition"][comp_type] = total_comp if total_comp else {comp: "n/a" for comp in self.component_ids}
                compositions["Vapor Composition"][comp_type] = vapor_comp if vapor_comp else {comp: "n/a" for comp in self.component_ids}
                compositions["Liquid Composition"][comp_type] = liquid_comp if liquid_comp else {comp: "n/a" for comp in self.component_ids}
                

            return compositions  
          
          

        def SimSciLib(self) -> pd.DataFrame:
            """
            Return the module-level cached SimSciLib DataFrame (built once at import).
            """
            self.df_SimSciLib = _df_SimSciLib
            return self.df_SimSciLib

        def Lib_Id(self,Component:str)->str:
            oCompCalc = self.P2DB.ActivateObject("CompCalc","CompCalc") 
            ProIICompId=list(oCompCalc.GetAttribute("ComponentId",-1))
            LibraryNumber=list(oCompCalc.GetAttribute("LibraryNumber",-1))
            ComponentId_Name = []
            i = 0
            for  Id in ProIICompId:
                
                if LibraryNumber[i] == -2111111111:
                    ComponentId_Name.append(ProIICompId[i])
                else:
                    ix = self.df_SimSciLib.loc[self.df_SimSciLib['SimSci ID']==LibraryNumber[i]]
                    name=ix['Name'].values[0]
                    ComponentId_Name.append(name)
                    
                i+=1     
            dict1 = dict(zip(ProIICompId, ComponentId_Name))
            return dict1.get(Component,"not found")   
          

        def calc_stream_phase(self, VapFrac, LiqFrac, WatFrac, SolFrac) -> str:
            """
            Determine the phase of the stream based on the given fractions.

            Parameters:
            -----------
            VapFrac : float
                Vapor fraction of the stream.
            LiqFrac : float
                Liquid fraction of the stream.
            WatFrac : float
                Water fraction of the stream.
            SolFrac : float
                Solid fraction of the stream.

            Returns:
            --------
            str
                The phase of the stream, which can be "Mixed", "Solid", "Vapor", "Liquid", or "Water".
            """
            phase = "Mixed"
            if SolFrac == 1:
                phase = "Solid"
                return phase
            if VapFrac >= 1:
                phase = "Vapor"
                return phase
            if LiqFrac >= 1:
                phase = "Liquid"
                return phase
            if WatFrac >= 1:
                phase = "Water"
            return phase

        def component_ids(self) -> list:
            """
            Get the component IDs for the stream.
            
            Returns:
            --------
            list
                A list of component IDs for the stream.
            """
            oCompCalc = self.P2DB.ActivateObject("CompCalc","CompCalc") 
            component_IDs = list(oCompCalc.GetAttribute("ComponentId",-1))
            self.component_IDs = component_IDs
            return component_IDs
            oCompCalc = self.P2DB.ActivateObject("CompCalc","CompCalc") 
            self.component_IDs = list(oCompCalc.GetAttribute("ComponentId",-1))
            return self.component_IDs
        
        def components_carbon_number(self) -> dict:
            """
            Get the carbon numbers for the components in the stream.
            
            Returns:
            --------
            dict
                A dictionary containing the component IDs and carbon numbers for each component in the stream.
            """
            oCompCalc = self.P2DB.ActivateObject("CompCalc","CompCalc") 
            CarbonNum = list(oCompCalc.GetAttribute("CarbonNum",-1))
            dict = {}
            dict["Component IDs"] = self.component_IDs
            dict["Carbon Numbers"] = CarbonNum
            return dict

        def stream_dict(self, SimSciLib: pd.DataFrame, PhaseType: str, CompType: str) -> dict:
                """
                Generates a dictionary of stream compositions based on the SimSciLib file and specified phase type.
                
                Parameters:
                -----------
                SimSciLib : pd.DataFrame
                    SimSci Library of components which includes: SimSci ID, Name, Formula, Alias1, Alias2, Alias4, Alias5, Alias6, Alias7, Component Family.
                PhaseType : str
                    The phase type for the composition. Options are "TotalComposition", "VaporComposition", or "LiquidComposition".
                CompType : str
                    The composition type. Options are "mol%", "wt%", or "LV%".
                
                Returns:
                --------
                dict
                    A dictionary containing:
                    - "PII Component Names": List of all reported component IDs.
                    - "SimSciLib Component Names": List of component names based on SimSci Library alias names.
                    - "Component MW": List of molecular weights for each component used in the simulation.
                    - "Carbon Number": List of carbon counts for each component.
                    - "PlaceHolder": List of unit of measure for each component.
                    - Composition percentages for each stream based on the specified phase type and composition type.
                
                Notes:
                - The function uses a global object `P2DB` which is accessible to all functions and is instantiated with the function `instantiate_P2DB(file_path)`.
                - The function uses a global object `P2DB` which is accessible to all functions and is instantiated with the function `P2SRVinit(FileLoc)`.
                - The function calculates the composition percentages based on the specified phase type and composition type.
                - If the phase type is "TotalComposition", the function calculates the composition percentages for the total stream.
                - If the phase type is "VaporComposition" or "LiquidComposition", the function calculates the composition percentages for the vapor or liquid phase respectively.
                - The function handles different composition types ("mol%", "wt%", "LV%") and converts the composition percentages accordingly.
                """
                rhoWater = 999.014
                try:
                    oCompCalc = self.P2DB.ActivateObject("CompCalc", "CompCalc")
                except AttributeError as e:
                    print(f"Error: {e}")
                    return {}

                ComponentId = [str(comp_id) for comp_id in oCompCalc.GetAttribute("ComponentId", -1)]  # converts immutable tuple into list of strings for dict insert - add later C5+.....
                nComp = len(ComponentId)
                zeroList = [0] * nComp
                MolWeight = list(oCompCalc.GetAttribute("MolWeight", -1))  # converts immutable tuple into list for dictionary insertion
                CarbonNum = list(oCompCalc.GetAttribute("CarbonNum", -1))  # converts immutable tuple into list for dictionary insertion
                LibraryNumber = list(oCompCalc.GetAttribute("LibraryNumber", -1))
                SG = list(oCompCalc.GetAttribute("SpecGravity", -1))
                
                CompId_FullName, UoMList = self._process_component_attributes(ComponentId, LibraryNumber, CompType, SimSciLib)

                dict = {}
                # Add lists to dictionary
                dict["PII Component Names"] = ComponentId
                #ComponentId.extend(["C5+", "C6+", "C7+"])
                dict["SimSciLib Component Names"] = CompId_FullName
                dict["Component MW"] = MolWeight
                dict["Carbon Number"] = CarbonNum
                dict["PlaceHolder"] = UoMList

                # Add component mol fractions to dictionary for the stream
                        # Activate stream object with error handling
                oStream = self.P2DB.ActivateObject("Stream", self.stream_name)
                if oStream is None:
                    print(f"Warning: Could not activate stream {self.stream_name}")
                    return dict

                self.strmPhase = self.calc_stream_phase(oStream.GetAttribute("VaporFraction"), oStream.GetAttribute("LiquidFraction"),
                                                        oStream.GetAttribute("WaterFraction"), oStream.GetAttribute("SolidFraction"))
                # Initialize CompPerc to zeros
                CompPerc = [0] * len(ComponentId)
                # Check phase conditions
                if ((self.strmPhase == 'Vapor' and PhaseType == "LiquidComposition") or 
                    (self.strmPhase == 'Liquid' and PhaseType == "VaporComposition")):
                    # Return dictionary with zero compositions
                    dict["Composition Percentages"] = CompPerc
                    return dict
        
                GoAhead = True # Initialize GoAhead to True to ensure it has a value
                if self.strmPhase == 'Vapor' and PhaseType == "LiquidComposition":
                    GoAhead = False
                if GoAhead:
                    # Build mol-% basis once so fallback branches are always safe.
                    CompMolFrac = list(oStream.GetAttribute(PhaseType, -1))
                    CompMolPerc = [i * 100 for i in CompMolFrac]

                    if CompType == "wt%":
                        oStream.GetAttribute("TotalMolarRate")
                        Bulk = self.P2DB.ActivateObject("SrBulkProp", self.stream_name)
                        if Bulk is not None:
                            BulkMwOfPhase = Bulk.GetAttribute("BulkMwOfPhase")
                            CompWtRate = [val * MolWeight[j] for j, val in enumerate(CompMolPerc)]
                            TotalWtRate = sum(CompWtRate)
                            if TotalWtRate == 0:
                                TotalWtRate = 1
                            CompWtPerc = [CompWtRate[j] / TotalWtRate * 100 for j in range(len(CompWtRate))]  # used this option to take care streams with free water.
                            CompPerc = CompWtPerc
                        else:
                            CompPerc = CompMolPerc
                    elif CompType == 'LV%':
                        Bulk = self.P2DB.ActivateObject("SrBulkProp", self.stream_name)
                        if Bulk is not None:
                            BulkMwOfPhase = Bulk.GetAttribute("BulkMwOfPhase")
                            BulkSG = Bulk.GetAttribute("BulkDensityStd") / rhoWater
                            if BulkMwOfPhase != 0:
                                CompLVPerc = [val * MolWeight[j] / SG[j] * BulkSG / BulkMwOfPhase for j, val in enumerate(CompMolPerc)]
                            else:
                                CompLVPerc = [0 for _ in CompMolPerc]
                            CompPerc = CompLVPerc
                        else:
                            CompPerc = CompMolPerc
                    elif CompType == 'mol%':
                        CompPerc = CompMolPerc

                dict["Composition Percentages"] = CompPerc
                return dict  # return dictionary of stream compositions

        def _process_component_attributes(self, ComponentId, LibraryNumber, CompType, SimSciLib):
            CompId_FullName = []  # Prepare List of component names based on SimSci Library Alias names
            UoMList = []
            for i, Id in enumerate(ComponentId):
                if LibraryNumber[i] == UNDEFINED_LIBRARY_NUMBER:
                    # Remove the CompType suffix since it will be shown in the column header
                    CompId_FullName.append(ComponentId[i])  # use assay names specific to simulation
                    UoMList.append(CompType)
                else:
                    ix = SimSciLib.loc[SimSciLib['SimSci ID'] == LibraryNumber[i]]
                    name = ix['Name'].values[0]
                    # Remove the CompType suffix since it will be shown in the column header
                    CompId_FullName.append(name)  # use SimSci Lib Assay names
                    UoMList.append(CompType)
            return CompId_FullName, UoMList                      

        def Stream_Components(self, df_SimSciLib: pd.DataFrame, PhaseType: str, TypeComp: str) -> dict:
                """
                Generates a dictionary of stream components based on the SimSciLib file and specified phase type.
                
                Parameters:
                -----------
                df_SimSciLib : pd.DataFrame
                    SimSci Library of components which includes: SimSci ID, Name, Formula, Alias1, Alias2, Alias4, Alias5, Alias6, Alias7, Component Family.
                PhaseType : str
                    The phase type for the composition. Options are "TotalComposition", "VaporComposition", or "LiquidComposition".
                TypeComp : str
                    The composition type. Options are "mol%", "wt%", or "LV%".
                
                Returns:
                --------
                dict
                    A dictionary containing:
                    - "P2Names": List of all reported component IDs.
                    - "CompNames": List of component names based on SimSci Library alias names.
                    - Composition percentages for the stream based on the specified phase type and composition type.
                """
                oCompCalc = self.P2DB.ActivateObject("CompCalc", "CompCalc")
                ComponentId = list(oCompCalc.GetAttribute("ComponentId", -1))
                LibraryNumber = list(oCompCalc.GetAttribute("LibraryNumber", -1))
                ComponentId_Name = []  # Prepare List of component names based on SimSci Library Alias names i.e. long names
                i = 0
                for Id in ComponentId:
                    if LibraryNumber[i] == -2111111111:
                        ComponentId_Name.append(f"{ComponentId[i]} - {TypeComp}")
                    else:
                        ix = df_SimSciLib.loc[df_SimSciLib['SimSci ID'] == LibraryNumber[i]]
                        name = ix['Name'].values[0]
                        ComponentId_Name.append(f"{name} - {TypeComp}")
                    i += 1
                nP2Name = len(ComponentId)
                ComponentId.extend(["C5+", "C6+", "C7+"])
                ComponentId_Name.extend(["C5+", "C6+", "C7+"])
                dict = {}
                dict["P2Names"] = ComponentId
                oStream = self.P2DB.ActivateObject("Stream", self.stream_name)
                CompMolFrac = list(oStream.GetAttribute(PhaseType, -1))  # this
                dict[self.stream_name] = CompMolFrac
                return dict
        
        def CarbCount(self, dict: dict, CarbonSum: float,listCompPerc: list) -> float:
           
            """
            Calculate the sum of component percentages based on carbon number criteria.
            Args:
                dict (dict): Dictionary containing component information with keys "Carbon Number" and "SimSciLib Component Names".
                CarbonSum (float): The carbon number threshold for summing component percentages.
                Type (str): The type of calculation to perform. If 'Assay', sum components with carbon number less than or equal to CarbonSum.
                            Otherwise, sum components with carbon number greater than or equal to CarbonSum.
                listCompPerc (list): List of component percentages corresponding to the components in the dictionary.
            Returns:
                float: The sum of component percentages based on the specified criteria.
            """
                       
            sum:float=0
            CompCarb=dict["Carbon Number"]
            compName = dict["SimSciLib Component Names"]
            sum = 0
            j:int=0
            for comp in compName:
              if CompCarb[j] >= CarbonSum:
                 sum = sum+listCompPerc[j]
              j+=1             
            return sum
        
        def export_composition_to_excel(self, filename: str = "stream_composition.xlsx") -> None:
            """
            Exports stream composition data to Excel with separate sections for Total, Vapor and Liquid compositions.
            Each section includes mol%, wt%, and LV% compositions.
            
            Args:
                filename (str): Name of the Excel file to create. Defaults to "stream_composition.xlsx"
            """
            try:
                workbook = Workbook()
                # Remove default sheet
                workbook.remove(workbook.active)
                # Create worksheet
                worksheet = workbook.create_sheet("Stream Composition")

                # Define phases and composition types
                phases = ["Total Composition", "Vapor Composition", "Liquid Composition"]
                comp_types = ["mol%", "wt%", "LV%"]

                # Write headers
                row = 1
                worksheet.cell(row=row, column=1, value="Phase")
                worksheet.cell(row=row, column=2, value="Component")
                
                # Write composition type headers
                col = 3
                for comp_type in comp_types:
                    worksheet.cell(row=row, column=col, value=comp_type)
                    worksheet.cell(row=row, column=col).font = Font(bold=True)
                    col += 1
                row += 1

                # Write data for each phase
                for phase in phases:
                    # Write phase header
                    worksheet.cell(row=row, column=1, value=phase)
                    worksheet.cell(row=row, column=1).font = Font(bold=True)
                    row += 1
                    
                    # Get component names from first composition type
                    comp_names = self.compositions[phase]["mol%"]["SimSciLib Component Names"]
                    
                    # Write data for each component
                    for i, comp_name in enumerate(comp_names):
                        worksheet.cell(row=row, column=1, value=phase)
                        worksheet.cell(row=row, column=2, value=comp_name)
                        
                        # Write values for each composition type
                        col = 3
                        for comp_type in comp_types:
                            value = self.compositions[phase][comp_type]["Composition Percentages"][i]
                            worksheet.cell(row=row, column=col, value=float(value))
                            col += 1
                        row += 1
                    
                    # Write C5+, C6+, C7+ values
                    for plus_cut in ["C5+", "C6+", "C7+"]:
                        worksheet.cell(row=row, column=1, value=phase)
                        worksheet.cell(row=row, column=2, value=float(plus_cut))
                        
                        col = 3
                        for comp_type in comp_types:
                            value = self.compositions[phase][comp_type].get(plus_cut, 0)
                            worksheet.cell(row=row, column=col, value=float(value))
                            col += 1
                        row += 1
                    
                    # Add space between phases
                    row += 1

                # Format worksheet
                worksheet.column_dimensions['A'].width = 20  # Phase column
                worksheet.column_dimensions['B'].width = 50  # Component name column
                for col in range(3, 6):  # Composition columns
                    worksheet.column_dimensions[chr(64 + col)].width = 15

                workbook.save(filename)
                print(f"Stream composition exported to {filename}")
                
            except Exception as e:
                print(f"Error exporting stream composition to Excel: {str(e)}")
            
              
        
if __name__ == "__main__":    
     # Initialize P2DB connection
    file_path = r"C:\Program Files\SIMSCI\PROII102\User\Applib\A3G_HDS_Reactor_section.prz"
    stream_name = "1"
    try:
        P2DB, P2SRV = instantiate_P2DB(file_path)
        print("Successfully connected to P2DB")
        # Create StreamComposition object and export to Excel
        stream = StreamsComposition(P2DB=P2DB, stream_name=stream_name)
        stream.export_composition_to_excel("stream_1_composition.xlsx")

    except ConnectionError as e:
        print(e)
        exit(1)
    
    print('end')
    """ total_compositions_mol = stream.compositions["Total Composition"]["mol%"]
    print("Total Compositions (mol%):")
    component_names = total_compositions_mol["SimSciLib Component Names"]
    composition_percentages = total_compositions_mol["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")

    total_compositions_wt = stream.compositions["Total Composition"]["wt%"]
    print("\nTotal Compositions (wt%):")
    component_names = total_compositions_wt["SimSciLib Component Names"]
    composition_percentages = total_compositions_wt["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")

    total_compositions_lv = stream.compositions["Total Composition"]["LV%"]
    print("\nTotal Compositions (LV%):")
    component_names = total_compositions_lv["SimSciLib Component Names"]
    composition_percentages = total_compositions_lv["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")

    vapor_compositions_mol = stream.compositions["Vapor Composition"]["mol%"]
    print("\nVapor Compositions (mol%):")
    component_names = vapor_compositions_mol["SimSciLib Component Names"]
    composition_percentages = vapor_compositions_mol["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")

    vapor_compositions_wt = stream.compositions["Vapor Composition"]["wt%"]
    print("\nVapor Compositions (wt%):")
    component_names = vapor_compositions_wt["SimSciLib Component Names"]
    composition_percentages = vapor_compositions_wt["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")

    vapor_compositions_lv = stream.compositions["Vapor Composition"]["LV%"]
    print("\nVapor Compositions (LV%):")
    component_names = vapor_compositions_lv["SimSciLib Component Names"]
    composition_percentages = vapor_compositions_lv["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")

    liquid_compositions_mol = stream.compositions["Liquid Composition"]["mol%"]
    print("\nLiquid Compositions (mol%):")
    component_names = liquid_compositions_mol["SimSciLib Component Names"]
    composition_percentages = liquid_compositions_mol["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")

    liquid_compositions_wt = stream.compositions["Liquid Composition"]["wt%"]
    print("\nLiquid Compositions (wt%):")
    component_names = liquid_compositions_wt["SimSciLib Component Names"]
    composition_percentages = liquid_compositions_wt["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")

    liquid_compositions_lv = stream.compositions["Liquid Composition"]["LV%"]
    print("\nLiquid Compositions (LV%):")
    component_names = liquid_compositions_lv["SimSciLib Component Names"]
    composition_percentages = liquid_compositions_lv["Composition Percentages"]
    for i, comp in enumerate(component_names):
        print(f"{comp}: {composition_percentages[i]}")
 """
