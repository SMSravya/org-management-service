# Organization Management Service

A multi-tenant organization management system built with FastAPI and MongoDB, featuring dynamic collection creation and JWT-based authentication.

![Architecture](architecture-diagram.png)

## 🚀 Features

- **Multi-tenant Architecture**: Dynamic collection creation for each organization
- **RESTful API**: Complete CRUD operations for organization management
- **JWT Authentication**: Secure token-based authentication system
- **Async Operations**: Built with async/await for high performance
- **Password Security**: Argon2 password hashing
- **Auto Documentation**: Interactive API docs with Swagger UI
- **Database Indexing**: Optimized queries with MongoDB indexes

## 📋 Requirements

- Python 3.11+
- MongoDB (Docker recommended)
- Docker Desktop

## 🛠️ Tech Stack

- **Framework**: FastAPI 0.109.0
- **Database**: MongoDB with Motor (async driver)
- **Authentication**: JWT (python-jose)
- **Password Hashing**: Argon2
- **Validation**: Pydantic v2
- **Server**: Uvicorn

## 📁 Project Structure

\\\
org-management-service/
├── app/
│   ├── main.py                      # FastAPI application entry point
│   ├── config.py                    # Configuration management
│   ├── api/
│   │   └── v1/
│   │       ├── routes/
│   │       │   ├── organization.py  # Organization endpoints
│   │       │   └── admin.py         # Authentication endpoints
│   │       └── dependencies.py      # JWT authentication dependency
│   ├── core/
│   │   ├── database.py              # MongoDB connection manager
│   │   └── security.py              # Password hashing & JWT utilities
│   ├── models/
│   │   └── schemas.py               # Pydantic models
│   ├── services/
│   │   ├── organization_service.py  # Business logic layer
│   │   └── auth_service.py          # Authentication logic
│   └── repositories/
│       └── organization_repository.py # Database operations
├── requirements.txt
├── .env
├── .gitignore
└── README.md
\\\

## 🚦 Getting Started

### Step 1: Clone Repository

\\\ash
git clone https://github.com/SMSravya/org-management-service.git
cd org-management-service
\\\

### Step 2: Set Up Virtual Environment

\\\ash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\\Scripts\\activate
# Mac/Linux:
source venv/bin/activate
\\\

### Step 3: Install Dependencies

\\\ash
pip install -r requirements.txt
\\\

### Step 4: Set Up MongoDB with Docker

\\\ash
docker run --name mongodb-dev -p 27017:27017 -d mongo:latest
\\\

### Step 5: Configure Environment Variables

Create a \.env\ file in the project root:

\\\env
MONGODB_URL=mongodb://localhost:27017
MASTER_DB_NAME=master_database
SECRET_KEY=your-secret-key-change-this-in-production-min-32-chars-long
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
\\\

**Note**: On Windows, if .env file reading has issues, use environment variables directly.

### Step 6: Run the Application

**Windows PowerShell:**

\\\powershell
$env:MONGODB_URL="mongodb://localhost:27017"; $env:MASTER_DB_NAME="master_database"; $env:SECRET_KEY="your-secret-key-change-this-in-production-min-32-chars"; $env:ALGORITHM="HS256"; $env:ACCESS_TOKEN_EXPIRE_MINUTES="30"; uvicorn app.main:app --reload --host 127.0.0.1 --port 3000
\\\

**Mac/Linux:**

\\\ash
export MONGODB_URL="mongodb://localhost:27017"
export MASTER_DB_NAME="master_database"
export SECRET_KEY="your-secret-key-change-this-in-production-min-32-chars"
export ALGORITHM="HS256"
export ACCESS_TOKEN_EXPIRE_MINUTES="30"
uvicorn app.main:app --reload --host 127.0.0.1 --port 3000
\\\

### Step 7: Access the Application

| Service | URL |
|---------|-----|
| **API Root** | http://127.0.0.1:3000 |
| **Swagger UI** | http://127.0.0.1:3000/docs |
| **ReDoc** | http://127.0.0.1:3000/redoc |
| **Health Check** | http://127.0.0.1:3000/health |

---

## 📚 API Documentation

### Base URL
\\\
http://127.0.0.1:3000/api/v1
\\\

### Endpoints Overview

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | \/org/create\ | ❌ | Create new organization |
| GET | \/org/get\ | ❌ | Get organization details |
| PUT | \/org/update\ | ✅ | Update organization |
| DELETE | \/org/delete\ | ✅ | Delete organization |
| POST | \/admin/login\ | ❌ | Admin authentication |

### 1. Create Organization

**Endpoint:** \POST /api/v1/org/create\

**Request Body:**
\\\json
{
  "organization_name": "TechCorp",
  "email": "admin@techcorp.com",
  "password": "SecurePass123!"
}
\\\

**Response (201 Created):**
\\\json
{
  "organization_id": "693be69ff995e5ae8b5a4de4",
  "organization_name": "TechCorp",
  "collection_name": "org_techcorp",
  "admin_email": "admin@techcorp.com",
  "created_at": "2025-12-12T09:55:43.014000"
}
\\\

### 2. Admin Login

**Endpoint:** \POST /api/v1/admin/login\

**Request Body:**
\\\json
{
  "email": "admin@techcorp.com",
  "password": "SecurePass123!"
}
\\\

**Response (200 OK):**
\\\json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
\\\

### 3. Get Organization

**Endpoint:** \GET /api/v1/org/get?organization_name=TechCorp\

**Response (200 OK):**
\\\json
{
  "organization_id": "693be69ff995e5ae8b5a4de4",
  "organization_name": "TechCorp",
  "collection_name": "org_techcorp",
  "admin_email": "admin@techcorp.com",
  "created_at": "2025-12-12T09:55:43.014000"
}
\\\

### 4. Update Organization

**Endpoint:** \PUT /api/v1/org/update?old_organization_name=TechCorp\

⚠️ **Authentication Required**

**Request Body:**
\\\json
{
  "organization_name": "TechCorpNew",
  "email": "newadmin@techcorp.com",
  "password": "NewSecurePass123!"
}
\\\

Creates new collection, migrates data, and updates credentials.

### 5. Delete Organization

**Endpoint:** \DELETE /api/v1/org/delete?organization_name=TechCorp\

⚠️ **Authentication Required**

Deletes organization and its associated collection.

### 🔐 Authentication

Protected endpoints require JWT token in the Authorization header:

\\\
Authorization: Bearer <your_jwt_token>
\\\

**Using Swagger UI:**
1. Execute the \/admin/login\ endpoint
2. Copy the \ccess_token\ from response
3. Click the "Authorize" button 🔒 at top right
4. Paste token in the "Value" field
5. Click "Authorize" and "Close"

---

## 🧪 Testing the API

### Using Swagger UI (Recommended)

1. Navigate to http://127.0.0.1:3000/docs
2. Test endpoints interactively
3. View request/response examples

### Using cURL

**Create Organization:**
\\\ash
curl -X POST "http://127.0.0.1:3000/api/v1/org/create" \\
  -H "Content-Type: application/json" \\
  -d '{
    "organization_name": "TestOrg",
    "email": "admin@testorg.com",
    "password": "SecurePass123!"
  }'
\\\

**Login:**
\\\ash
curl -X POST "http://127.0.0.1:3000/api/v1/admin/login" \\
  -H "Content-Type: application/json" \\
  -d '{
    "email": "admin@testorg.com",
    "password": "SecurePass123!"
  }'
\\\

---

## 🗄️ Database Structure

### Master Database

**organizations collection:**
\\\json
{
  "_id": ObjectId("..."),
  "organization_name": "TechCorp",
  "collection_name": "org_techcorp",
  "admin_email": "admin@techcorp.com",
  "admin_password": "$argon2id$v=19$...",
  "connection_details": {
    "database": "master_database",
    "collection": "org_techcorp"
  },
  "status": "active",
  "created_at": ISODate("2025-12-12T09:55:43.014Z"),
  "updated_at": ISODate("2025-12-12T09:55:43.014Z")
}
\\\

### Dynamic Organization Collections

Each organization gets its own collection (e.g., \org_techcorp\) initialized with metadata:

\\\json
{
  "_id": ObjectId("..."),
  "type": "metadata",
  "organization_name": "TechCorp",
  "created_at": ISODate("2025-12-12T09:55:43.014Z"),
  "description": "Organization-specific data collection"
}
\\\

---

## 🏗️ Architecture Highlights

### Multi-Tenant Strategy
- **Collection-per-Tenant**: Each organization gets a dedicated MongoDB collection
- **Strong Data Isolation**: Physical separation of tenant data
- **Master Database**: Centralized metadata and authentication

### Design Patterns
- **Repository Pattern**: Separation of data access logic
- **Service Layer**: Business logic encapsulation
- **Dependency Injection**: FastAPI's built-in DI system
- **Class-based Architecture**: Modular and testable code

### Security Features
- **Argon2 Hashing**: Industry-standard password hashing
- **JWT Tokens**: Stateless authentication
- **Token Expiration**: Configurable token lifetime
- **Authorization Checks**: Endpoint-level access control

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| MONGODB_URL | MongoDB connection string | mongodb://localhost:27017 |
| MASTER_DB_NAME | Master database name | master_database |
| SECRET_KEY | JWT signing key | Required |
| ALGORITHM | JWT algorithm | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | Token expiration time | 30 |

---

## 🐛 Troubleshooting

### Port Already in Use
\\\ash
uvicorn app.main:app --reload --port 8080
\\\

### MongoDB Connection Failed
- Ensure MongoDB is running: \docker ps\
- Check MongoDB URL in environment variables

### Module Not Found Errors
\\\ash
pip install -r requirements.txt --upgrade
\\\

---

## 📦 Docker Commands

\\\ash
# Start MongoDB
docker run --name mongodb-dev -p 27017:27017 -d mongo:latest

# Check status
docker ps

# Stop MongoDB
docker stop mongodb-dev

# Start existing container
docker start mongodb-dev

# Remove container
docker stop mongodb-dev && docker rm mongodb-dev
\\\

---

## 📝 License

This project is created for educational purposes.

---

## 👤 Author

**S M Sravya**  
🎓 Final Year Cybersecurity Student  
💼 S M Sravya(https://github.com/SMSravya)

---

## 🙏 Acknowledgments

Built with FastAPI, MongoDB, and modern async Python practices.
