class PDFGenerator:
    def generar(self, data, nombre_archivo="reporte.pdf"):
        print(f"Generando PDF: {nombre_archivo}")
        for fila in data:
            print(f"- {fila}")
