import os
from datetime import datetime

# ----- Producto: Reporte -----
class Report:
    def generate(self):
        raise NotImplementedError

    def export(self, path):
        raise NotImplementedError

    def preview(self):
        raise NotImplementedError


# ----- Productos concretos -----
class PDFReport(Report):
    def __init__(self, title):
        self.title = title
        self.created_at = datetime.now()

    def generate(self):
        return f"[PDF] Generando contenido del reporte '{self.title}'..."

    def export(self, path):
        file_path = os.path.join(path, f"{self.title}.pdf")
        return f"Exportando PDF a {file_path}"

    def preview(self):
        return f"Previsualización PDF: '{self.title}' creado el {self.created_at}"


class ExcelReport(Report):
    def __init__(self, title):
        self.title = title
        self.created_at = datetime.now()

    def generate(self):
        return f"[Excel] Generando hoja de cálculo '{self.title}'..."

    def export(self, path):
        file_path = os.path.join(path, f"{self.title}.xlsx")
        return f"Exportando Excel a {file_path}"

    def preview(self):
        return f"Previsualización Excel: '{self.title}' creado el {self.created_at}"


class HTMLReport(Report):
    def __init__(self, title):
        self.title = title
        self.created_at = datetime.now()

    def generate(self):
        return f"[HTML] Generando página '{self.title}'..."

    def export(self, path):
        file_path = os.path.join(path, f"{self.title}.html")
        return f"Exportando HTML a {file_path}"

    def preview(self):
        return f"Previsualización HTML: '{self.title}' creado el {self.created_at}"


# ----- Creador: Fábrica -----
class ReportCreator:
    def __init__(self, title):
        self.title = title

    def validate_title(self):
        if not self.title:
            raise ValueError("El título del reporte no puede estar vacío")

    def create_report(self):
        raise NotImplementedError

    def build_report(self):
        """Valida y crea el reporte listo para usar"""
        self.validate_title()
        return self.create_report()


# ----- Fábricas concretas -----
class PDFReportCreator(ReportCreator):
    def create_report(self):
        return PDFReport(self.title)


class ExcelReportCreator(ReportCreator):
    def create_report(self):
        return ExcelReport(self.title)


class HTMLReportCreator(ReportCreator):
    def create_report(self):
        return HTMLReport(self.title)


# ----- Uso del patrón -----
def client_code(creator: ReportCreator, path: str):
    report = creator.build_report()
    print(report.generate())
    print(report.preview())
    print(report.export(path))
    print("-" * 40)


if __name__ == "__main__":
    path = "/tmp"  # ruta ficticia
    client_code(PDFReportCreator("Informe Ventas"), path)
    client_code(ExcelReportCreator("Balance 2025"), path)
    client_code(HTMLReportCreator("Resumen Web"), path)