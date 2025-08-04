import html2text
from datetime import datetime
import os

def convert_html2_md(html_data: str):
    return  html2text.html2text(html_data)

def write_file(markdown: str, title_slug: str):
    output_dir = "Data/Questions"
    os.makedirs(output_dir, exist_ok=True)
    
    file_name = f"leetcode-{title_slug}-{datetime.now().strftime('%Y-%m-%d')}.md"
    file_path = os.path.join(output_dir, file_name)
    
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(markdown)
        
    print(f"Markdown file: {title_slug} successfully written!")
    return file_path