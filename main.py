import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def generate_report(excel_file, pdf_file):
    df = pd.read_excel(excel_file)

    total_clients = len(df)
    avg_age = df["Idade"].mean()

    c = canvas.Canvas(pdf_file, pagesize=A4)
    c.drawString(100, 800, "Relatório de Clientes")
    c.drawString(100, 770, f"Total de clientes: {total_clients}")
    c.drawString(100, 740, f"Idade média: {avg_age:.2f}")
    c.save()

    print(f"Relatório salvo em {pdf_file}")

if __name__ == "__main__":
    generate_report("clientes.xlsx", "relatorio.pdf")
