from pathlib import Path
from PyPDF2 import PdfReader

pdf_path = Path(r"c:\window_Sum\Magic Square of Squares2.pdf")
out_path = Path(r"c:\window_Sum\MagicSquare_proof.txt")
reader = PdfReader(str(pdf_path))
texts = []
for i, page in enumerate(reader.pages):
    try:
        t = page.extract_text()
    except Exception as e:
        t = None
    texts.append(f"--- PAGE {i+1} ---\n")
    if t:
        texts.append(t + "\n")
    else:
        texts.append("[no extractable text on this page]\n")

out_path.write_text("\n".join(texts), encoding='utf-8')
print(f"Wrote text to {out_path}")
