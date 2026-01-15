import PyPDF2
import sys

try:
    pdf_path = "public/resume.pdf"
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        full_text = ""
        for page in pdf_reader.pages:
            full_text += page.extract_text() + "\n"
        
        print(full_text)
except Exception as e:
    print(f"Error: {e}", file=sys.stderr)
    sys.exit(1)

