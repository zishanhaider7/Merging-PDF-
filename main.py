import pypdf
import os
from pypdf import PdfWriter

writer=PdfWriter()
files=[file for file in os.listdir() if file.endswith(".pdf")]
print(files)

for pdf in files:
    writer.append(pdf)


writer.write("mergepdf.pdf")
writer.close()