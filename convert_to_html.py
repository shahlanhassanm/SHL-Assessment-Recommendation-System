import markdown
import sys

def convert_md_to_html(md_file, html_file):
    """Convert markdown file to styled HTML that can be printed to PDF"""
    
    # Read markdown file
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Convert markdown to HTML
    html_body = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
    
    # Create complete HTML document with print-friendly styling
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>SHL Assessment Recommender - Technical Approach</title>
    <style>
        @page {{
            size: A4;
            margin: 2cm;
        }}
        
        @media print {{
            body {{
                margin: 0;
                padding: 0;
            }}
            .page-break {{
                page-break-before: always;
            }}
        }}
        
        body {{
            font-family: 'Segoe UI', 'Calibri', Arial, sans-serif;
            font-size: 11pt;
            line-height: 1.5;
            color: #333;
            max-width: 210mm;
            margin: 0 auto;
            padding: 20px;
            background: white;
        }}
        
        h1 {{
            font-size: 20pt;
            color: #1a1a1a;
            border-bottom: 3px solid #0066cc;
            padding-bottom: 8px;
            margin-top: 0;
            margin-bottom: 15px;
        }}
        
        h2 {{
            font-size: 15pt;
            color: #0066cc;
            margin-top: 20px;
            margin-bottom: 10px;
            border-left: 4px solid #0066cc;
            padding-left: 10px;
        }}
        
        h3 {{
            font-size: 12pt;
            color: #333;
            margin-top: 12px;
            margin-bottom: 6px;
            font-weight: 600;
        }}
        
        p {{
            margin: 8px 0;
            text-align: justify;
        }}
        
        ul, ol {{
            margin: 8px 0;
            padding-left: 25px;
        }}
        
        li {{
            margin: 4px 0;
        }}
        
        code {{
            background-color: #f0f0f0;
            padding: 2px 5px;
            border-radius: 3px;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 10pt;
            color: #c7254e;
        }}
        
        pre {{
            background-color: #f5f5f5;
            padding: 12px;
            border-radius: 5px;
            border-left: 4px solid #0066cc;
            overflow-x: auto;
            font-size: 9pt;
            line-height: 1.4;
        }}
        
        pre code {{
            background: none;
            padding: 0;
            color: #333;
        }}
        
        strong {{
            color: #000;
            font-weight: 600;
        }}
        
        hr {{
            border: none;
            border-top: 2px solid #ddd;
            margin: 20px 0;
        }}
        
        blockquote {{
            border-left: 4px solid #ddd;
            padding-left: 15px;
            margin-left: 0;
            color: #666;
            font-style: italic;
        }}
        
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 10px 0;
        }}
        
        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }}
        
        th {{
            background-color: #0066cc;
            color: white;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 30px;
        }}
        
        .footer {{
            margin-top: 30px;
            padding-top: 15px;
            border-top: 1px solid #ddd;
            font-size: 9pt;
            color: #666;
            text-align: center;
        }}
    </style>
</head>
<body>
    {html_body}
    
    <div class="footer">
        <p>SHL Assessment Recommender System - Technical Documentation</p>
    </div>
    
    <script>
        // Instructions for converting to PDF
        console.log("To convert to PDF: Press Ctrl+P and select 'Save as PDF' or 'Microsoft Print to PDF'");
    </script>
</body>
</html>"""
    
    # Write HTML file
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"Successfully converted {md_file} to {html_file}")
    print(f"To create PDF: Open {html_file} in a browser and print to PDF (Ctrl+P)")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python convert_to_html.py <input.md> <output.html>")
        sys.exit(1)
    
    convert_md_to_html(sys.argv[1], sys.argv[2])
