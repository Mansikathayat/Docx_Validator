from rest_framework.generics import GenericAPIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status

from .serializers import DocxUploadSerializer

from .extractor import (
    extract_docx,
    validate_paragraphs,
    validate_table_columns,
    validate_table_rows
)


class UploadFileView(GenericAPIView):

    serializer_class = DocxUploadSerializer
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):

        serializer = self.get_serializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        file = serializer.validated_data['file']

        if not file.name.lower().endswith('.docx'):
            return Response(
                {"error": "Only DOCX files are allowed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            extracted_data = extract_docx(file)

            paragraph_valid = validate_paragraphs(file)
            column_valid = validate_table_columns(file)
            row_valid = validate_table_rows(file)

            all_valid = (
                paragraph_valid and column_valid and row_valid
            )

            return Response({
                "message": "File uploaded successfully",
                "file_name": file.name,
                "extracted_data": extracted_data,
                "validation": {
                    "paragraph_have_bold_text": paragraph_valid,
                    "table_have_minimum_5_columns": column_valid,
                    "table_have_minimum_10_rows": row_valid,
                    "all_valid": all_valid
                }
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )