from docx import Document
def extract_docx(file):
    
    document = Document(file)
    
    paragraphs= []
    
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            paragraphs.append(paragraph.text)
            
    tables = []
    
    for table in document.tables:
        table_data=[]
        
        for row in table.rows:
            row_data=[]
            for cell in row.cells:
                row_data.append(cell.text)
            table_data.append(row_data)
            
        tables.append(table_data)
        
        
    return {
        "paragraphs":paragraphs,
        "tables": tables
    }
    
def validate_paragraphs(file):
    document = Document(file)
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            print("Paragraph:", paragraph.text)

            for run in paragraph.runs:
                print("Text:", run.text, "| Bold:", run.bold)

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            has_bold = False
            
            for run in paragraph.runs:
                if run.bold and run.text.strip():
                    has_bold = True
                    break
            if not has_bold:
                return False
    return True


def validate_table_columns(file):
    document = Document(file)
    for table in document.tables:
        for row in table.rows:
            if len(row.cells)<5:
                return False
    return True


def validate_table_rows(file):
    document = Document(file)
    for table in document.tables:
        if len(table.rows)<10:
            return False
    return True



    
    
    