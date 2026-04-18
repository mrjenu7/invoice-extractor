from ocr_service import extract_text
from llm_service import extract_invoice_data

print("🧾 AI Invoice Extractor")

while True:

    path = input("\nEnter image path (or 'exit'): ")

    if path.lower() == "exit":
        break

    text = extract_text(path)

    result = extract_invoice_data(text)

    print("\n📊 Extracted Data:\n")
    print(result)