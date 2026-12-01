# DOCX Validator API

A Django REST API built with Python to validate uploaded `.docx` files based on paragraph formatting and table structure requirements. The API extracts text from paragraphs and tables and checks whether the uploaded document follows the specified validation rules.

## Features

- Upload and validate `.docx` files.
- Reject unsupported file formats.
- Validate paragraph formatting.
- Check whether paragraphs contain at least one bold text run.
- Validate table structure.
- Check whether tables contain at least 5 columns and 10 rows.
- Return validation results through API responses.
- Handle invalid files and validation errors.

## Validation Rules

### Paragraph Validation
- Each paragraph must contain at least one bold text run.

### Table Validation
- Tables must contain at least 5 columns.
- Tables must contain at least 10 rows.

### File Validation
- Only `.docx` files are accepted.
- Invalid file types are rejected.

## Technologies Used

- Python
- Django
- Django REST Framework
- python-docx

## Project Structure

```text
Docx_Validator/
│
├── uploader/
│   ├── views.py
│   ├── urls.py
│
├── Docx_Validator/
│   ├── settings.py
│   ├── urls.py
│
├── manage.py
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Mansikathayat/Docx_Validater.git
```

### 2. Navigate to the Project Directory

```bash
cd Docx_Validator
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

## API Endpoint

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload/` | Upload and validate a DOCX file |

## API Usage

1. Start the Django development server.
2. Open Postman.
3. Select the `POST` method.
4. Enter the endpoint:

```text
http://127.0.0.1:8000/upload/
```

5. Select **Body → form-data**.
6. Add the file field and attach a `.docx` file.
7. Send the request to receive the validation response.

## Purpose

This project demonstrates document validation using Django REST Framework, file handling, document parsing, paragraph formatting validation and table structure verification.

## Author

**Mansi Kathayat**

[GitHub Profile](https://github.com/Mansikathayat)
