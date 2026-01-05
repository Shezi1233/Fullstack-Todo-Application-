# Feature: Secure User Authentication

## User Stories

| ID  | As a...           | I want to...                 | So that...                     |
|-----|-------------------|------------------------------|--------------------------------|
| A1  | Visitor           | Sign up with email & password | I can create an account        |
| A2  | User              | Sign in securely             | I can access my tasks          |
| A3  | Authenticated User | Have secure API access       | I can perform operations safely |

## Acceptance Criteria

| Criterion | Requirement |
|-----------|-------------|
| Auth Framework | Better Auth configured with JWT plugin |
| Secret Key | `BETTER_AUTH_SECRET` (same in frontend & backend) |
| Token Expiry | 7 days (configurable) |
| Token Storage | HttpOnly cookie (recommended) or client-side |
| API Header | `Authorization: Bearer <token>` required on all routes |
| User ID Validation | Backend extracts and validates `user_id` from JWT |
| Path Validation | URL `{user_id}` must match JWT `user_id` (403 otherwise) |

## Error Scenarios

| Scenario                 | HTTP Response |
|--------------------------|---------------|
| Missing token            | 401 Unauthorized |
| Invalid/expired token    | 401 Unauthorized |
| user_id path mismatch    | 403 Forbidden |

## Security Requirements

- JWT tokens must be verified on every API request
- Tokens must be signed with `BETTER_AUTH_SECRET`
- No tokens should be exposed in URLs or logs
- Passwords must be hashed (handled by Better Auth)

## Related Specifications

- API Endpoints: [@specs/api/rest-endpoints.md](../api/rest-endpoints.md)
- Database Schema: [@specs/database/schema.md](../database/schema.md)
