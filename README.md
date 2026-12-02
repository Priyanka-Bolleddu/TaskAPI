Smart TaskAPI
--
A Django REST API that converts natural language tasks into structured tasks and supports task management, subtasks, AI task generation, filtering, search, ordering, pagination, and idempotent requests.

Structure Of the Project:
--
```
smart-task-api/
│
├── venv/                     # Virtual environment (NOT pushed to GitHub)
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tasks/
│   │
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── ai.py
│   ├── errors.py
│   ├── idempotency.py
│   ├── idempotency_helpers.py
│   ├── tests.py
│   └── urls.py              # Optional
│
├── .gitignore
├── db.sqlite3               # NOT pushed to GitHub
├── manage.py
├── README.md
├── requirements.txt
└── openapi.yaml            #do this today
```

Setup Instructions:
--

Clone https://github.com/Priyanka-Bolleddu/TaskAPI

Create Virtual Environment
python -m venv venv

Activate
venv\Scripts\activate

Install Requirements
pip install -r requirements.txt

Run Migrations
python manage.py migrate

Run Server
python manage.py runserver

Database:
--
PostgreSQL is required, But I used SQLite due to Docker installation issues. 

Endpoints:
--
GET /api/tasks/

POST /api/tasks/

POST /api/tasks/from-text/

POST /api/tasks/{id}/subtasks/

POST /api/tasks/{id}/breakdown/

GET /api/tasks/priority/{level}/

Testing Notes
--

The initial checklist covered basic CRUD operations.

Additional cases added manually:

Empty title
--
<img width="1626" height="950" alt="titile-missing" src="https://github.com/user-attachments/assets/10ed6468-a6f2-492a-8cde-91669008f2bc" />

Empty description
--
<img width="1627" height="995" alt="Empty desc" src="https://github.com/user-attachments/assets/cdac8082-be9f-4c67-9ea7-4175c65b4c52" />

Invalid priority
--
<img width="1645" height="1041" alt="Invalid-Priority" src="https://github.com/user-attachments/assets/193ea614-b834-490a-b831-d97a6bfe3fa9" />

Unknown task id
--
<img width="1652" height="981" alt="Unkown Id" src="https://github.com/user-attachments/assets/036797b7-b1a8-4e3d-b055-f60e8a0618df" />

Idempotency conflict
--
<img width="1632" height="997" alt="Idempotency conflict" src="https://github.com/user-attachments/assets/db030f57-b80b-4e30-9345-7171e18dec81" />

Breakdown on subtask
--
<img width="1617" height="978" alt="Breakdown on subtask" src="https://github.com/user-attachments/assets/b31a56f1-2575-4afb-8b2f-285b6fa9d884" />

