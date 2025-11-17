regex_patterns = {
    "Challan No": [
        r"Challan\s*No\s*:\s*(\d+)",
        r"CIN\s*:\s*(\d+[A-Z]+)",
        r"Challan\s*Number\s*:\s*(\d+)"
    ],
    "Date of Deposit": [
        r"Date\s*of\s*Deposit\s*:\s*(\d{1,2}-[A-Za-z]{3}-\d{4})",
        r"Date\s*of\s*Deposit\s*:\s*(\d{1,2}/\d{1,2}/\d{4})",
        r"Tender\s*Date\s*:\s*(\d{1,2}/\d{1,2}/\d{4})"
    ],
    "BSR Code": [
        r"BSR\s*code\s*:\s*(\d{7})",
        r"BSR\s*Code\s*:\s*(\d{7})",
        r"BSR\s*:\s*(\d{7})"
    ],
    "Amount": [
        r"Amount\s*\(in\s*Rs\.\)\s*:\s*₹\s*([\d,]+)",
        r"Total\s*\([A-Z+]+\)\s*₹\s*([\d,]+)",
        r"Amount\s*:\s*₹\s*([\d,]+)"
    ],
    "Tax": [
        r"A\s*Tax\s*₹\s*([\d,]+)",
        r"Tax\s*₹\s*([\d,]+)",
        r"Income\s*Tax\s*₹\s*([\d,]+)"
    ],
    "Surcharge": [
        r"B\s*Surcharge\s*₹\s*([\d,]+)",
        r"Surcharge\s*₹\s*([\d,]+)"
    ],
    "Cess": [
        r"C\s*Cess\s*₹\s*([\d,]+)",
        r"Cess\s*₹\s*([\d,]+)",
        r"Education\s*Cess\s*₹\s*([\d,]+)"
    ],
    "Interest": [
        r"D\s*Interest\s*₹\s*([\d,]+)",
        r"Interest\s*₹\s*([\d,]+)"
    ],
    "Penalty": [
        r"E\s*Penalty\s*₹\s*([\d,]+)",
        r"Penalty\s*₹\s*([\d,]+)"
    ],
    "Fee under 234E": [
        r"F\s*Fee\s*under\s*section\s*234E\s*₹\s*([\d,]+)",
        r"Fee\s*under\s*section\s*234E\s*₹\s*([\d,]+)",
        r"234E\s*₹\s*([\d,]+)"
    ],
    "TAN": [
        r"TAN\s*:\s*([A-Z0-9]+)",
        r"TAN\s*Number\s*:\s*([A-Z0-9]+)"
    ],
    "Nature of Payment": [
        r"Nature\s*of\s*Payment\s*:\s*(\d+[A-Z]*)",
        r"Section\s*:\s*(\d+[A-Z]*)"
    ],
    "Assessment Year": [
        r"Assessment\s*Year\s*:\s*(\d{4}-\d{2})",
        r"AY\s*:\s*(\d{4}-\d{2})"
    ],
    "Financial Year": [
        r"Financial\s*Year\s*:\s*(\d{4}-\d{2})",
        r"FY\s*:\s*(\d{4}-\d{2})"
    ]
}