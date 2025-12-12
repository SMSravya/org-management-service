# Architecture Diagram Description

## High-Level System Architecture

Create a diagram with the following components:

### Layer 1: Client Layer
- **Web Browser / API Client**
  - Swagger UI
  - cURL / Postman
  - Frontend Application

### Layer 2: API Gateway / Load Balancer (Future)
- Arrow pointing down with label: "HTTP/HTTPS Requests"

### Layer 3: FastAPI Application Server
**Components:**
- **API Routes Layer**
  - \/api/v1/org/*\ (Organization endpoints)
  - \/api/v1/admin/*\ (Authentication endpoints)
  
- **Middleware**
  - CORS Middleware
  - Exception Handler
  
- **Dependencies**
  - JWT Authentication Dependency
  - Database Connection Dependency

- **Service Layer (Business Logic)**
  - OrganizationService (Class)
  - AuthService (Class)
  
- **Repository Layer (Data Access)**
  - OrganizationRepository (Class)
  
- **Core Utilities**
  - Security Module (JWT, Hashing)
  - Database Manager
  - Configuration

### Layer 4: Database Layer
**MongoDB Instance**

**Master Database:**
- Collections:
  - \organizations\ (metadata, credentials)
  
**Dynamic Collections:**
- \org_techcorp\
- \org_cybersecuritycorp\
- \org_[name]\ ...

---

## Request Flow Diagrams

### Flow 1: Create Organization
\\\
Client → POST /org/create 
  → OrganizationRoute 
  → OrganizationService.create_organization()
    → Validate uniqueness (Repository)
    → Hash password (Security)
    → Create collection in MongoDB
    → Insert metadata (Repository)
  → Return OrganizationResponse
\\\

### Flow 2: Admin Login
\\\
Client → POST /admin/login 
  → AdminRoute 
  → AuthService.login_admin()
    → Find org by email (Repository)
    → Verify password (Security)
    → Generate JWT token (Security)
  → Return Token
\\\

### Flow 3: Protected Endpoint (Delete Org)
\\\
Client → DELETE /org/delete + JWT Token
  → OrganizationRoute
  → JWT Dependency (verify token)
  → OrganizationService.delete_organization()
    → Verify ownership
    → Drop collection
    → Delete metadata (Repository)
  → Return success message
\\\

---

## Multi-Tenant Data Isolation

\\\
┌─────────────────────────────────────┐
│     Master Database (Metadata)      │
│  ┌───────────────────────────────┐  │
│  │  organizations collection     │  │
│  │  - org_name: "TechCorp"      │  │
│  │  - collection: "org_techcorp"│  │
│  │  - admin_email               │  │
│  │  - hashed_password           │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
              │
              ├── Dynamic Collections
              │
    ┌─────────┼─────────┬─────────────┐
    │         │         │             │
┌───▼────┐ ┌─▼──────┐ ┌▼──────────┐ ...
│org_tech│ │org_cyber│ │org_startup│
│corp    │ │security │ │xyz        │
└────────┘ └─────────┘ └───────────┘
  Tenant 1   Tenant 2    Tenant 3
\\\

---

## Technology Stack Visualization

\\\
┌──────────────────────────────────────┐
│          Client Layer                │
│  Browser, Mobile, API Clients        │
└──────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────┐
│       FastAPI Framework              │
│  ┌────────────────────────────────┐  │
│  │  Pydantic (Validation)         │  │
│  │  Uvicorn (ASGI Server)         │  │
│  │  Starlette (Core)              │  │
│  └────────────────────────────────┘  │
└──────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────┐
│      Application Layers              │
│  ┌────────────────────────────────┐  │
│  │ Routes → Services → Repository │  │
│  └────────────────────────────────┘  │
└──────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────┐
│       Motor (Async Driver)           │
└──────────────────────────────────────┘
                 │
                 ▼
┌──────────────────────────────────────┐
│       MongoDB Database               │
│  (Master DB + Dynamic Collections)   │
└──────────────────────────────────────┘
\\\

---

## Security Flow

\\\
Registration:
  Password → Argon2 Hash → Store in DB

Login:
  Email + Password → Verify Hash → Generate JWT
  
Protected Request:
  JWT Token → Verify Signature → Extract Claims → Check Ownership → Allow/Deny
\\\

---
