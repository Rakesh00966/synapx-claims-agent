from extractor import extract_text_from_pdf, extract_fields, check_missing_fields
from router import route_claim
import json


def main():
    pdf_path = "sample.pdf"  # change if needed

    text = extract_text_from_pdf(pdf_path)

    extracted_data = extract_fields(text)
    missing_fields = check_missing_fields(extracted_data)

    route, reasoning = route_claim(extracted_data, missing_fields)

    output = {
        "extractedFields": extracted_data,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reasoning
    }

    print(json.dumps(output, indent=4))


if __name__ == "__main__":
    main()
