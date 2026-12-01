
from extractor import (extract_docx, validate_paragraphs, validate_table_columns, validate_table_rows)

file = "Sample.docx"


result = extract_docx(file)

print("\nPARAGRAPHS:")

for paragraph in result["paragraphs"]:
    print(paragraph)


print("\nTABLES:")

for table in result["tables"]:
    for row in table:
        print(row)


print("\nPARAGRAPH VALIDATION RESULT:")

result = validate_paragraphs(file)

if result:
    print("All paragraphs have at least one bold text.")
else:
    print("Some paragraphs do not have any bold text.")



print("\nTABLE DETAILS:")

for table_no, table in enumerate(
    extract_docx(file)["tables"], start=1
):

    print(f"\nTable {table_no}:")
    print("Total Rows:", len(table))

    if table:
        print("Total Columns:", len(table[0]))

    for row_no, row in enumerate(table, start=1):
        print(f"Row {row_no}:", row)



print("\nTABLE COLUMN VALIDATION RESULT:")

result = validate_table_columns(file)

if result:
    print("All tables have at least 5 columns.")
else:
    print("Some tables do not have enough columns.")



print("\nTABLE ROW VALIDATION RESULT:")

result = validate_table_rows(file)

if result:
    print("All tables have at least 10 rows.")
else:
    print("Some tables do not have enough rows.")
