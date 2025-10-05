from infrastructure.reports.PDFGenerator import PDFGenerator

class ReportExporter:
    def __init__(self):
        self.pdf_generator = PDFGenerator()

    def exportar_pdf(self, data):
        self.pdf_generator.generar(data)
