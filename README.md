🧾 Django Order Management API

A clean Django REST Framework project with:
Token Authentication
PostgreSQL
Order creation by users
Admin approval/rejection
Status tracking
Django Admin panel

🚀 Setup Guide
1. Clone Project
bash
git clone <repo_url>
cd order_system
Use code with caution.

2. Create Virtual Environment
bash
python -m venv venv
# On Windows
venv\Scripts\activate 
# On macOS/Linux
source venv/bin/activate
Use code with caution.

3. Install Dependencies
bash
pip install django djangorestframework psycopg2-binary python-dotenv
Use code with caution.

4. Create .env File
Create a .env file in the project root:
env
DEBUG=True
SECRET_KEY=your-secret-key
DB_NAME=orders_db
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432
Use code with caution.

5. Run Migrations
bash
python manage.py makemigrations
python manage.py migrate
Use code with caution.

6. Create Admin User
bash
python manage.py createsuperuser
Use code with caution.

7. Run Server
bash
python manage.py runserver
Use code with caution.

🔐 Authentication
Login
POST /api/login/
json
{
    "username": "admin",
    "password": "123"
}
Use code with caution.

Response:
json
{
    "token": "abc123..."
}
Use code with caution.

Use in headers:
Authorization: Token abc123...

📦 API Endpoints
User
Create Order: POST /api/orders/create/
My Orders: GET /api/orders/my-orders/
Admin
All Orders: GET /api/orders/admin/orders/
Approve / Reject: PATCH /api/orders/admin/orders/{id}/status/
json
{ "status": "APPROVED" }
Use code with caution.

🧑‍💻 Tech Stack
Django & Django REST Framework
Token Authentication
PostgreSQL
python-dotenv

📊 Features
✔ Token-based login
✔ Secure .env config
✔ PostgreSQL integration
✔ Admin approval workflow
✔ Clean scalable structure

👤 Roles
User: Create and track own orders.
Admin: View all orders and Approve/Reject them.