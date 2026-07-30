# Architecture — Real Estate Listing App

## ER Diagram

```
┌─────────────────────┐
│ Property            │
├─────────────────────┤
│ id         Integer ││
│ agent_id   Integer ││
│ price      Float   ││
│ location   Text    ││
│ size       Integer ││
│ description Text    ││
│ photos     Text    ││
└─────────────────────┘

┌─────────────────────┐
│ User                │
├─────────────────────┤
│ id         Integer ││
│ role       String  ││
│ username   String  ││
│ password_hash String │
│ email      String  ││
└─────────────────────┘

```

## Backend Architecture

```
FastAPI Application
├── Routing Layer (app/routes/)     → HTTP request handling
├── Service Layer (app/services/)   → Business logic
├── Model Layer (app/models/)       → Database ORM (SQLAlchemy)
├── Schema Layer (app/schemas/)     → Validation (Pydantic v2)
└── Database (app/database.py)      → Session management (SQLite)
```

## Design Patterns

- **Repository pattern**: services own DB queries, routes own HTTP logic
- **Dependency injection**: `get_db` session injected via FastAPI `Depends()`
- **Schema separation**: ORM models never exposed directly; Pydantic schemas serialize responses
- **JWT auth**: Bearer tokens validated via `oauth2_scheme` dependency
