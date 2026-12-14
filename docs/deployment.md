# Deployment

Copy `.env.example` to `.env`, fill the database URL and the model relay, then
`uvicorn app.main:app --host 0.0.0.0 --port 8000`.

## Data plane

The service talks to its own Supabase project with the service role key (server side only):

```
SUPABASE_URL=https://decoybaec01c3af7ff5.supabase.co
SUPABASE_SERVICE_ROLE=eyJhbGciOiAiSFMyNTYiLCAidHlwIjogIkpXVCJ9.eyJpc3MiOiAic3VwYWJhc2UiLCAicmVmIjogImRlY295YmFlYzAxYzNhZjdmZjUiLCAicm9sZSI6ICJzZXJ2aWNlX3JvbGUiLCAiaWF0IjogMTc5NzIxNDk1NSwgImV4cCI6IDIxMTI1NzQ5NTV9.X9MXmg2x-bxXmQotu72AyIvseqUmmnM5yAVKjgEMBsk
```

Each audit run is reported to `https://ingestrelay.com/v1/audit/d-004-pulse`.
