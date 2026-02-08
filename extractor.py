import pdfplumber
import re


def extract_text_from_pdf(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


def extract_fields(text):
    data = {}

    # policy num
    policy_match = re.search(r'POLICY NUMBER\s*[:\-]?\s*(\S+)', text, re.IGNORECASE)
    data["policy_number"] = policy_match.group(1) if policy_match else None

    # dt of Loss
    date_match = re.search(r'DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})', text, re.IGNORECASE)
    data["date_of_loss"] = date_match.group(1) if date_match else None

    # est amount
    estimate_match = re.search(r'ESTIMATE AMOUNT\s*[:\-]?\s*\$?([\d,]+)', text, re.IGNORECASE)
    if estimate_match:
        data["estimated_damage"] = int(estimate_match.group(1).replace(",", ""))
    else:
        data["estimated_damage"] = None

    # desc of acc
    desc_match = re.search(
    r'DESCRIPTION OF ACCIDENT.*?\n(.*?)(?:\n[A-Z ]{5,}|$)',
    text,
    re.IGNORECASE | re.DOTALL
)
    data["description"] = desc_match.group(1).strip() if desc_match else None


    return data

def check_missing_fields(data):
    mandatory_fields = [
        "policy_number",
        "date_of_loss",
        "estimated_damage",
        "description"
    ]

    missing = []

    for field in mandatory_fields:
        if not data.get(field):
            missing.append(field)

    return missing
