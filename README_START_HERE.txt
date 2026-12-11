DTI412 LAB 06 - STANDALONE DJANGO PROJECT

This is a NEW, separate Django project for Lab 06. It does not require Lab 05.

SETUP (Windows):
1. Extract this ZIP file.
2. Open the extracted DTI412_Lab06_Standalone folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   python -m venv venv
5. Activate it:
   venv\Scripts\activate
6. Install packages:
   python -m pip install -r requirements.txt
7. Create database tables:
   python manage.py makemigrations
   python manage.py migrate
8. Create an admin login (optional):
   python manage.py createsuperuser
9. Start the server:
   python manage.py runserver
10. Open http://127.0.0.1:8000/api/v1/internships/

IMPORTANT:
- The API uses Django's default User model.
- For POST requests, log in through the DRF browsable API first, or use
  an authenticated Postman request. The student is set from request.user.
- The starter database is SQLite and will be created by migrate.
- This project includes both APIView (views_apiview.py) and Generic Views
  (views.py). The URL routes use Generic Views as the main Lab 06 endpoint.
