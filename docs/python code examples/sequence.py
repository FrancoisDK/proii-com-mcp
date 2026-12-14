import pandas as pd
from typing import Any
import win32com.client as win32
from P2com import instantiate_P2DB

class Sequence:
    def __init__(self):
        self.sequence_data = pd.DataFrame(columns=["SEQ", "UNIT ID", "UNIT TYPE", "SEQ2", "UNIT ID2", "UNIT ID3"])
        self.method = ""
        self.loops = pd.DataFrame(columns=["ID", "FIRST UNIT", "LAST UNIT"])
        self.excluded_units = pd.DataFrame(columns=["ID", "UNIT ID"])

    def seq_user(self, num_in: int) -> str:
        seq_dict = {
            1: "PROCESS",
            2: "User supplied",
            3: "XSEQ",
            4: "As Entered",
            5: "SimSci",
            6: "Graph"
        }
        return seq_dict.get(num_in, "Unknown")

    def equip_seq(self, num_in: int) -> str:
        equip_dict = {
            10001: "FLASH",
            10002: "MIXER",
            10003: "SPLITTER",
            10004: "VALVE",
            10005: "COMPRESSOR",
            10006: "EXPANDER",
            10007: "PUMP",
            10008: "GEN REACTOR",
            10009: "GIBBS REACTOR",
            10010: "CSTR REACTOR",
            10012: "PIPE",
            10013: "ROT DRUM FILTER",
            10014: "CENTRIFUGE",
            10015: "SOLIDS DRYER",
            10016: "CRYSTALIZER",
            10017: "DISSOLVER",
            10018: "DEPRESSURE UNIT",
            10021: "MELTER FREEZER",
            10024: "CONV REACTOR",
            10025: "EQUI REACTOR",
            10027: "UPSTREAM",
            10028: "AMSIM",
            10030: "SOLIDS REMOVAL",
            10031: "CHEMAPP",
            10032: "SCOMBREACTOR",
            20001: "SIMPLE HX",
            20002: "LNG HX",
            20003: "RIGOROUS HX",
            20004: "PF REACTOR",
            20005: "CNTRCRNT DECANTER",
            99999: "MBALANCE",
            110001: "SCDISTILLATION",
            120001: "COLUMN",
            120002: "SIDESTRIPPER",
            210001: "CONTROLLER",
            210002: "MVC",
            210003: "OPTIMIZER",
            220001: "STRCALCULATOR",
            220002: "CALCULATOR",
            310001: "HCURVE",
            310002: "PHASE ENVELOPE",
            310006: "LUMPING",
            410000: "USER ADDED",
            410001: "POLYMER REACTOR",
            420001: "AIR COOLER or UAUOP",
            510000: "BATCH DISTILLATION",
            510001: "BATCH REACTOR",
            510002: "BATCH FRAC",
            691070: "OLE",
            910002: "MSHEX"
        }
        return equip_dict.get(num_in, "Unknown")

    def process_sequence(self, P2DB):
        self.sequence_data = pd.concat([self.sequence_data, pd.DataFrame([{'SEQ': 'CALCULATION SEQUENCE', 'UNIT ID': 'Sequence Method = As Entered'}])], ignore_index=True)

        n_sequ_cal = P2DB.GetObjectCount("SequCalc")
        n_loop = P2DB.GetObjectCount("Loop")
        n_sequ_in = P2DB.GetObjectCount("SequIn")

        for i in range(n_sequ_cal):
            sequ_temp = P2DB.GetObjectNames("SequCalc", i)
            o_seq = P2DB.ActivateObject("SequCalc", sequ_temp)
            num_eq = o_seq.GetAttribute("PhysicalUidUsedLen")
            rep_eq = o_seq.GetAttribute("ReportUidUsedLen")
            row_lines = (num_eq - 1) // 2 if (num_eq - 1) % 2 == 0 else num_eq // 2
            k = 0
            m = 0

            for j in range(num_eq - rep_eq):
                eq_long = o_seq.GetAttribute("PhysicalUnitType", j)
                if j + 1 <= row_lines:
                    self.sequence_data = pd.concat([self.sequence_data, pd.DataFrame([{'SEQ': j + 1, 'UNIT ID': str(o_seq.GetAttribute("PhysicalUnitId", j)), 'UNIT TYPE': self.equip_seq(eq_long)}])], ignore_index=True)
                    k += 1
                else:
                    self.sequence_data = pd.concat([self.sequence_data, pd.DataFrame([{'SEQ2': j + 1, 'UNIT ID2': str(o_seq.GetAttribute("PhysicalUnitId", j)), 'UNIT ID3': self.equip_seq(eq_long)}])], ignore_index=True)
                    m += 1

            for j in range(rep_eq):
                if num_eq - rep_eq + j + 1 <= row_lines:
                    self.sequence_data = pd.concat([self.sequence_data, pd.DataFrame([{'SEQ': num_eq - rep_eq + 1, 'UNIT ID': str(o_seq.GetAttribute("ReportUnitId", 182)), 'UNIT TYPE': self.equip_seq(o_seq.GetAttribute("ReportUnitType", 0))}])], ignore_index=True)
                    k += 1
                else:
                    self.sequence_data = pd.concat([self.sequence_data, pd.DataFrame([{'SEQ2': j + 1, 'UNIT ID2': str(o_seq.GetAttribute("ReportUnitId", 182)), 'UNIT ID3': self.equip_seq(o_seq.GetAttribute("ReportUnitType", 0))}])], ignore_index=True)
                    m += 1

            self.sequence_data = pd.concat([self.sequence_data, pd.DataFrame([{'SEQ': 'ID', 'UNIT ID': 'FIRST UNIT', 'UNIT TYPE': 'LAST UNIT'}])], ignore_index=True)

            for i in range(n_loop):
                loop_temp = P2DB.GetObjectNames("Loop", i)
                o_loop = P2DB.ActivateObject("Loop", loop_temp)
                self.loops = pd.concat([self.loops, pd.DataFrame([{'ID': i + 1, 'FIRST UNIT': str(o_loop.GetAttribute("StartUnitOp")), 'LAST UNIT': str(o_loop.GetAttribute("EndUnitOp"))}])], ignore_index=True)

            for i in range(n_sequ_in):
                sequ_temp = P2DB.GetObjectNames("SequIn", i)
                o_sequ_in = P2DB.ActivateObject("SequIn", sequ_temp)
                self.method = "Sequence Method = " + self.seq_user(o_sequ_in.GetAttribute("Method"))
                excl_eq = o_sequ_in.GetAttribute("XseqUsedLength") - num_eq
                for j in range(excl_eq):
                    self.excluded_units = pd.concat([self.excluded_units, pd.DataFrame([{'ID': j + 1, 'UNIT ID': str(o_sequ_in.GetAttribute("XseqData", j))}])], ignore_index=True)

    def get_sequence_data(self):
        return self.sequence_data

    def get_loops(self):
        return self.loops

    def get_excluded_units(self):
        return self.excluded_units

    def get_method(self):
        return self.method

# Example usage
if __name__ == "__main__":
    file_path = r"C:\Users\franc\proII\HEFA\HEFA 25_02_24\HEFA\C.pr1"
    P2DB, P2SRV = instantiate_P2DB(file_path)
    sequence = Sequence()
    sequence.process_sequence(P2DB)
    print(sequence.get_sequence_data().all)
    print(sequence.get_loops())
    print(sequence.get_excluded_units())
    print(sequence.get_method())