from typing import Dict


THERMO_PACK_MAP: Dict[int, str] = {
    0: 'None', 1: 'Library', 2: 'PETROLEUM', 3: 'API', 4: 'SSI', 5: 'ELEC', 6: 'TRP1', 7: 'TRP2',
    101: 'SRK', 102: 'PR', 103: 'GS', 104: 'CS', 105: 'BK10', 106: 'LRK', 107: 'IDEAL', 108: 'SRKKD',
    109: "SRKH", 110: "BWRS", 111: "SRKP", 112: "PRH", 113: "UNIWAAL", 114: "PRP", 115: "HOCV", 116: "SRKM",
    117: "PRM", 118: "GSE", 119: "CSE", 120: "IGS", 121: "SRKS", 122: "HEXAMER", 123: "IDIMER", 124: "TACITE",
    125: "SAFT", 130: "PPR78", 131: "PSRK", 201: "CP", 202: "JG", 203: "LK5", 204: "LKP", 210: "TVIRIAL",
    211: "LK1", 212: "LK2", 213: "LK3", 214: "LK4", 215: "CP1", 216: "CP2", 217: "CP3", 218: "CP5",
    301: "DAPI", 302: "RACK", 303: "COST", 304: "SKAT", 305: "RCK2", 351: "DDAT", 352: "PRED", 371: "TKVIS",
    372: "TCLOU", 373: "TSULF", 374: "TFLPT", 375: "EKVIS", 376: "SCLOU", 377: "SFLPT", 378: "SKVIS",
    401: "NRTL", 402: "NRD1", 403: "UNIQUAC", 404: "WILSON", 405: "UNIFAC", 406: "REGULAR", 407: "FLORY",
    408: "NRD2", 409: "ALM", 410: "VANLAAR", 411: "MARGULES", 412: "UNIFT1", 413: "UNIFT2", 414: "UNIFT3",
    415: "UNIFV", 417: "NONE", 418: "GAMMA", 419: "RK1", 420: "RK2", 499: "HENR", 501: "ALCO", 502: "GLYC",
    503: "SOUR", 504: "KDAT", 505: "HDAT", 506: "SDAT", 507: "LONE", 510: "GPSA", 511: "AMINE", 512: "SLXOL",
    601: "MEA", 602: "DEA", 603: "TEA", 604: "DGA", 605: "MDEA", 606: "DIPA", 607: "HCL", 608: "LSULF",
    609: "PHOS", 610: "SALT", 611: "CL2", 612: "CANA", 613: "SCRU", 614: "SW01", 615: "SW02", 616: "SW03",
    617: "SW04", 618: "SW05", 619: "GEOT", 620: "OILF", 621: "CLSF", 622: "ACID", 623: "CAUS", 624: "BENF",
    625: "HOTC", 626: "GENE", 627: "CAU2", 628: "M28", 629: "M29", 630: "CANX", 631: "SCRX", 632: "SW1X",
    633: "SW2X", 634: "SW3X", 635: "SW4X", 636: "CAUX", 637: "BENX", 638: "HOTX", 639: "GENX", 640: "CA2X",
    641: "M41", 642: "M42", 643: "M43", 644: "M44", 645: "M45", 646: "M46", 647: "M47", 648: "M48", 649: "M49",
    650: "M50", 651: "M51", 652: "M52", 653: "M53", 654: "M54", 655: "M55", 656: "M56", 657: "M57", 658: "M58",
    659: "M59", 660: "M60", 705: "NOTH", 706: "NAKA", 711: "STND", 712: "SMIR", 801: "SOLU", 802: "VANTHOFF",
    901: "UA01", 902: "UA02", 903: "UA03", 904: "UA04", 905: "UA05", 906: "UA06", 907: "UA07", 908: "UA08",
    909: "UA09", 910: "UA10", 911: "UA11", 912: "UA12", 913: "UA13", 914: "UA14", 915: "UA15"
}


def thermo_pack_name(value: int, default: str = '') -> str:
    return THERMO_PACK_MAP.get(value, default)
