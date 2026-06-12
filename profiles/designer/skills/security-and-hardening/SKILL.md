---
name: security-and-hardening
description: Use when building anything that accepts user input, implements auth, stores sensitive data, integrates external APIs, adds file uploads, or handles payment or PII data.
---

# Security and Hardening

## Overview

Treat every external input as hostile, every secret as sacred, every authorization check as mandatory. Security is a constraint on every line that touches user data, authentication, or external systems.

## Three-Tier Boundary System

### Always Do (No Exceptions)
- Validate all external input at system boundaries
- Parameterize all database queries — never concatenate user input into SQL
- Encode output to prevent XSS (use framework auto-escaping)
- Use HTTPS for all external communication
- Hash passwords with bcrypt/scrypt/argon2 (never plaintext)
- Set security headers (CSP, HSTS, X-Frame-Options, X-Content-Type-Options)
- Use httpOnly, secure, sameSite cookies for sessions
- Run `npm audit` before every release

### Ask First (Requires Human Approval)
- New authentication flows or changes to auth logic
- Storing new categories of sensitive/PII data
- New external service integrations
- Changing CORS configuration
- Adding file upload handlers
- Modifying rate limiting

### Never Do
- Never commit secrets to version control
- Never log sensitive data (passwords, tokens, card numbers)
- Never trust client-side validation as a security boundary
- Never disable security headers for convenience
- Never use `eval()` or `innerHTML` with user-provided data
- Never store auth tokens in localStorage
- Never expose stack traces or internal errors to users

## OWASP Top 10 Quick Reference

**Injection** — parameterize all queries:
```typescript
// BAD
const q = `SELECT * FROM users WHERE id = '${userId}'`;
// GOOD
await db.query('SELECT * FROM users WHERE id = $1', [userId]);
```

**Broken Auth** — hash passwords, secure sessions:
```typescript
const hashedPassword = await hash(plaintext, 12);
cookie: { httpOnly: true, secure: true, sameSite: 'lax' }
```

**XSS** — never set innerHTML with user input; use framework escaping:
```typescript
// BAD: element.innerHTML = userInput
// GOOD: <div>{userInput}</div>  // React auto-escapes
```

**Broken Access Control** — check authorization, not just authentication:
```typescript
if (task.ownerId !== req.user.id) return res.status(403).json(...)
```

**Security Misconfiguration** — use helmet, restrict CORS:
```typescript
app.use(helmet());
app.use(cors({ origin: process.env.ALLOWED_ORIGINS?.split(',') }));
```

**Sensitive Data Exposure** — strip sensitive fields from responses:
```typescript
const { passwordHash, resetToken, ...publicFields } = user;
return publicFields;
```

## Input Validation

```typescript
const Schema = z.object({
  title: z.string().min(1).max(200).trim(),
  priority: z.enum(['low', 'medium', 'high']).default('medium'),
});
const result = Schema.safeParse(req.body);
if (!result.success) return res.status(422).json({ error: ... });
```

## Rate Limiting

```typescript
app.use('/api/auth/', rateLimit({ windowMs: 15*60*1000, max: 10 }));
app.use('/api/', rateLimit({ windowMs: 15*60*1000, max: 100 }));
```

## Secrets Management

```
.env.example   → committed (placeholder values only)
.env           → NOT committed (real secrets)
```

Check before committing:
```bash
git diff --cached | grep -i "password\|secret\|api_key\|token"
```

## npm audit Triage

- **Critical/High + reachable in prod** → fix immediately
- **Critical/High + dev-only** → fix soon, not a blocker
- **Moderate** → fix in next release cycle
- **Low** → fix during regular dependency updates

## Security Review Checklist

- [ ] Passwords hashed (salt rounds ≥ 12)
- [ ] Sessions: httpOnly, secure, sameSite
- [ ] Rate limiting on auth endpoints
- [ ] Every endpoint checks authorization
- [ ] All user input validated at boundaries
- [ ] SQL queries parameterized
- [ ] No secrets in code or git history
- [ ] Sensitive fields excluded from API responses
- [ ] Security headers configured
- [ ] CORS restricted to known origins
- [ ] `npm audit` — no critical/high in prod deps
- [ ] Error messages don't expose internals

## Red Flags

- User input passed directly to SQL, shell commands, or HTML
- Secrets in source code or commit history
- Endpoints without auth/authorization checks
- Wildcard CORS (`*`)
- No rate limiting on auth endpoints
- Stack traces exposed to users
- Critical vulnerabilities in production dependencies
