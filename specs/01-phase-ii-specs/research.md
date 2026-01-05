# Research: Phase II Full-Stack Implementation

## JWT Verification in FastAPI

### Decision
Use `python-jose` library for JWT verification in FastAPI dependencies.

**Implementation Pattern**:
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> str:
    token = credentials.credentials
    try:
        payload = jwt.decode(
            token,
            BETTER_AUTH_SECRET,
            algorithms=["HS256"]
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return user_id
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
```

**Rationale**: `python-jose` is the standard JWT library for Python, well-maintained and supports synchronous and async verification.

### User Ownership Verification

**Decision**: Create a dependency that validates `user_id` in path matches token.

```python
async def verify_ownership(
    user_id: str = Path(...),
    token_user_id: str = Depends(get_current_user)
) -> str:
    if user_id != token_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot access another user's resources"
        )
    return user_id
```

**Rationale**: This ensures users can only access their own data at the API level.

---

## Better Auth with JWT Plugin

### Decision
Configure Better Auth with JWT plugin for Next.js frontend.

**Configuration**:
```typescript
import { betterAuth } from "better-auth";

export const auth = betterAuth({
  secret: process.env.BETTER_AUTH_SECRET,
  plugins: [
    // JWT plugin configuration
  ],
  advanced: {
    cookiePrefix: "todo-app",
  },
});
```

**Token Storage**: Better Auth automatically stores JWT in a secure, httpOnly cookie by default.

**Rationale**: Better Auth is designed for React/Next.js applications and has first-class JWT support.

---

## Neon Serverless PostgreSQL with SQLModel

### Decision
Use `sqlalchemy` with `psycopg2` driver and SQLModel for async database operations.

**Connection Setup**:
```python
from sqlmodel import SQLModel, create_engine

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    SQLModel.metadata.create_all(engine)
```

**Async Alternative**:
```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlmodel import AsyncSession as SQLModelAsyncSession

async_engine = create_async_engine(DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://"))

async def get_session() -> AsyncSession:
    async with SQLModelAsyncSession(bind=async_engine) as session:
        yield session
```

**Rationale**: Neon supports both sync and async connections. SQLModel provides type-safe models that work with both.

---

## Alternative Technologies Considered

| Technology | Decision | Reason |
|------------|----------|--------|
| Auth0/Clerk | Better Auth | Better Auth is self-hosted, no external service dependency |
| Prisma | SQLModel | SQLModel works with Python backend natively |
| Django REST | FastAPI | FastAPI is lighter, async-native, better for this scale |
| SQLite | Neon PostgreSQL | Neon provides persistent cloud database required by specs |

---

## Related Specifications

- Authentication: [@specs/features/authentication.md](../../features/authentication.md)
- API Endpoints: [@specs/api/rest-endpoints.md](../../api/rest-endpoints.md)
- Database Schema: [@specs/database/schema.md](../../database/schema.md)
