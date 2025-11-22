import markdown
from weasyprint import HTML
import sys

def convert_md_to_pdf(md_file, pdf_file):
    """Convert markdown file to PDF using markdown and weasyprint"""
    
    # Read markdown file
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convert markdown to HTML
    html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
    
    # Add CSS styling for better PDF appearance
    styled_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            @page {{
                size: A4;
                margin: 2cm;
            }}
            body {{
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 10pt;
                line-height: 1.4;
                color: #333;
            }}
            h1 {{
                font-size: 18pt;
                color: #1a1a1a;
                border-bottom: 2px solid #0066cc;
                padding-bottom: 5px;
                margin-top: 10px;
            }}
            h2 {{
                font-size: 14pt;
                color: #0066cc;
                margin-top: 15px;
                margin-bottom: 8px;
            }}
            h3 {{
                font-size: 11pt;
                color: #333;
                margin-top: 10px;
                margin-bottom: 5px;
            }}
            p {{
                margin: 5px 0;
                text-align: justify;
            }}
            ul, ol {{
                margin: 5px 0;
                padding-left: 20px;
            }}
            li {{
                margin: 3px 0;
            }}
            code {{
                background-color: #f5f5f5;
                padding: 2px 4px;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
                font-size: 9pt;
            }}
            pre {{
                background-color: #f5f5f5;
                padding: 10px;
                border-radius: 5px;
                overflow-x: auto;
                font-size: 8pt;
            }}
            strong {{
                color: #000;
            }}
            hr {{
                border: none;
                border-top: 1px solid #ccc;
                margin: 15px 0;
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    # Convert HTML to PDF
    HTML(string=styled_html).write_pdf(pdf_file)
    print(f"Successfully converted {md_file} to {pdf_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python convert_to_pdf.py <input.md> <output.pdf>")
        sys.exit(1)
    
    convert_md_to_pdf(sys.argv[1], sys.argv[2])
