
import win32com.client as win32
import os

excel_path = r"X:\Hackathon\Mexico\Guadalajara\Team4_GDL\Financial Manager\sample_bank_statement_3months.xlsx"
pdf_path = os.path.splitext(excel_path)[0] + ".pdf"

excel = win32.gencache.EnsureDispatch('Excel.Application')
wb = excel.Workbooks.Open(os.path.abspath(excel_path))
wb.ExportAsFixedFormat(0, os.path.abspath(pdf_path))
wb.Close(False)
excel.Quit()

print(f"Converted {excel_path} to {pdf_path}")