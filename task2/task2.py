import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
import statistics

data_file = "sample_data.csv"
df = pd.read_csv(data_file)

summary = {
    "Total Rows": len(df),
    "Columns": list(df.columns),
}

if 'Sales' in df.columns:
    sales_data = df['Sales'].dropna()
    summary.update({
        "Total Sales": sales_data.sum(),
        "Average Sales": round(sales_data.mean(), 2),
        "Max Sales": sales_data.max(),
        "Min Sales": sales_data.min(),
        "Median Sales": statistics.median(sales_data),
    })

pdf_file = "report.pdf"
doc = SimpleDocTemplate(pdf_file, pagesize=A4)
styles = getSampleStyleSheet()
story = []

story.append(Paragraph("Automated Data Analysis Report", styles["Title"]))
story.append(Spacer(1, 12))

story.append(Paragraph("Summary Statistics", styles["Heading2"]))
for key, value in summary.items():
    story.append(Paragraph(f"<b>{key}:</b> {value}", styles["Normal"]))
story.append(Spacer(1, 12))

story.append(Paragraph("Sample Data (first 10 rows)", styles["Heading2"]))
table_data = [df.columns.tolist()] + df.head(10).values.tolist()
table = Table(table_data)
table.setStyle(TableStyle([
    ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
]))
story.append(table)

doc.build(story)

print(f"Report generated: {pdf_file}")
