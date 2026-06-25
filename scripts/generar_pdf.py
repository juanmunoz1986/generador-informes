import sys
import os
import markdown

try:
    from xhtml2pdf import pisa
except ImportError:
    print("Error: falta instalar xhtml2pdf y markdown.")
    print("Por favor, ejecuta: pip install xhtml2pdf markdown")
    sys.exit(1)

def convert_md_to_pdf(md_file, pdf_file):
    with open(md_file, 'r', encoding='utf-8') as f:
        md_text = f.read()

    # Convertir Markdown a HTML
    html_body = markdown.markdown(md_text, extensions=['tables'])
    
    # Leer CSS (Asumimos que estilos.css está en la carpeta templates)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    css_path = os.path.join(script_dir, '..', 'templates', 'estilos.css')
    
    css_content = ""
    if os.path.exists(css_path):
        with open(css_path, 'r', encoding='utf-8') as f:
            css_content = f.read()

    # Estructura HTML final
    html_content = f"""
    <html>
    <head>
        <meta charset="utf-8">
        <style>
            {css_content}
        </style>
    </head>
    <body>
        {html_body}
    </body>
    </html>
    """

    # Generar PDF
    with open(pdf_file, "wb") as result_file:
        pisa_status = pisa.CreatePDF(html_content, dest=result_file)

    if pisa_status.err:
        print(f"Error generando PDF: {pdf_file}")
    else:
        print(f"PDF generado exitosamente en: {pdf_file}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python generar_pdf.py <entrada.md> <salida.pdf>")
        sys.exit(1)
        
    md_path = sys.argv[1]
    pdf_path = sys.argv[2]
    
    convert_md_to_pdf(md_path, pdf_path)
