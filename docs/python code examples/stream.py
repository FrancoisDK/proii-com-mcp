import re
import numbers
import numpy as np
from datetime import datetime
from typing import Any, Final
from dataclasses import dataclass
from P2com import instantiate_P2DB
import json
from openpyxl import Workbook

class Stream:
    # Add this at the class level, before __init__
    STREAM_TYPES = {
        1: "Composition defined",
        2: "Assay",
        10: "Refinery gas",
        }

    def __init__(self, P2DB: Any, stream_name: str):
        """Initialize Stream object with PRO/II database connection"""
        self.P2DB = P2DB
        self.stream_name = stream_name
        self.stream_warnings = []
        self.warning_count = 0
        #self.stream_obj = self.P2DB.ActivateObject("Stream", stream_name)
        self.R_GAS = PhysicalConstants.R_GAS
        self.RHO_WATER = PhysicalConstants.RHO_WATER
        self.MW_HYDROGEN = PhysicalConstants.MW_HYDROGEN
        self.MW_H2S = PhysicalConstants.MW_H2S
        self.MW_AMMONIA = PhysicalConstants.MW_AMMONIA
        self.MW_WATER = PhysicalConstants.MW_WATER
        self.StandardVolume = StandardAttributes(P2DB).volume # Standard volume from WorkDim
         # Get current timestamp
        self.import_date = datetime.now().isoformat() # was used for sqlite database tables
        #self.simulation_name = simulation_name # Already in MainWindow class

        # LOAD PRO/II OBJECTS AND ATTRIBUTES
        self._safe_load("PR2 objects", self.load_PR2_objects)
        self._safe_load("general data", self.load_General_Stream_Data)
        self._safe_load("total data", self.load_Total_Stream_Data)
        self._safe_load("vapor data", self.load_Vapor_Stream_Data)
        self._safe_load("liquid data", self.load_Liquid_Stream_Data)
        self._safe_load("boiling point curves", self.load_boiling_point_curves)
        self._safe_load("refinery data", self.load_Refinery_Stream_Data)
        self._safe_load("cloud/pour points", self.load_cloud_pour_point)
        self._safe_load("decant properties", self.load_decant_properties)
        self._safe_load("other properties", self.load_other_properties)


        # DICTIONARIES TO HOLD THE STREAM DATA
        self.Stream_Data = {}
        try:
            self.Stream_Data = self.stream_dictionary()
        except Exception as exc:
            self.stream_warnings.append(
                {
                    "stream": self.stream_name,
                    "stage": "stream dictionary",
                    "message": str(exc),
                }
            )
            self.Stream_Data = self._minimal_stream_data()

        self.warning_count = len(self.stream_warnings)
        self.Stream_Data.setdefault("General Data", {})["Stream Warning Count"] = self.warning_count
        """  # Dictionary for general stream data
        self.General_Stream_Data ={}
        self.General_Stream_Data = self.get_general_stream_data()
        
        # Dictionary for total stream data
        self.Total_Stream_Data ={}
        self.Total_Stream_Data = self.get_total_stream_properties()

        # Dictionary for vapor stream data        
        self.Vapor_Stream_Data = {}
        self.Vapor_Stream_Data = self.get_vapor_stream_properties()

        # Dictionary for liquid stream data
        self.Liquid_Stream_Data = {}
        self.Liquid_Stream_Data = self.get_liquid_stream_properties()

        # Dictionary for refinery stream data
        self.Refinery_Stream_Data = {}
        self.Refinery_Stream_Data = self.get_refinery_stream_properties()

        # Dictionary for other properties
        self.Other_Properties = {}
        self.Other_Properties = self.get_other_properties() """

    def _safe_load(self, stage: str, loader) -> None:
        """Execute one load stage and collect warnings instead of raising."""
        try:
            loader()
        except Exception as exc:
            self.stream_warnings.append(
                {
                    "stream": self.stream_name,
                    "stage": stage,
                    "message": str(exc),
                }
            )

    def _minimal_stream_data(self) -> dict:
        """Fallback payload when full stream dictionary construction fails."""
        return {
            "General Data": {
                "Stream Name": self.stream_name,
                "Stream Description": "n/a",
                "Stream Phase": "n/a",
            },
            "Total Stream Properties": {},
            "Vapor Properties": {},
            "Liquid Properties": {},
            "Refinery Properties": {},
            "Other Properties": {},
            "Distillation curves": {},
        }



    def load_boiling_point_curves(self):
        """Load boiling point curves from PRO/II database"""

        DC = ["IBP","5%","10%","30%","50%","70%","90%","95%","FBP"]
        Extra = self.P2DB.ActivateObject("SrExtraProp", self.stream_name)
        self.TBP_760LV ={}
        self.TBP_760Wt = {}
        self.D2887_760Wt = {}
        self.D86_760LV = {}
        self.D1160_760LV={}
        if Extra is None:
            for j in range(0,9):
                self.TBP_760LV[DC[j]] = 'n/a'
                self.TBP_760Wt[DC[j]] = 'n/a'
                self.D2887_760Wt[DC[j]] = 'n/a'
                self.D86_760LV[DC[j]] = 'n/a'
                self.D1160_760LV[DC[j]] = 'n/a'
        else:        
            for j in range(0,9):
                self.TBP_760LV[DC[j]] = self.is_valid_value(Extra.GetAttribute("HCTotTBPat760LV", j))
                self.TBP_760Wt[DC[j]] = self.is_valid_value(Extra.GetAttribute("HCTotTBPat760Wt", j))
                self.D2887_760Wt[DC[j]] = self.is_valid_value(Extra.GetAttribute("HCTotD2887at760Wt", j))
                self.D86_760LV[DC[j]] = self.is_valid_value(Extra.GetAttribute("HCTotD86at760LV", j))
                self.D1160_760LV[DC[j]] = self.is_valid_value(Extra.GetAttribute("HCTotD1160at760LV", j))
        distillation_curve = {}
        distillation_curve["TBP 760LV"] = self.TBP_760LV
        distillation_curve["TBP 760Wt"] = self.TBP_760Wt
        distillation_curve["D2887 760Wt"] = self.D2887_760Wt
        distillation_curve["D86 760LV"] = self.D86_760LV
        distillation_curve["D1160 760LV"] = self.D1160_760LV
        self.Distillation_Curve = distillation_curve            

    def load_PR2_objects(self):
        """
        Loads various PRO/II objects and assigns them to instance variables.

        This method activates several objects from the P2DB database using the stream name
        and assigns them to instance variables for further use. The objects activated include:
        - StreamIn
        - Stream
        - SrBulkProp
        - SrDecProp
        - SrTempOut
        - SrExtraProp
        - ThermoGlob

        Additionally, it retrieves the default method calculation attribute from the ThermoGlob object.

        Attributes:
            oStrIn: Activated object for "StreamIn".
            oStream: Activated object for "Stream".
            oBulk: Activated object for "SrBulkProp".
            oDec: Activated object for "SrDecProp".
            oStrOut: Activated object for "SrTempOut".
            oExtra: Activated object for "SrExtraProp".
            oThermoGlob: Activated object for "ThermoGlob".
            DefaultMethod: Default method calculation attribute from the ThermoGlob object.
        """
        self.oStrIn = self.P2DB.ActivateObject("StreamIn", self.stream_name)
        self.oStream = self.P2DB.ActivateObject("Stream", self.stream_name)
        self.oBulk = self.P2DB.ActivateObject("SrBulkProp", self.stream_name)
        self.oDec = self.P2DB.ActivateObject("SrDecProp", self.stream_name)
        self.oStrOut = self.P2DB.ActivateObject("SrTempOut", self.stream_name)
        self.oExtra = self.P2DB.ActivateObject("SrExtraProp", self.stream_name)
        self.oRef = self.P2DB.ActivateObject("SrRefProp", self.stream_name)
        self.oThermoGlob = self.P2DB.ActivateObject("ThermoGlob","THERMOGLOB")
        self.DefaultMethod = self.oThermoGlob.GetAttribute("DfltMethCal")

    def load_General_Stream_Data(self):
        """Load stream data from PRO/II database"""
         
        
        self.paris_pfd_stream_name="n/a"
        self.paris_pfd_description="n/a"
        
        if self.oStrIn is None:
            self.stream_description = ""
            self.ReferenceStreamId = ""
            self.BlendName = ""
            self.XBlendName =""
        else:   
            strmDescription_spaces = self.oStrIn.GetAttribute("StreamName")
            self.stream_description = self.remove_extra_spaces(strmDescription_spaces)
            self.ReferenceStreamId=self.oStrIn.GetAttribute("ReferenceStreamId")
            self.BlendName=self.oStrIn.GetAttribute("BlendName")
            self.XBlendName=self.oStrIn.GetAttribute("XBlendName")
        if self.oStream is None:
            self.UnitFrom="n/a"
            self.UnitTo="n/a"
            self.NumReferencingStrms=0
            self.StreamTypeFlag="n/a"
            self.StreamThermoMethod="n/a"
        else:
            HCVapMwOfPhase = 0
            HCVapMassRate = 0
            self.UnitFrom=self.oStream.GetAttribute("UnitFrom")
            self.UnitTo=self.oStream.GetAttribute("UnitTo")
            self.NumReferencingStrms=self.oStream.GetAttribute("NumReferencingStrms")
            self.StreamTypeFlag=self.StreamTypeIs(self.oStream.GetAttribute("StreamTypeFlag"))
            self.StreamThermoMethod=self.oStream.GetAttribute("StreamThermoMethod")
            if self.StreamThermoMethod=="":
                self.StreamThermoMethod=self.DefaultMethod
                
    def load_Total_Stream_Data(self):
        """
        Load total stream data from PRO/II database with validation.
        This method retrieves various attributes related to the stream and bulk properties
        from the PRO/II database, validates them, and calculates additional properties.
        Attributes:
            oStream (object): The stream object from which attributes are retrieved.
            oBulk (object): The bulk object from which attributes are retrieved.
        Stream Attributes:
            - TotalMolarRate: Total molar rate of the stream.
            - Temperature: Temperature of the stream.
            - Pressure: Pressure of the stream.
            - InertWeightRate: Inert weight rate of the stream.
            - TotalMolarEnthalpy: Total molar enthalpy of the stream.
            - InertWeightEnthalpy: Inert weight enthalpy of the stream.
            - LiquidMolarEnthalpy: Liquid molar enthalpy of the stream.
            - WaterMolarEnthalpy: Water molar enthalpy of the stream.
            - VaporFraction: Vapor fraction of the stream.
            - LiquidFraction: Liquid fraction of the stream.
            - WaterFraction: Water fraction of the stream.
            - SolidFraction: Solid fraction of the stream.
            - VaporMolarEnthalpy: Vapor molar enthalpy of the stream.
            - VaporZFmKVal: Vapor Z factor from K value.
            - KinViscAt50C: Kinematic viscosity at 50°C.
            - KinViscAt100C: Kinematic viscosity at 100°C.
            - VaporMolarCp: Vapor molar heat capacity.
            - LiquidMolarCp: Liquid molar heat capacity.
            - WaterLiqMolarCp: Water liquid molar heat capacity.
            - LiquidZFmDensity: Liquid Z factor from density.
        Bulk Attributes:
            - BulkMwOfPhase: Bulk molecular weight of the phase.
            - BulkEntropy: Bulk entropy.
            - BulkCritTemp: Bulk critical temperature.
            - BulkCritPres: Bulk critical pressure.
            - BulkDensityStd: Bulk density at standard conditions.
            - BulkUOPKvalue: Bulk UOP K value.
            - BulkGrossHeatValue: Bulk gross heat value.
            - BulkLowerHeatValue: Bulk lower heat value.
        Calculated Properties:
            - TotalMassRate: Total mass rate of the stream.
            - TotalEnthalpy: Total enthalpy of the stream.
            - TotalSpecificEnthalpy: Total specific enthalpy of the stream.
            - TotalEntropy: Total entropy of the stream.
            - TotalSpecificEntropy: Total specific entropy of the stream.
            - TotalStdLiquidRate: Total standard liquid rate of the stream.
            - TotalSGLiquid: Total specific gravity of the liquid.
            - TotalUOPK: Total UOP K value.
            - WetLiquidFraction: Wet liquid fraction of the stream.
            - ReducedTemp: Reduced temperature of the stream.
            - ReducedPres: Reduced pressure of the stream.
            - VaporWeightFraction: Vapor weight fraction of the stream.
            - WetWtLiquidFraction: Wet weight liquid fraction of the stream.
            - SolidWeightFraction: Solid weight fraction of the stream.
        Exceptions:
            - Prints an error message if there is an issue loading stream data.
        Returns:
            None
        """
        """Load total stream data from PRO/II database with validation"""
        if self.oStream is None:
            return
            
        try:
           
            self.stream_phase = self.calculate_phase(self.is_valid_value(self.oStream.GetAttribute("VaporFraction"), 0.0),
                                            self.is_valid_value(self.oStream.GetAttribute("LiquidFraction"), 0.0),
                                            self.is_valid_value(self.oStream.GetAttribute("WaterFraction"), 0.0),
                                            self.is_valid_value(self.oStream.GetAttribute("SolidFraction"), 0.0))
            
            # oStream properties block
            self.TotalMolarRate = self.is_valid_value(self.oStream.GetAttribute("TotalMolarRate"),0.0)
            self.Temperature = self.is_valid_value(self.oStream.GetAttribute("Temperature"),0.0)
            self.Pressure = self.is_valid_value(self.oStream.GetAttribute("Pressure"), 0)
            self.InertWeightRate = self.is_valid_value(self.oStream.GetAttribute("InertWeightRate"), 0)
            self.TotalMolarEnthalpy = self.is_valid_value(self.oStream.GetAttribute("TotalMolarEnthalpy"), 0)
            self.InertWeightEnthalpy = self.is_valid_value(self.oStream.GetAttribute("InertWeightEnthalpy"), 0)
            self.LiquidMolarEnthalpy = self.is_valid_value(self.oStream.GetAttribute("LiquidMolarEnthalpy"), 0)
            self.WaterMolarEnthalpy = self.is_valid_value(self.oStream.GetAttribute("WaterMolarEnthalpy"), 0)
            self.VaporFraction = self.is_valid_value(self.oStream.GetAttribute("VaporFraction"), 0)
            self.LiquidFraction = self.is_valid_value(self.oStream.GetAttribute("LiquidFraction"), 0)
            self.WaterFraction = self.is_valid_value(self.oStream.GetAttribute("WaterFraction"), 0)
            self.SolidFraction = self.is_valid_value(self.oStream.GetAttribute("SolidFraction"), 0)
            self.VaporMolarEnthalpy = self.is_valid_value(self.oStream.GetAttribute("VaporMolarEnthalpy"), 0)
            self.VaporZFmKVal = self.is_valid_value(self.oStream.GetAttribute("VaporZFmKVal"), 0)
            self.KinViscAt50C = self.is_valid_value(self.oStream.GetAttribute("KinViscAt50C"), 0)
            self.KinViscAt100C = self.is_valid_value(self.oStream.GetAttribute("KinViscAt100C"), 0)
            self.VaporMolarCp = self.is_valid_value(self.oStream.GetAttribute("VaporMolarCp"), 0)
            self.LiquidMolarCp = self.is_valid_value(self.oStream.GetAttribute("LiquidMolarCp"), 0)
            self.WaterLiqMolarCp = self.is_valid_value(self.oStream.GetAttribute("WaterLiqMolarCp"), 0)
           
            if isinstance(self.TotalMolarRate,numbers.Number): 
               self.TotalStdVaporRateNIST = self.TotalMolarRate * self.R_GAS * (0 + 273.15) / 101.325
               self.TotalStdVaporRateISA = self.TotalMolarRate * self.R_GAS * (15 + 273.15) / 101.325
               self.TotalStdVaporRateEPAv1 = self.TotalMolarRate * self.R_GAS * (20 + 273.15) / 101.325
               self.TotalStdVaporRateEPAv2 = self.TotalMolarRate * self.R_GAS * (25 + 273.15) / 101.325
               self.TotalStdVaporRateIUPAC = self.TotalMolarRate * self.R_GAS * (0 + 273.15) / 100
               self.TotalStdVaporRateSATP = self.TotalMolarRate * self.R_GAS * (25 + 273.15) / 100
               self.TotalStdVaporRateSPE_OSHA = self.TotalMolarRate * self.R_GAS * (((60 - 32) / 1.8) + 273.15) / (14.6959487755142 * 101.325 / 14.6959487755142)
               self.TotalStdVaporRateOPEC = self.TotalMolarRate * self.R_GAS * (((60 - 32) / 1.8) + 273.15) / (14.73 * 101.325 / 14.6959487755142)
            else:
                self.TotalStdVaporRateNIST = 0
                self.TotalStdVaporRateISA = 0
                self.TotalStdVaporRateEPAv1 = 0
                self.TotalStdVaporRateEPAv2 = 0
                self.TotalStdVaporRateIUPAC = 0
                self.TotalStdVaporRateSATP = 0
                self.TotalStdVaporRateSPE_OSHA = 0
                self.TotalStdVaporRateOPEC = 0
            
            if self.oBulk is None:
                self.BulkMwOfPhase = 0  
                self.VapMwOfPhase = 0
                self.LiqMwOfPhase = 0
                self.SolidMwOfPhase = 0
                self.SolidMoleRate = 0
                self.BulkEntropy = 0
                self.BulkCritTemp = 0
                self.BulkCritPres = 0
                self.BulkDensityStd = 0
                self.BulkDensityAct = 0
                self.API_Std_Density = 0
                self.BulkUOPKvalue = 0    
                self.BulkGrossHeatValue = 0
                self.BulkLowerHeatValue = 0

                self.TotalMassRate = 0
                self.TotalEnthalpy = 0
                self.TotalSpecificEnthalpy = 0
                self.TotalEntropy = 0
                self.TotalSpecificEntropy = 0
                self.TotalStdLiquidRate = 0
                self.TotalSGLiquid = 0
                self.TotalUOPK = 0
                self.WetLiquidFraction = 0
                self.ReducedTemp = 0
                self.ReducedPres = 0
            else:
                self.BulkMwOfPhase = self.is_valid_value(self.oBulk.GetAttribute("BulkMwOfPhase"),0)
                self.VapMwOfPhase = self.is_valid_value(self.oBulk.GetAttribute("VapMwOfPhase"),0)
                self.LiqMwOfPhase = self.is_valid_value(self.oBulk.GetAttribute("LiqMwOfPhase"), 0)
                self.SolidMwOfPhase = self.is_valid_value(self.oBulk.GetAttribute("SolidMwOfPhase"), 0)
                self.SolidMoleRate = self.is_valid_value(self.oBulk.GetAttribute("SolidMoleRate"), 0)
                self.BulkEntropy = self.is_valid_value(self.oBulk.GetAttribute("BulkEntropy"), 0)
                self.BulkCritTemp = self.is_valid_value(self.oBulk.GetAttribute("BulkCritTemp"), 0)
                self.BulkCritPres = self.is_valid_value(self.oBulk.GetAttribute("BulkCritPres"), 0)
                self.BulkDensityStd = self.is_valid_value(self.oBulk.GetAttribute("BulkDensityStd"), 0)
                self.BulkDensityAct = self.is_valid_value(self.oBulk.GetAttribute("BulkDensityAct"), 0)
                self.BulkUOPKvalue = self.is_valid_value(self.oBulk.GetAttribute("BulkUOPKvalue"), 0)
                self.BulkGrossHeatValue = self.is_valid_value(self.oBulk.GetAttribute("BulkGrossHeatValue"), 0)
                self.BulkLowerHeatValue = self.is_valid_value(self.oBulk.GetAttribute("BulkLowerHeatValue"), 0)
                
               
    
                self.TotalMassRate = self.TotalMolarRate*self.BulkMwOfPhase + self.InertWeightRate
                self.TotalEnthalpy = self.TotalMolarRate*self.TotalMolarEnthalpy + self.InertWeightRate*self.InertWeightEnthalpy
                self.TotalSpecificEnthalpy = (self.TotalMolarRate*self.TotalMolarEnthalpy + self.InertWeightRate*self.InertWeightEnthalpy)/(self.TotalMolarRate*self.BulkMwOfPhase+self.InertWeightRate)  
                self.TotalEntropy = self.BulkEntropy*self.TotalMolarRate
                self.TotalSpecificEntropy = self.BulkEntropy / self.BulkMwOfPhase
                self.TotalStdLiquidRate = self.TotalMassRate/self.BulkDensityStd  
                self.TotalSGLiquid = self.BulkDensityStd/self.RHO_WATER
                self.API_Std_Density = (141.5/self.TotalSGLiquid)-131.5
                self.WetLiquidFraction = self.LiquidFraction + self.WaterFraction
                self.ReducedTemp = self.Temperature/self.BulkCritTemp
                self.ReducedPres = self.Pressure/self.BulkCritPres
            
            if self.oStrOut is None:
                self.DewPointFixedPres=0
                self.BoilPointFixedPres=0
                self.DewPointFixedTemp=0
                self.FVP=0
            else:
                self.DewPointFixedPres=self.is_valid_value(self.oStrOut.GetAttribute("DewPointFixedPres"), 0)
                self.BoilPointFixedPres=self.is_valid_value(self.oStrOut.GetAttribute("BoilPointFixedPres"), 0)
                self.DewPointFixedTemp=self.is_valid_value(self.oStrOut.GetAttribute("DewPointFixedTemp"), 0)
                self.FVP=self.is_valid_value(self.oStrOut.GetAttribute("FVP"), 0)
            # Calculation Vapor Mass Fraction
            self.VaporWeightFraction=0
            if isinstance(self.VaporFraction,numbers.Number):
                if isinstance(self.VapMwOfPhase,numbers.Number) and isinstance(self.BulkMwOfPhase,numbers.Number):
                    if self.VaporFraction > 0 and self.VaporFraction < 1 and self.TotalMolarRate > 0 and self.VapMwOfPhase > 0 and self.BulkMwOfPhase > 0:
                        self.VaporWeightFraction=self.TotalMolarRate*self.VaporFraction*self.VapMwOfPhase/(self.TotalMolarRate*self.BulkMwOfPhase+self.InertWeightRate)
                elif self.VaporFraction==0:
                    self.VaporWeightFraction = 0
                elif self.VaporFraction==1:
                    self.VaporWeightFraction = 1
                else:   
                    self.VaporWeightFraction=0

         # Calculation Liquid Mass Fraction
            self.WetWtLiquidFraction=0
            if isinstance(self.WetLiquidFraction,numbers.Number):
                if isinstance(self.LiqMwOfPhase,numbers.Number) and isinstance(self.BulkMwOfPhase,numbers.Number):
                    if self.WetLiquidFraction > 0 and self.TotalMolarRate > 0 and self.LiqMwOfPhase > 0 and self.BulkMwOfPhase > 0:
                         self.WetWtLiquidFraction=self.TotalMolarRate*(self.WetLiquidFraction*self.LiqMwOfPhase)/(self.TotalMolarRate*self.BulkMwOfPhase+self.InertWeightRate)
                    elif self.WetLiquidFraction==0:
                        self.WetWtLiquidFraction = 0
                    elif self.WetLiquidFraction==1:
                        self.WetWtLiquidFraction = 1
                else:   
                    self.WetWtLiquidFraction=0    
                        
            self.SolidWeightFraction = 0 
            if isinstance(self.SolidMoleRate,numbers.Number) and isinstance(self.SolidMwOfPhase,numbers.Number) and isinstance(self.BulkMwOfPhase,numbers.Number):
                if self.SolidMoleRate > 0 and self.SolidMwOfPhase > 0 and self.BulkMwOfPhase > 0 and self.TotalMolarRate > 0:
                   self.SolidWeightFraction = self.SolidMoleRate*self.SolidMwOfPhase/(self.TotalMolarRate*self.BulkMwOfPhase+self.InertWeightRate)


        except Exception as e:
            print(f"Error loading stream data for {self.stream_name}: {str(e)}")

    def load_Vapor_Stream_Data(self):
        """
        Load vapor stream data from the PRO/II database and perform various calculations.
        This method retrieves vapor phase attributes from the PRO/II database, validates them, 
        and performs a series of calculations to determine various properties of the vapor stream.
        Attributes:
            VapMwOfPhase (float): Molecular weight of the vapor phase.
            VapDensityAct (float): Actual density of the vapor phase.
            VapEntropy (float): Entropy of the vapor phase.
            VaporMolarCp (float): Molar heat capacity of the vapor phase.
            VaporFraction (float): Fraction of the total stream that is vapor.
            TotalMolarRate (float): Total molar flow rate of the stream.
            VaporMolarEnthalpy (float): Molar enthalpy of the vapor phase.
            StandardVolume (float): Standard volume for calculations.
            R_GAS (float): Universal gas constant.
        Calculated Attributes:
            VaporMolarRate (float): Molar flow rate of the vapor phase.
            VaporMassRate (float): Mass flow rate of the vapor phase.
            VaporActVolRate (float): Actual volumetric flow rate of the vapor phase.
            VaporStdSG (float): Standard specific gravity of the vapor phase.
            VaporEnthalpy (float): Enthalpy of the vapor phase.
            VaporSpecificEnthalpy (float): Specific enthalpy of the vapor phase.
            VaporSpecificEntropy (float): Specific entropy of the vapor phase.
            VaporHeatCapacity (float): Heat capacity of the vapor phase.
            VaporStdVolRate (float): Standard volumetric flow rate of the vapor phase.
            Vapor_NIST (float): NIST standard volumetric flow rate.
            Vapor_ISA (float): ISA standard volumetric flow rate.
            Vapor_EPAv1 (float): EPA version 1 standard volumetric flow rate.
            Vapor_EPAv2 (float): EPA version 2 standard volumetric flow rate.
            Vapor_IUPAC (float): IUPAC standard volumetric flow rate.
            Vapor_SATP (float): SATP standard volumetric flow rate.
            Vapor_SPE_OSHA (float): SPE OSHA standard volumetric flow rate.
            Vapor_OPEC (float): OPEC standard volumetric flow rate.
        Note:
            This method assumes that the vapor fraction and other required attributes are already set.
            It also assumes that the `is_valid_value` and `is_larger_than_zero` methods are defined 
            elsewhere in the class to validate the retrieved attributes.
        """
        """Load vapor stream data from PRO/II database"""
        # -------- VAPOR PHASE CALCULATIONS -------------
        if self.oBulk is None:
            self.VapMwOfPhase = 0
            self.VapDensityAct = 0
            self.VapViscosity = 0
            self.VapEntropy = 0
            self.VaporMolarCp = 0
            self.VapThermalCond = 0
            self.VaporZFmDensity = 0
            self.VapCPCVRatio = 0
            self.VapCritTemp = 0
            self.VapCritPres = 0

        else:
            self.VapMwOfPhase = self.is_valid_value(self.oBulk.GetAttribute("VapMwOfPhase"),0)
            self.VapDensityAct = self.is_valid_value(self.oBulk.GetAttribute("VapDensityAct"),0)
            self.VapViscosity = self.is_valid_value(self.oBulk.GetAttribute("VapViscosity"),0)
            self.VapThermalCond=self.is_valid_value(self.oBulk.GetAttribute("VapThermalCond"),0)
            self.VapEntropy = self.is_valid_value(self.oBulk.GetAttribute("VapEntropy"),0)
            self.VaporMolarCp = self.is_valid_value(self.oStream.GetAttribute("VaporMolarCp"),0)
            self.VaporZFmDensity=self.is_valid_value(self.oStream.GetAttribute("VaporZFmDensity"),0)
            self.VaporZFmKVal=self.is_valid_value(self.oStream.GetAttribute("VaporZFmKVal"),0)
            self.VapCPCVRatio=self.is_valid_value(self.oBulk.GetAttribute("VapCPCVRatio"),0)
            self.VapCritTemp=self.is_valid_value(self.oBulk.GetAttribute("VapCritTemp"),0)
            self.VapCritPres=self.is_valid_value(self.oBulk.GetAttribute("VapCritPres"),0)
            
              
    
        if self.VaporFraction > 0 and self.is_larger_than_zero(self.VapMwOfPhase) and self.is_larger_than_zero(self.VapDensityAct):
    
            self.VaporMolarRate = self.TotalMolarRate * self.VaporFraction
            self.VaporMassRate = self.TotalMolarRate * self.VaporFraction * self.VapMwOfPhase
            self.VaporActVolRate = self.VaporMassRate / self.VapDensityAct
            self.VaporStdSG = self.VaporMolarRate * self.VapMwOfPhase / 28.964
            self.VaporEnthalpy = self.TotalMolarRate * self.VaporFraction * self.VaporMolarEnthalpy
            self.VaporSpecificEnthalpy = self.VaporEnthalpy / self.VapMwOfPhase
            self.VaporEntropy = self.VapEntropy * self.TotalMolarRate * self.VaporFraction
            self.VaporSpecificEntropy = self.VapEntropy / self.VapMwOfPhase
            self.VaporHeatCapacity = self.VaporMolarCp / self.VapMwOfPhase
            self.VaporStdVolRate = self.VaporMolarRate / self.StandardVolume
            self.Vapor_NIST = self.VaporMolarRate * (0 + 273.15) / 101.325
            self.Vapor_ISA = self.VaporMolarRate * self.R_GAS * (15 + 273.15) / 101.325
            self.Vapor_EPAv1 = self.VaporMolarRate * self.R_GAS * (20 + 273.15) / 101.325
            self.Vapor_EPAv2 = self.VaporMolarRate * self.R_GAS * (25 + 273.15) / 101.325
            self.Vapor_IUPAC = self.VaporMolarRate * self.R_GAS * (0 + 273.15) / 100
            self.Vapor_SATP = self.VaporMolarRate * self.R_GAS * (25 + 273.15) / 100
            self.Vapor_SPE_OSHA = self.VaporMolarRate * self.R_GAS * (((60 - 32) / 1.8) + 273.15) / (14.6959487755142 * 101.325 / 14.6959487755142)
            self.Vapor_OPEC = self.VaporMolarRate * self.R_GAS * (((60 - 32) / 1.8) + 273.15) / (14.73 * 101.325 / 14.6959487755142)
        else:
            self.VaporMolarRate = 0
            self.VaporMassRate = 0
            self.VaporActVolRate = 0
            self.VaporStdSG = 0
            self.VaporEnthalpy = 0
            self.VaporSpecificEnthalpy = 0
            self.VaporEntropy = 0
            self.VaporSpecificEntropy = 0
            self.VaporHeatCapacity = 0
            self.VaporStdVolRate = 0
            self.Vapor_NIST = 0
            self.Vapor_ISA = 0
            self.Vapor_EPAv1 = 0
            self.Vapor_EPAv2 = 0
            self.Vapor_IUPAC = 0
            self.Vapor_SATP = 0
            self.Vapor_SPE_OSHA = 0
            self.Vapor_OPEC = 0

    def load_Liquid_Stream_Data(self):
        """
        Load liquid stream data from the PRO/II database and perform various calculations.
        This method retrieves liquid phase attributes from the PRO/II database, validates them,
        and performs calculations to determine various properties and rates related to the liquid stream.
        Attributes Retrieved:
        - LiqMwOfPhase: Molecular weight of the liquid phase
        - LiqDensityAct: Actual density of the liquid phase
        - LiqDensityStd: Standard density of the liquid phase
        - LiqEntropy: Entropy of the liquid phase
        - LiqViscosity: Viscosity of the liquid phase
        - LiqThermalCond: Thermal conductivity of the liquid phase
        - LiqSurfTension: Surface tension of the liquid phase
        - LiqCritTemp: Critical temperature of the liquid phase
        - LiqCritPres: Critical pressure of the liquid phase
        Calculations Performed:
        - WetLiquidMolarRate: Molar rate of the wet liquid
        - LiquidMolarRate: Molar rate of the liquid
        - WaterMolarRate: Molar rate of the water
        - WetLiquidMassRate: Mass rate of the wet liquid
        - WetLiquidActVolRate: Actual volume rate of the wet liquid
        - LiquidStdSG: Standard specific gravity of the liquid
        - LiquidEnthalpy: Enthalpy of the liquid
        - LiquidSpecificEnthalpy: Specific enthalpy of the liquid
        - LiquidEntropy: Entropy of the liquid
        - LiquidSpecificEntropy: Specific entropy of the liquid
        - LiquidHeatCapacity: Heat capacity of the liquid
        - LiquidStdVolRate: Standard volume rate of the liquid
        - LiquidStdAPI: API gravity of the liquid
        If any of the required attributes (WetLiquidFraction, LiqMwOfPhase, LiqDensityAct) are not valid or zero,
        all calculated properties and rates are set to zero.
        """
        """Load liquid stream data from PRO/II database"""
        # -------- LIQUID PHASE CALCULATIONS -------------
        if self.oBulk is None:
            self.LiqMwOfPhase = 0
            self.LiqDensityAct = 0
            self.LiqDensityStd = 0
            self.LiqEntropy = 0
            self.LiqViscosity = 0
            self.LiqThermalCond = 0
            self.LiqSurfTension = 0
            self.LiqCritTemp = 0
            self.LiqCritPres = 0
            self.LiquidZFmDensity = 0
        else:
            self.LiqMwOfPhase = self.is_valid_value(self.oBulk.GetAttribute("LiqMwOfPhase"),0)
            self.LiqDensityAct = self.is_valid_value(self.oBulk.GetAttribute("LiqDensityAct"),0)
            self.LiqDensityStd = self.is_valid_value(self.oBulk.GetAttribute("LiqDensityStd"),0)
            self.LiqEntropy = self.is_valid_value(self.oBulk.GetAttribute("LiqEntropy"),0)
            self.LiqViscosity = self.is_valid_value(self.oBulk.GetAttribute("LiqViscosity"),0)
            self.LiqThermalCond = self.is_valid_value(self.oBulk.GetAttribute("LiqThermalCond"),0)
            self.LiqSurfTension = self.is_valid_value(self.oBulk.GetAttribute("LiqSurfTension"),0)
            self.LiquidZFmDensity = self.is_valid_value(self.oStream.GetAttribute("LiquidZFmDensity"),0)
            self.LiqCritTemp = self.is_valid_value(self.oBulk.GetAttribute("LiqCritTemp"),0)
            self.LiqCritPres = self.is_valid_value(self.oBulk.GetAttribute("LiqCritPres"),0)

       
        if self.is_larger_than_zero(self.WetLiquidFraction) and self.is_larger_than_zero(self.LiqMwOfPhase) and self.is_larger_than_zero(self.LiqDensityAct):
            
            self.WetLiquidMolarRate = self.TotalMolarRate * self.WetLiquidFraction
            self.LiquidMolarRate = self.TotalMolarRate * self.LiquidFraction
            self.WaterMolarRate = self.TotalMolarRate * self.WaterFraction
            # Total Liquid Mass Rate
            self.WetLiquidMassRate = self.TotalMolarRate * self.WetLiquidFraction * self.LiqMwOfPhase
            # Total Liquid Actual Volume Rate
            self.WetLiquidActVolRate = self.WetLiquidMassRate / self.LiqDensityAct
            self.LiquidStdSG = self.LiqDensityStd / self.RHO_WATER
            self.LiquidEnthalpy = self.LiquidMolarRate * self.LiquidMolarEnthalpy + self.WaterMolarRate * self.WaterMolarEnthalpy
            self.LiquidSpecificEnthalpy = self.LiquidEnthalpy / self.WetLiquidMassRate
            self.LiquidEntropy = self.LiqEntropy * self.WetLiquidMolarRate
            self.LiquidSpecificEntropy = self.LiqEntropy / self.LiqMwOfPhase
            self.LiquidHeatCapacity = (self.WaterFraction / self.WetLiquidFraction * self.WaterLiqMolarCp + self.LiquidFraction / self.WetLiquidFraction * self.LiquidMolarCp) / self.LiqMwOfPhase
            self.LiquidStdVolRate = self.WetLiquidMassRate / self.LiqDensityStd
            self.LiquidStdAPI = 141.5 * self.RHO_WATER / self.LiqDensityStd - 131.5
        else:
            self.WetLiquidMolarRate = 0
            self.LiquidMolarRate = 0
            self.WaterMolarRate = 0
            self.WetLiquidMassRate = 0
            self.WetLiquidActVolRate = 0
            self.LiquidStdSG = 0
            self.LiquidEnthalpy = 0
            self.LiquidSpecificEnthalpy = 0
            self.LiquidEntropy = 0
            self.LiquidSpecificEntropy = 0
            self.LiquidHeatCapacity = 0
            self.LiquidStdVolRate = 0
            self.LiquidStdAPI = 0

    def load_Refinery_Stream_Data(self):
        """
        Loads refinery stream data into the instance variables. If the reference object (self.oRef) is None,
        all instance variables are set to "n/a". Otherwise, the instance variables are populated with the 
        corresponding attributes from the reference object, validated using the is_valid_value method.
        Attributes set:
            - BulkSmokePoint
            - BulkCarbonContent
            - BulkHydrogenContent
            - BulkCToHRatio
            - BulkCetaneNumber
            - BulkCetaneIndex
            - BulkFreezePoint
            - BulkCloudPoint
            - BulkPourPoint
            - BulkCFPP
            - BulkFlashPointCCup
            - BulkFlashPointOCup
            - BulkSulfurContent
            - BulkTotalAcidNumber
            - BulkV50Value
            - BulkViscosityIndex
            - BulkVanadiumContent
            - BulkNickelContent
            - BulkTotalNitrogen
            - BulkBasicNitrogen
            - BulkConradsonCResid
            - BulkROctaneNumber
            - BulkMOctaneNumber
            - BulkRefrIndexC20
            - BulkRefrIndexC70
            - BulkRingIndex
        """
        
        if self.oRef is None:
            self.BulkSmokePoint = "n/a"
            self.BulkCarbonContent = "n/a"
            self.BulkHydrogenContent = "n/a"
            self.BulkCToHRatio = "n/a"
            self.BulkCetaneNumber = "n/a"
            self.BulkCetaneIndex = "n/a"
            self.BulkFreezePoint = "n/a"
            self.BulkCloudPoint = "n/a"
            self.BulkPourPoint = "n/a"
            self.BulkCFPP = "n/a"
            self.BulkFlashPointCCup = "n/a"
            self.BulkFlashPointOCup = "n/a"
            self.BulkSulfurContent = "n/a"
            self.BulkTotalAcidNumber = "n/a"
            self.BulkV50Value = "n/a"
            self.BulkViscosityIndex = "n/a"
            self.BulkVanadiumContent = "n/a"
            self.BulkNickelContent = "n/a"
            self.BulkTotalNitrogen = "n/a"
            self.BulkBasicNitrogen = "n/a"
            self.BulkConradsonCResid = "n/a"
            self.BulkROctaneNumber = "n/a"
            self.BulkMOctaneNumber = "n/a"
            self.BulkRefrIndexC20 = "n/a"
            self.BulkRefrIndexC70 = "n/a"
            self.BulkRingIndex = "n/a"
            self.BulkReidVapPresN = "n/a" # RVP (API Naphtha method)
            self.BulkReidVapPresC = "n/a"
            self.BulkReidVapPres3 = "n/a" # RVP (ASTM D323-73 method)
            self.BulkReidVapPres8 = "n/a"
            self.BulkReidVapPres4 = "n/a"
            self.BulkReidVapPres5 = "n/a" # RVP (ASTM D4953-91 method)
            self.BulkReidVapPres6 = "n/a"
            self.BulkTrueVapPres = "n/a"   # True Vapor Pressure

        else:
            self.BulkSmokePoint = self.is_valid_value(self.oRef.GetAttribute("BulkSmokePoint"), 0)
            self.BulkCarbonContent = self.is_valid_value(self.oRef.GetAttribute("BulkCarbonContent"), 0)
            self.BulkHydrogenContent = self.is_valid_value(self.oRef.GetAttribute("BulkHydrogenContent"), 0)
            self.BulkCToHRatio = self.is_valid_value(self.oRef.GetAttribute("BulkCToHRatio"), 0)
            self.BulkCetaneNumber = self.is_valid_value(self.oRef.GetAttribute("BulkCetaneNumber"), 0)
            self.BulkCetaneIndex = self.is_valid_value(self.oRef.GetAttribute("BulkCetaneIndex"), 0)
            self.BulkFreezePoint = self.is_valid_value(self.oRef.GetAttribute("BulkFreezePoint"), 0)
            self.BulkCloudPoint = self.is_valid_value(self.oRef.GetAttribute("BulkCloudPoint"), 0)
            self.BulkPourPoint = self.is_valid_value(self.oRef.GetAttribute("BulkPourPoint"), 0)
            self.BulkCFPP = self.is_valid_value(self.oRef.GetAttribute("BulkCFPP"), 0)
            self.BulkFlashPointCCup = self.is_valid_value(self.oRef.GetAttribute("BulkFlashPointCCup"), 0)
            self.BulkFlashPointOCup = self.is_valid_value(self.oRef.GetAttribute("BulkFlashPointOCup"), 0)
            self.BulkSulfurContent = self.is_valid_value(self.oRef.GetAttribute("BulkSulfurContent"), 0)
            self.BulkTotalAcidNumber = self.is_valid_value(self.oRef.GetAttribute("BulkTotalAcidNumber"), 0)
            self.BulkV50Value = self.is_valid_value(self.oRef.GetAttribute("BulkV50Value"), 0)
            self.BulkViscosityIndex = self.is_valid_value(self.oRef.GetAttribute("BulkViscosityIndex"), 0)
            self.BulkVanadiumContent = self.is_valid_value(self.oRef.GetAttribute("BulkVanadiumContent"), 0)
            self.BulkNickelContent = self.is_valid_value(self.oRef.GetAttribute("BulkNickelContent"), 0)
            self.BulkTotalNitrogen = self.is_valid_value(self.oRef.GetAttribute("BulkTotalNitrogen"), 0)
            self.BulkBasicNitrogen = self.is_valid_value(self.oRef.GetAttribute("BulkBasicNitrogen"), 0)
            self.BulkConradsonCResid = self.is_valid_value(self.oRef.GetAttribute("BulkConradsonCResid"), 0)
            self.BulkROctaneNumber = self.is_valid_value(self.oRef.GetAttribute("BulkROctaneNumber"), 0)
            self.BulkMOctaneNumber = self.is_valid_value(self.oRef.GetAttribute("BulkMOctaneNumber"), 0)
            self.BulkRefrIndexC20 = self.is_valid_value(self.oRef.GetAttribute("BulkRefrIndexC20"), 0)
            self.BulkRefrIndexC70 = self.is_valid_value(self.oRef.GetAttribute("BulkRefrIndexC70"), 0)
            self.BulkRingIndex = self.is_valid_value(self.oRef.GetAttribute("BulkRingIndex"), 0)
            self.BulkReidVapPresN = self.is_valid_value(self.oBulk.GetAttribute("BulkReidVapPresN"), 0) # RVP (API Naphtha method)
            self.BulkReidVapPresC = self.is_valid_value(self.oBulk.GetAttribute("BulkReidVapPresC"), 0) # RVP (API Crude method)
            self.BulkReidVapPres3 = self.is_valid_value(self.oBulk.GetAttribute("BulkReidVapPres3"), 0) # RVP (ASTM D323-73 method)
            self.BulkReidVapPres8 = self.is_valid_value(self.oBulk.GetAttribute("BulkReidVapPres8"), 0) # RVP (ASTM D323-82 method)
            self.BulkReidVapPres4 = self.is_valid_value(self.oBulk.GetAttribute("BulkReidVapPres4"), 0) # RVP (ASTM D323-94 method)
            self.BulkReidVapPres5 = self.is_valid_value(self.oBulk.GetAttribute("BulkReidVapPres5"), 0) # RVP (ASTM D4953-91 method)
            self.BulkReidVapPres6 = self.is_valid_value(self.oBulk.GetAttribute("BulkReidVapPres6"), 0) # RVP (ASTM D5191-91 method)
            self.BulkTrueVapPres = self.is_valid_value(self.oBulk.GetAttribute("BulkTrueVapPres"), 0)   # True Vapor Pressure
        
    def get_stream_data(self) -> tuple:
        """Get all stream properties as a tuple for database insertion.
        
        Args:
            stream: Stream object containing PRO/II stream properties
            
        Returns:
            tuple: All stream properties grouped by category
        """
        return (
            # Basic stream properties
            self.stream_name,
            self.stream_description,
            self.stream_phase,
            self.paris_pfd_stream_name,
            self.paris_pfd_description,
            self.UnitFrom,
            self.UnitTo,
            self.NumReferencingStrms,
            self.ReferenceStreamId,
            self.StreamTypeFlag,
            self.BlendName,
            self.XBlendName,
            self.StreamThermoMethod,
            
            # Total stream properties
            self.Temperature,
            self.Pressure,
            self.TotalMolarRate,
            self.TotalMassRate,
            self.TotalStdLiquidRate,
            self.TotalStdVaporRateNIST,
            self.TotalStdVaporRateISA,
            self.TotalStdVaporRateEPAv1,
            self.TotalStdVaporRateEPAv2,
            self.TotalStdVaporRateIUPAC,
            self.TotalStdVaporRateSATP,
            self.TotalStdVaporRateSPE_OSHA,
            self.TotalStdVaporRateOPEC,
            self.BulkMwOfPhase,
            self.BulkDensityAct,
            self.BulkDensityStd,
            self.TotalSGLiquid,
            self.API_Std_Density,
            self.BulkUOPKvalue,
            self.TotalEnthalpy,
            self.TotalSpecificEnthalpy,
            self.TotalEntropy,
            self.TotalSpecificEntropy,
            self.VaporFraction,
            self.WetLiquidFraction,
            self.SolidFraction,
            self.VaporWeightFraction,
            self.WetWtLiquidFraction,
            self.SolidWeightFraction,
            self.BulkCritTemp,
            self.BulkCritPres,
            self.ReducedTemp,
            self.ReducedPres,
            self.BulkGrossHeatValue,
            self.BulkLowerHeatValue,
            self.KinViscAt50C,
            self.KinViscAt100C,
            self.DewPointFixedPres,
            self.BoilPointFixedPres,
            self.DewPointFixedTemp,
            self.FVP,

            # Vapor phase properties
            self.VaporMolarRate,
            self.VaporMassRate,
            self.VaporActVolRate,
            self.VapMwOfPhase,
            self.VapDensityAct,
            self.VaporStdSG,
            self.VaporEnthalpy,
            self.VaporSpecificEnthalpy,
            self.VaporEntropy,
            self.VaporSpecificEntropy,
            self.VaporHeatCapacity,
            self.VapViscosity,
            self.VapThermalCond,
            self.VaporZFmDensity,
            self.VaporZFmKVal,
            self.VapCPCVRatio,
            self.VapCritTemp,
            self.VapCritPres,
            self.VaporStdVolRate,
            self.Vapor_NIST,
            self.Vapor_ISA,
            self.Vapor_EPAv1,
            self.Vapor_EPAv2,
            self.Vapor_IUPAC,
            self.Vapor_SATP,
            self.Vapor_SPE_OSHA,
            self.Vapor_OPEC,

            # Liquid phase properties
            self.LiquidMolarRate,
            self.WetLiquidMassRate,
            self.WetLiquidActVolRate,
            self.LiqMwOfPhase,
            self.LiquidStdSG,
            self.LiqDensityStd,
            self.LiquidStdAPI,
            self.LiqDensityAct,
            self.LiquidEnthalpy,
            self.LiquidSpecificEnthalpy,
            self.LiquidEntropy,
            self.LiquidSpecificEntropy,
            self.LiquidHeatCapacity,
            self.LiqViscosity,
            self.LiqThermalCond,
            self.LiquidZFmDensity,
            self.LiquidStdVolRate,
            self.LiqSurfTension,
            self.LiqCritTemp,
            self.LiqCritPres
        )

    def get_general_stream_data(self) -> dict:
        """
        Creates and returns a dictionary containing all general stream properties.
        
        Returns:
            dict: Dictionary of general stream properties with property names as keys
        """
        return {
            "Stream Name": self.stream_name,
            "Stream Description": self.stream_description,
            "Stream Phase": self.stream_phase,
            "PARIS PFD Stream Name": self.paris_pfd_stream_name,
            "PARIS PFD Description": self.paris_pfd_description,
            "Unit From": self.UnitFrom,
            "Unit To": self.UnitTo,
            "Number of Referencing Streams": self.NumReferencingStrms,
            "Reference Stream ID": self.ReferenceStreamId,
            "Stream Type Flag": self.StreamTypeFlag,
            "Blend Name": self.BlendName,
            "XBlend Name": self.XBlendName,
            "Stream Thermodynamic Method": self.StreamThermoMethod
        }

    def get_total_stream_properties(self) -> dict:
        """
        Creates and returns a dictionary containing all total stream properties.
        
        Returns:
            dict: Dictionary of total stream properties with property names as keys
        """
        return {
            # Basic properties
            "Temperature": self.Temperature,
            "Pressure": self.Pressure,
            "Total Molar Rate": self.TotalMolarRate,
            "Total Mass Rate": self.TotalMassRate,
            "Total Standard Liquid Rate": self.TotalStdLiquidRate,
            
            # Standard vapor rates
            "Total Standard Vapor Rate (User)": self.TotalStdVaporRateNIST,
            "Total Std. Vapor Rate (NIST)": self.TotalStdVaporRateNIST,
            "Total Std. Vapor Rate (ISA)": self.TotalStdVaporRateISA,
            "Total Std. Vapor Rate (EPA v1)": self.TotalStdVaporRateEPAv1,
            "Total Std. Vapor Rate (EPA v2)": self.TotalStdVaporRateEPAv2,
            "Total Std. Vapor Rate (IUPAC)": self.TotalStdVaporRateIUPAC,
            "Total Std. Vapor Rate (SATP)": self.TotalStdVaporRateSATP,
            "Total Std. Vapor Rate (SPE/OSHA)": self.TotalStdVaporRateSPE_OSHA,
            "Total Std. Vapor Rate (OPEC)": self.TotalStdVaporRateOPEC,
            
            # Physical properties
            "Total Molecular Weight": self.BulkMwOfPhase,
            "Total Actual Density": self.BulkDensityAct,
            "Total Standard Liquid Density": self.BulkDensityStd,
            "Total Standard Liquid Specific Gravity": self.TotalSGLiquid,
            "Total Standard API Gravity": self.API_Std_Density,
            "Total UOP K Value": self.BulkUOPKvalue,
            
            # Thermodynamic properties
            "Total Enthalpy": self.TotalEnthalpy,
            "Total Specific Enthalpy": self.TotalSpecificEnthalpy,
            "Total Entropy": self.TotalEntropy,
            "Total Specific Entropy": self.TotalSpecificEntropy,
            
            # Phase fractions - molar
            "Vapor Molar Fraction": self.VaporFraction,
            "Liquid Molar Fraction": self.WetLiquidFraction,
            "Solid Molar Fraction": self.SolidFraction,
            
            # Phase fractions - weight
            "Vapor Weight Fraction": self.VaporWeightFraction,
            "Liquid Weight Fraction": self.WetWtLiquidFraction,
            "Solid Weight Fraction": self.SolidWeightFraction,
            
            # Critical properties
            "Total Critical Temperature": self.BulkCritTemp,
            "Total Critical Pressure": self.BulkCritPres,
            "Total Reduced Temperature": self.ReducedTemp,
            "Total Reduced Pressure": self.ReducedPres,
            
            # Heating values
            "Gross Heating Value": self.BulkGrossHeatValue,
            "Lower Heating Value": self.BulkLowerHeatValue,
            
            # Viscosity
            "Kinematic Viscosity at 50°C": self.KinViscAt50C,
            "Kinematic Viscosity at 100°C": self.KinViscAt100C,
            
            # Phase change properties
            "Dew Point Temperature @ Stream P": self.DewPointFixedPres,
            "Boiling Point Temperature @ Stream P": self.BoilPointFixedPres,
            "Dew Point Pressure @ Stream T": self.DewPointFixedTemp,
            "Flash Vaporization Pressure": self.FVP
        }
    
    def get_vapor_stream_properties(self) -> dict:
        """
        Creates and returns a dictionary containing all vapor phase properties.
        
        Returns:
            dict: Dictionary of vapor phase properties with property names as keys
        """
        return {
            # Flow rates
            "Vapor Molar Rate": self.VaporMolarRate,
            "Vapor Mass Rate": self.VaporMassRate,
            "Vapor Actual Volume Rate": self.VaporActVolRate,
            
            # Physical properties
            "Vapor Molecular Weight": self.VapMwOfPhase,
            "Vapor Actual Density": self.VapDensityAct,
            "Vapor Standard Specific Gravity": self.VaporStdSG,
            
            # Thermodynamic properties
            "Vapor Total Enthalpy": self.VaporEnthalpy,
            "Vapor Specific Enthalpy": self.VaporSpecificEnthalpy,
            "Vapor Total Entropy": self.VaporEntropy,
            "Vapor Specific Entropy": self.VaporSpecificEntropy,
            "Vapor Heat Capacity": self.VaporHeatCapacity,
            
            # Transport properties
            "Vapor Viscosity": self.VapViscosity,
            "Vapor Thermal Conductivity": self.VapThermalCond,
            
            # EOS properties
            "Vapor Z (from density)": self.VaporZFmDensity,
            "Vapor Z (from K)": self.VaporZFmKVal,
            "Vapor CP/CV Ratio": self.VapCPCVRatio,
            
            # Critical properties
            "Vapor Critical Temperature": self.VapCritTemp,
            "Vapor Critical Pressure": self.VapCritPres,
            
            # Standard volumetric flow rates
            "Vapor Std. Vol. Rate (User)": self.VaporStdVolRate,
            "Vapor Std. Vol. Rate (NIST)": self.Vapor_NIST,
            "Vapor Std. Vol. Rate (ISA)": self.Vapor_ISA,
            "Vapor Std. Vol. Rate (EPA v1)": self.Vapor_EPAv1,
            "Vapor Std. Vol. Rate (EPA v2)": self.Vapor_EPAv2,
            "Vapor Std. Vol. Rate (IUPAC)": self.Vapor_IUPAC,
            "Vapor Std. Vol. Rate (SATP)": self.Vapor_SATP,
            "Vapor Std. Vol. Rate (SPE/OSHA)": self.Vapor_SPE_OSHA,
            "Vapor Std. Vol. Rate (OPEC)": self.Vapor_OPEC
        }

    def get_liquid_stream_properties(self) -> dict:
        """
        Creates and returns a dictionary containing all liquid phase properties.
        
        Returns:
            dict: Dictionary of liquid phase properties with property names as keys
        """
        return {
            # Flow rates
            "Liquid Molar Rate": self.LiquidMolarRate,
            "Liquid Mass Rate": self.WetLiquidMassRate,
            "Liquid Actual Volume Rate": self.WetLiquidActVolRate,
            
            # Physical properties
            "Liquid Molecular Weight": self.LiqMwOfPhase,
            "Liquid Standard Specific Gravity": self.LiquidStdSG,
            "Liquid Standard Density": self.LiqDensityStd,
            "Liquid Standard API": self.LiquidStdAPI,
            "Liquid Actual Density": self.LiqDensityAct,
            
            # Thermodynamic properties
            "Liquid Total Enthalpy": self.LiquidEnthalpy,
            "Liquid Specific Enthalpy": self.LiquidSpecificEnthalpy,
            "Liquid Total Entropy": self.LiquidEntropy,
            "Liquid Specific Entropy": self.LiquidSpecificEntropy,
            "Liquid Heat Capacity": self.LiquidHeatCapacity,
            
            # Transport properties
            "Liquid Viscosity": self.LiqViscosity,
            "Liquid Thermal Conductivity": self.LiqThermalCond,
            
            # Other properties
            "Liquid Z (from density)": self.LiquidZFmDensity,
            "Liquid Standard Volume Rate": self.LiquidStdVolRate,
            "Liquid Surface Tension": self.LiqSurfTension,
            "Liquid Critical Temperature": self.LiqCritTemp,
            "Liquid Critical Pressure": self.LiqCritPres
        }
    
    def get_refinery_stream_properties(self) -> dict:
        """
        Creates and returns a dictionary containing all refinery stream properties.
        
        Returns:
            dict: Dictionary of refinery stream properties with property names as keys
        """
        return {
            # Smoke point and octane properties
            "Smoke Point": self.BulkSmokePoint,
            "Research Octane Number": self.BulkROctaneNumber,
            "Motor Octane Number": self.BulkMOctaneNumber,
            
            # Elemental composition
            "Carbon Content": self.BulkCarbonContent,
            "Hydrogen Content": self.BulkHydrogenContent,
            "Carbon to Hydrogen Ratio": self.BulkCToHRatio,
            "Sulfur Content": self.BulkSulfurContent,
            "Total Nitrogen": self.BulkTotalNitrogen,
            "Basic Nitrogen": self.BulkBasicNitrogen,
            
            # Diesel quality properties
            "Cetane Number": self.BulkCetaneNumber,
            "Cetane Index": self.BulkCetaneIndex,
            
            # Low temperature properties
            "Freeze Point": self.BulkFreezePoint,
            "Cloud Point": self.BulkCloudPoint,
            "Pour Point": self.BulkPourPoint,
            "Cold Filter Plugging Point": self.BulkCFPP,
            
            # Safety and quality properties
            "Flash Point (Closed Cup)": self.BulkFlashPointCCup,
            "Flash Point (Open Cup)": self.BulkFlashPointOCup,
            "Total Acid Number": self.BulkTotalAcidNumber,
            
            # Viscosity properties
            "V50 Value": self.BulkV50Value,
            "Viscosity Index": self.BulkViscosityIndex,
            
            # Metal content
            "Vanadium Content": self.BulkVanadiumContent,
            "Nickel Content": self.BulkNickelContent,
            
            # Residue properties
            "Conradson Carbon Residue": self.BulkConradsonCResid,
            
            # Refractive properties
            "Refractive Index at 20°C": self.BulkRefrIndexC20,
            "Refractive Index at 70°C": self.BulkRefrIndexC70,
            "Ring Index": self.BulkRingIndex,

             # Reid Vapor Pressure properties
            "RVP (API Naphtha method)": self.BulkReidVapPresN,
            "RVP (API Crude method)": self.BulkReidVapPresC,
            "RVP (ASTM D323-73 method)": self.BulkReidVapPres3,
            "RVP (ASTM D323-82 method)": self.BulkReidVapPres8,
            "RVP (ASTM D323-94 method)": self.BulkReidVapPres4,
            "RVP (ASTM D4953-91 method)": self.BulkReidVapPres5,
            "RVP (ASTM D5191-91 method)": self.BulkReidVapPres6,
            "True Vapor Pressure": self.BulkTrueVapPres,
            
            # SGS correlation properties
            "Pour Point Temperature (SGS) for SR GO": self.sgs_srgo_pp,
            "Cloud Point Temperature (SGS) for SR GO": self.sgs_srgo_cp,
            "Pour Point Temperature (SGS) for Hydrocracked GO": self.sgs_hckgo_pp,
            "Cloud Point Temperature (SGS) for Hydrocracked GO": self.sgs_hckgo_cp,
        }
    
    def load_cloud_pour_point(self) -> dict:
        """
        Calculates cloud and pour points using SGS correlations based on TBP 90% point.
        
        The method uses two correlations:
        1. SGS SRGO (Straight Run Gas Oil) correlation
        2. SGS HCKGO (Hydrocracked Gas Oil) correlation
        
        Both correlations estimate cloud point and pour point based on the TBP 90% point.
        
        Returns:
            dict: Dictionary containing calculated cloud and pour points
        """
        # Get the TBP 90% point from TBP curves
        tbp_90_wt = self.TBP_760Wt.get("90%", "n/a")
        
        # Calculate pour and cloud points using SGS correlations
        self.sgs_srgo_pp = self.SGS_SRGO(tbp_90_wt, "Pour Point")
        self.sgs_srgo_cp = self.SGS_SRGO(tbp_90_wt, "Cloud Point")
        self.sgs_hckgo_pp = self.SGS_HCKGO(tbp_90_wt, "Pour Point")
        self.sgs_hckgo_cp = self.SGS_HCKGO(tbp_90_wt, "Cloud Point")
        
        # Return dictionary with calculated values
        return {
            "SGS SRGO Pour Point": self.sgs_srgo_pp,
            "SGS SRGO Cloud Point": self.sgs_srgo_cp,
            "SGS HCKGO Pour Point": self.sgs_hckgo_pp,
            "SGS HCKGO Cloud Point": self.sgs_hckgo_cp
        }
    
    def stream_dictionary(self) -> dict:
        """
        Creates and returns a dictionary containing all stream properties.
        
        Returns:
            dict: Dictionary of stream properties with property names as keys
        """
        return {
            "General Data":self.get_general_stream_data(),
            "Total Stream Properties":self.get_total_stream_properties(),
            "Vapor Properties":self.get_vapor_stream_properties(),
            "Liquid Properties":self.get_liquid_stream_properties(),
            "Refinery Properties":self.get_refinery_stream_properties(),
            "Other Properties":self.get_other_properties(),
            "Distillation curves":self.Distillation_Curve
        }       
   
    def SGS_HCKGO(self, TBP_90, Type_CFP="Pour Point"):
        """
        Calculate the Cold Filter Plugging Point (CFPP) or Cloud Point for a Hydrocracked Gas Oil
        using the SGS correlation based on the given TBP_90 value.

        Parameters:
        TBP_90 (float): The True Boiling Point at 90% recovery, in Kelvin.
        Type_CFP (str): The type of CFP to calculate. Options are "Pour Point" or "Cloud Point".
                        Defaults to "Pour Point".

        Returns:
        float or str: The calculated CFP in Kelvin. If the result is below 0 or the inputs
                      are invalid, return 'n/a'.
        """
        if isinstance(TBP_90, numbers.Number) and Type_CFP == "Pour Point":
            CFP = (0.5022 * (TBP_90-273.15) - 187.99) + 273.15  
            if CFP < 0:
                CFP = 'n/a'
            return CFP
        elif isinstance(TBP_90, numbers.Number) and Type_CFP == "Cloud Point":
            CFP = (0.5022 * (TBP_90-273.15) - 187.99 - 5) + 273.15
            if CFP < 0:
                CFP = 'n/a'  
            return CFP
    
    def load_decant_properties(self):
        """
        Calculate decant properties for the stream.
        Ensure all required variables are defined and handle undefined variables gracefully.
        """
        # --------DECANT PROPERTIES CALCULATIONS    ----------
        if self.oDec is None:
            self.HCTotMoleRate = 0
            self.HCTotMwOfPhase = 0
            self.HCVapMoleRate = 0
            self.HCVapMwOfPhase = 0
            self.HCLiqMoleRate = 0
            self.HCLiqMwOfPhase = 0
            self.HCLiqDensityStd = 0
            self.DecWatMoleRate = 0
            self.DecWatMoleFracOfTot = 0
            return
      
        self.HCTotMoleRate=self.is_valid_value(self.oDec.GetAttribute("HCTotMoleRate"),0)
        self.HCTotMwOfPhase=self.is_valid_value(self.oDec.GetAttribute("HCTotMwOfPhase"),0)
        self.HCVapMoleRate=self.is_valid_value(self.oDec.GetAttribute("HCVapMoleRate"),0)
        self.HCVapMwOfPhase=self.is_valid_value(self.oDec.GetAttribute("HCVapMwOfPhase"),0)
        self.HCLiqMoleRate=self.is_valid_value(self.oDec.GetAttribute("HCLiqMoleRate"),0)
        self.HCLiqMwOfPhase=self.is_valid_value(self.oDec.GetAttribute("HCLiqMwOfPhase"),0)
        self.HCLiqDensityStd=self.is_valid_value(self.oDec.GetAttribute("HCLiqDensityStd"),0)
        self.DecWatMoleRate=self.is_valid_value(self.oDec.GetAttribute("DecWatMoleRate"),0)
        self.DecWatMoleFracOfTot=self.is_valid_value(self.oDec.GetAttribute("DecWatMoleFracOfTot"),0)
            
    def _is_empty_stream(self) -> bool:
        """Return True when the stream carries no material.

        A zero (or non-numeric) total mass rate means PRO/II has no flow on this
        stream, so derived rates and percentages carry no useful information.
        """
        total = getattr(self, "TotalMassRate", None)
        if not isinstance(total, numbers.Number):
            return True
        return total <= 0

    def _zero_other_properties(self) -> None:
        """Set every derived "other properties" value to zero for an empty stream."""
        for name in (
            "HCTotMassRate",
            "HCVapMassRate",
            "HCLiqMassRate",
            "HCLiqStdVolRate",
            "DecWatMoleRate",
            "DecWatMoleFracOfTot",
            "DecWatMolePercOfTot",
            "DecWatMassRate",
            "DecWatStdVolRate",
            "DecWatMassPercOfTot",
            "DecWatLVPercOfTot",
            "Water_in_LHCP_MoleRate",
            "Water_in_LHCP_MassRate",
            "Water_in_LHCP_StdVolRate",
            "DisWaterMoleRate",
            "DisWaterMassRate",
            "DisWaterStdVolRate",
            "DisWaterPercMol",
            "DisWaterPercMass",
            "DisWaterPercVol",
        ):
            setattr(self, name, 0)

    def load_other_properties(self):
        """
        Calculate other properties for the stream.
        Ensure all required variables are defined and handle undefined variables gracefully.
        HCTotMoleRate = getattr(self, 'HCTotMoleRate', 0)
        HCTotMwOfPhase = getattr(self, 'HCTotMwOfPhase', 0)
        if isinstance(HCTotMoleRate, numbers.Number) and isinstance(HCTotMwOfPhase, numbers.Number):
        """
        # --------OTHER PROPERTIES CALCULATIONS    ----------  

        # An empty stream (zero total mass rate) carries no material, so every
        # derived rate and percentage below is meaningless. Zero them and stop.
        if self._is_empty_stream():
            self._zero_other_properties()
            return

        if isinstance(self.HCTotMoleRate,numbers.Number) and isinstance(self.HCTotMwOfPhase,numbers.Number):  
            if self.HCTotMoleRate>0 and self.HCTotMwOfPhase>0:
                #---- DRY STREAM MOLAR AND MASS RATE, MW
                self.HCTotMassRate = self.HCTotMoleRate*self.HCTotMwOfPhase 
            else:
              self.HCTotMwOfPhase=0
              self.HCTotMassRate =0

        if self.stream_phase == "Vapor" or self.stream_phase == "Mixed":
                  
           if isinstance(self.HCVapMoleRate,numbers.Number) and isinstance(self.HCVapMwOfPhase,numbers.Number) :
           #---- DRY VAPOR STREAM MOLAR AND MASS RATE, MW   
              self.HCVapMassRate = self.HCVapMoleRate*self.HCVapMwOfPhase 
           else:
              self.HCVapMwOfPhase = 0
              self.HCVapMassRate  = 0
                      
        if self.stream_phase =="Liquid" or self.stream_phase == "Mixed":
           # DRY LIQUID STREAM MOLAR AND MASS RATE, MW, STD LIQ. DENSITY AND STD. LIQ. RATE
             if self.HCLiqMoleRate != 0: 
                self.HCLiqMassRate = self.HCLiqMoleRate*self.HCLiqMwOfPhase
                self.HCLiqStdVolRate = self.safe_div(self.HCTotMassRate, self.HCLiqDensityStd)
             else:
                 self.HCLiqMassRate   = 0
                 self.HCLiqStdVolRate = 0
                 self.HCLiqDensityStd = 0
                 self.HCLiqMwOfPhase  = 0
        

        if self.stream_phase == "Mixed":
           # A zero total mass rate means the stream is empty: it carries no
           # material, so every decant rate and percentage is meaningless.
           if isinstance(self.TotalMassRate, numbers.Number) and self.TotalMassRate > 0:
            # FREE WATER (DECANT) MOLAR, MASS AND LV RATES. MOLAR, MASS AND LV PCT   
                self.DecWatMassRate = self.DecWatMoleRate*self.MW_WATER
                self.DecWatStdVolRate = self.DecWatMassRate/self.RHO_WATER
                self.DecWatMolePercOfTot = self.DecWatMoleFracOfTot*100
                self.DecWatMassPercOfTot = self.safe_div(self.DecWatMassRate, self.TotalMassRate) * 100
                self.DecWatLVPercOfTot = self.safe_div(self.DecWatStdVolRate, self.TotalStdLiquidRate) * 100

           else:
                self.DecWatMoleRate = 0
                self.DecWatMoleFracOfTot = 0
                self.DecWatMolePercOfTot = 0
                self.DecWatMassRate = 0
                self.DecWatStdVolRate = 0
                self.DecWatMassPercOfTot = 0
                self.DecWatLVPercOfTot = 0

              
        if self.stream_phase == "Liquid":
        # FREE WATER (DECANT) MOLAR, MASS AND LV RATES. MOLAR, MASS AND LV PCT    
           self.DecWatMoleRate = 0
           self.DecWatMoleFracOfTot = 0
           self.DecWatMolePercOfTot = 0
           self.DecWatMassRate = 0
           self.DecWatStdVolRate = 0
           self.DecWatMassPercOfTot = 0
           self.DecWatLVPercOfTot = 0
           self.HCVapMwOfPhase = 0
           self.HCVapMassRate = 0
           self.HCVapMassRate = 0
           self.HCVapMoleRate = 0

        if self.stream_phase == "Water":
           
           self.DecWatMoleRate = self.TotalMolarRate
           self.DecWatMassRate = self.TotalMassRate
           self.DecWatStdVolRate = self.TotalStdLiquidRate
           self.DecWatMolePercOfTot = 100
           self.DecWatMassPercOfTot = 100
           self.DecWatLVPercOfTot = 100
           self.Water_in_LHCP_MassRate = 0
           self.Water_in_LHCP_MoleRate = 0
           self.Water_in_LHCP_StdVolRate = 0
           self.DisWaterMassRate = 0
           self.DisWaterMoleRate = 0
           self.DisWaterPercMass = 0
           self.DisWaterPercMol = 0
           self.DisWaterPercVol = 0

    # CALC DISSOLVED WATER: DISSOLVED = TOTAL FOR LIQUID, DISSOLVED = 0 FOR WATER
        if self.stream_phase in ("Liquid", "Mixed") and self.HCLiqMoleRate != 0 and (self.WetLiquidMolarRate - self.HCLiqMoleRate) > 0:
        
             if (self.WetLiquidMolarRate - self.HCLiqMoleRate) > 0:
                self.Water_in_LHCP_MoleRate = self.WetLiquidMolarRate - self.HCLiqMoleRate             
                self.Water_in_LHCP_MassRate = (self.WetLiquidMolarRate - self.HCLiqMoleRate) * self.MW_WATER
                self.Water_in_LHCP_StdVolRate = (self.WetLiquidMolarRate - self.HCLiqMoleRate) * self.MW_WATER / self.RHO_WATER
             else:
                  self.Water_in_LHCP_MoleRate = 0
                  self.Water_in_LHCP_MassRate = 0
                  self.Water_in_LHCP_StdVolRate = 0
             self.DisWaterMoleRate = self.Water_in_LHCP_MoleRate - self.DecWatMoleRate
             self.DisWaterMassRate = self.DisWaterMoleRate * self.MW_WATER
             self.DisWaterStdVolRate = self.DisWaterMassRate / self.RHO_WATER
             self.DisWaterPercMol = self.safe_div(
                 self.DisWaterMoleRate, self.DisWaterMoleRate + self.HCLiqMoleRate
             ) * 100
             self.DisWaterPercMass = self.safe_div(
                 self.DisWaterMassRate, self.DisWaterMassRate + self.HCLiqMassRate
             ) * 100
             self.DisWaterPercVol = self.safe_div(
                 self.DisWaterStdVolRate, self.DisWaterStdVolRate + self.HCLiqStdVolRate
             ) * 100
        else:
            self.Water_in_LHCP_MoleRate = 0
            self.Water_in_LHCP_MassRate = 0
            self.Water_in_LHCP_StdVolRate = 0
            self.DisWaterMoleRate = 0
            self.DisWaterMassRate = 0
            self.DisWaterStdVolRate = 0
            self.DisWaterPercMol = 0
            self.DisWaterPercMass = 0
            self.DisWaterPercVol = 0
        
        if self.oBulk is None:
            self.LiqPH = 0
            self.LiqIonicStrength = 0
        else:
            self.LiqPH = self.is_valid_value(self.oBulk.GetAttribute("LiqPH"),0)
            self.LiqIonicStrength = self.is_valid_value(self.oBulk.GetAttribute("LiqIonicStrength"),0)

    def get_other_properties(self) -> dict:
        """
        Creates and returns a dictionary containing all other properties calculated
        in the other_properties method.
        
        Returns:
            dict: Dictionary of other properties with property names as keys
        """
        return {
            # Hydrocarbon total properties
            "HCTotMoleRate": self.HCTotMoleRate,
            "HCTotMwOfPhase": self.HCTotMwOfPhase,
            "HCTotMassRate": getattr(self, 'HCTotMassRate', 0),
            
            # Hydrocarbon vapor properties
            "HCVapMoleRate": self.HCVapMoleRate,
            "HCVapMwOfPhase": self.HCVapMwOfPhase,
            "HCVapMassRate": getattr(self, 'HCVapMassRate', 0),
            
            # Hydrocarbon liquid properties
            "HCLiqMoleRate": self.HCLiqMoleRate,
            "HCLiqMwOfPhase": self.HCLiqMwOfPhase,
            "HCLiqMassRate": getattr(self, 'HCLiqMassRate', 0),
            "HCLiqDensityStd": self.HCLiqDensityStd,
            "HCLiqStdVolRate": getattr(self, 'HCLiqStdVolRate', 0),
            
            # Decant water properties
            "DecWatMoleRate": self.DecWatMoleRate,
            "DecWatMoleFracOfTot": self.DecWatMoleFracOfTot,
            "DecWatMassRate": getattr(self, 'DecWatMassRate', 0),
            "DecWatStdVolRate": getattr(self, 'DecWatStdVolRate', 0),
            "DecWatMolePercOfTot": getattr(self, 'DecWatMolePercOfTot', 0),
            "DecWatMassPercOfTot": getattr(self, 'DecWatMassPercOfTot', 0),
            "DecWatLVPercOfTot": getattr(self, 'DecWatLVPercOfTot', 0),
            
            # Water in liquid hydrocarbon phase
            "Water_in_LHCP_MoleRate": getattr(self, 'Water_in_LHCP_MoleRate', 0),
            "Water_in_LHCP_MassRate": getattr(self, 'Water_in_LHCP_MassRate', 0),
            "Water_in_LHCP_StdVolRate": getattr(self, 'Water_in_LHCP_StdVolRate', 0),
            
            # Dissolved water properties
            "DisWaterMoleRate": getattr(self, 'DisWaterMoleRate', 0),
            "DisWaterMassRate": getattr(self, 'DisWaterMassRate', 0),
            "DisWaterStdVolRate": getattr(self, 'DisWaterStdVolRate', 0),
            "DisWaterPercMol": getattr(self, 'DisWaterPercMol', 0),
            "DisWaterPercMass": getattr(self, 'DisWaterPercMass', 0),
            "DisWaterPercVol": getattr(self, 'DisWaterPercVol', 0),
            
            # Liquid properties from bulk
            "LiqPH": getattr(self, 'LiqPH', 0),
            "LiqIonicStrength": getattr(self, 'LiqIonicStrength', 0)
        }

# HELPER FUNCTIONS
    def SGS_SRGO(self, TBP_90, Type_CFP="Pour Point"):
        """
        Calculate the Cold Filter Plugging Point (CFPP) or Cloud Point for a given TBP_90 value.

        Parameters:
        TBP_90 (float): The True Boiling Point at 90% recovery, in Kelvin.
        Type_CFP (str): The type of CFP to calculate. Options are "Pour Point" or "Cloud Point".
                        Defaults to "Pour Point".

        Returns:
        float or str: The calculated CFP in Kelvin. If the result is below 0 or the inputs
                      are invalid, return 'n/a'.
        """
        if isinstance(TBP_90, numbers.Number) and Type_CFP == "Pour Point":
            CFP = (0.42 * (TBP_90 - 273.15) - 156.8) + 273.15
            if CFP < 0:
                CFP = 'n/a'
            return CFP
        elif isinstance(TBP_90, numbers.Number) and Type_CFP == "Cloud Point":
            CFP = (0.42 * (TBP_90 - 273.15) - 156.8 - 5) + 273.15
            if CFP < 0:
                CFP = 'n/a'
            return CFP
        else:
            return 'n/a' 

    

    @staticmethod
    def is_larger_than_zero(var):
        """
        A way to handle variables that could be float, int or str
    
        """
        if var is None:
            return False
        if isinstance(var, numbers.Number):
            num = float(var)
            return num > 0
        else:
            return False

    @staticmethod
    def safe_div(numerator: Any, denominator: Any, default: Any = 0) -> Any:
        """Divide two values, returning ``default`` when the result is undefined.

        PRO/II streams frequently report zero for phase rates, densities and
        standard volumes on streams where that phase is absent. Dividing by
        those zeros raised ``ZeroDivisionError`` and aborted the whole
        "other properties" stage for the stream.
        """
        if not isinstance(numerator, numbers.Number) or not isinstance(denominator, numbers.Number):
            return default
        if denominator == 0:
            return default
        try:
            result = numerator / denominator
        except (ZeroDivisionError, OverflowError, TypeError, ValueError):
            return default
        if isinstance(result, numbers.Number) and (np.isnan(result) or np.isinf(result)):
            return default
        return result

    @staticmethod
    def is_valid_value(value: Any, default: Any = "n/a") -> Any:
        """
        Validates PRO/II attribute values and handles empty/None cases.
        
        Args:
            value: Value to validate from PRO/II GetAttribute
            default: Default value to return if invalid (default: "n/a")
        
        Returns:
            Original value if valid, default value otherwise
        """
        if value is None:
            return default
        if isinstance(value, str) and value.strip() == "":
            return default
        if isinstance(value, numbers.Number) and (np.isnan(value) or np.isinf(value)):
            return default
        return value
    
    
    @staticmethod
    def StreamTypeIs(NumInt: int) -> str:
        """
        Convert stream type flag to descriptive string.
        
        Args:
            NumInt: Integer flag representing stream type
            
        Returns:
            String description of stream type
        """
        return Stream.STREAM_TYPES.get(NumInt, 'n/a')
    
    @staticmethod
    def remove_extra_spaces(text: str) -> str:
        """
        Remove multiple consecutive spaces from a text string.

        Args:
            text (str): The input string containing possibly multiple spaces.

        Returns:
            str: The cleaned string with multiple spaces reduced to single spaces.

        Examples:
            >>> Stream.remove_extra_spaces("Hello    World")
            'Hello World'
            >>> Stream.remove_extra_spaces("Multiple   Spaces    Here")
            'Multiple Spaces Here'
        """
        cleaned_text = re.sub(' +', ' ', text)
        return cleaned_text
    
    @staticmethod
    def calculate_phase(
        vapor_fraction: float,
        liquid_fraction: float, 
        water_fraction: float,
        solid_fraction: float
    ) -> str:
        """
        Determines the phase of a stream based on its component fractions.

        Args:
            vapor_fraction (float): Fraction of vapor phase
            liquid_fraction (float): Fraction of liquid phase
            water_fraction (float): Fraction of water phase
            solid_fraction (float): Fraction of solid phase

        Returns:
            str: Phase description ("Solid", "Vapor", "Liquid", "Water", or "Mixed")

        Raises:
            ValueError: If any fraction is negative or greater than 1
        """
        # Validate inputs
        fractions = [vapor_fraction, liquid_fraction, water_fraction, solid_fraction]
        if any(not 0 <= f <= 1 for f in fractions):
            raise ValueError("All fractions must be between 0 and 1")

        # Check phases in priority order
        if solid_fraction == 1:
            return "Solid"
        if vapor_fraction >= 1:
            return "Vapor"
        if liquid_fraction >= 1:
            return "Liquid"
        if water_fraction >= 1:
            return "Water"
        
        return "Mixed"
   

class StandardAttributes:
    """
    Class to manage standard work dimensions and thermodynamic settings from PRO/II.
    """
    
    def __init__(self, P2DB: Any):
        """
        Initialize StandardAttributes with PRO/II database connection.
        
        Args:
            P2DB: PRO/II database connection object
        """
        self.P2DB = P2DB
        self.load_attributes()
        
    def load_attributes(self) -> None:
        """Load standard attributes from PRO/II database."""
        try:
            work_dim = self.P2DB.ActivateObject("WorkDim", "Work")
            thermo_glob = self.P2DB.ActivateObject("ThermoGlob", "THERMOGLOB")
            
            self._std_volume = work_dim.GetAttribute("StdVolume")
            self._std_temperature = work_dim.GetAttribute("StdTemperature")
            self._std_pressure = work_dim.GetAttribute("StdPressure")
            self._std_gauge_pressure = work_dim.GetAttribute("StdGaugePressure")
            self._default_method = thermo_glob.GetAttribute("DfltMethCal")
            
        except Exception as e:
            print(f"Error loading standard attributes: {str(e)}")
            self._reset_defaults()
            
    def _reset_defaults(self) -> None:
        """Reset attributes to default values if loading fails."""
        self._std_volume = 22.41399214 # m3/kgmol
        self._std_temperature = 273.15 # K
        self._std_pressure = 101.325 # kPa
        self._std_gauge_pressure = 101.325 # kPa
        self._default_method = ""
        
    @property
    def volume(self) -> float:
        """Standard volume from WorkDim."""
        return self._std_volume
        
    @property
    def temperature(self) -> float:
        """Standard temperature from WorkDim."""
        return self._std_temperature
        
    @property
    def pressure(self) -> float:
        """Standard pressure from WorkDim."""
        return self._std_pressure
        
    @property
    def gauge_pressure(self) -> float:
        """Standard gauge pressure from WorkDim."""
        return self._std_gauge_pressure
        
    @property
    def default_thermo_method(self) -> str:
        """Default thermodynamic calculation method."""
        return self._default_method            

@dataclass(frozen=True)
class PhysicalConstants:
    """Physical constants used in calculations"""
    
    # Universal gas constant (J/(mol·K))
    R_GAS: Final[float] = 8.31446261815324
    
    # Density of water at standard conditions (kg/m³)
    RHO_WATER: Final[float] = 999.014
    
    # Molecular weights (g/mol)
    MW_HYDROGEN: Final[float] = 2.01588010787964
    MW_H2S: Final[float] = 34.0818786621094
    MW_AMMONIA: Final[float] = 17.0305595397949
    MW_WATER: Final[float] = 18.0152797698975        

def export_to_excel(stream_data: dict, filename: str = "stream_data.xlsx") -> None:
    """
    Exports stream data dictionary to an Excel file with formatted sections.
    
    Args:
        stream_data (dict): Dictionary containing stream properties organized by sections
        filename (str, optional): Output Excel filename. Defaults to "stream_data.xlsx"
    
    Returns:
        None
    """
    
    try:
        workbook = Workbook()
        # Remove default sheet
        workbook.remove(workbook.active)
        # Create main worksheet
        worksheet = workbook.create_sheet("Stream Data")

        # Define sections to export in order
        sections = [
            'General Data',
            'Total Stream Properties', 
            'Vapor Properties',
            'Liquid Properties',
            'Refinery Properties',
            'Other Properties',
            'Distillation curves'
        ]

        row = 1
        # Write each section
        for section in sections:
            # Add section header
            worksheet.cell(row=row, column=1, value=section)
            worksheet.cell(row=row, column=1).style = 'Headline 1'
            row += 1

            if section != 'Distillation curves':
                # Write regular section data
                for key, value in stream_data[section].items():
                    worksheet.cell(row=row, column=1, value=key)
                    worksheet.cell(row=row, column=1).style = 'Output'
                    worksheet.cell(row=row, column=3, value=str(value))
                    worksheet.cell(row=row, column=3).style = 'Note'
                    row += 1
            else:
                # Handle distillation curves section specially
                for curve_type, curve_data in stream_data[section].items():
                    worksheet.cell(row=row, column=1, value=curve_type)
                    worksheet.cell(row=row, column=1).style = 'Headline 2'
                    row += 1
                    
                    for point, value in curve_data.items():
                        txt = f"{curve_type}-{point}"
                        worksheet.cell(row=row, column=1, value=txt)
                        worksheet.cell(row=row, column=1).style = 'Output'
                        worksheet.cell(row=row, column=3, value=str(value))
                        worksheet.cell(row=row, column=3).style = 'Note'
                        row += 1
                    row += 1
            
            # Add space between sections
            row += 1

        # Format worksheet
        worksheet.column_dimensions['A'].width = 50
        worksheet.column_dimensions['C'].width = 30

        workbook.save(filename)
        print(f"Stream data exported to {filename}")

    except Exception as e:
        print(f"Error exporting stream data to Excel: {str(e)}")

# for testing 
if __name__ == "__main__":
    # Initialize P2DB connection
    file_path = r"C:\Program Files\SIMSCI\PROII102\User\Applib\A3G_HDS_Reactor_section.prz"
    try:
        P2DB, P2SRV = instantiate_P2DB(file_path)
        print("Successfully connected to P2DB")
    except ConnectionError as e:
        print(e)
        exit(1)

    # Create Streams and StreamsComposition objects
    streams = Stream(P2DB=P2DB,stream_name="1" )
    export_to_excel(streams.Stream_Data,filename="stream_data.xlsx")
    """json_stream = json.dumps(streams.Stream_Data, indent=4,ensure_ascii=False)
    print(json_stream)
    #print(streams.General_Stream_Data) """

