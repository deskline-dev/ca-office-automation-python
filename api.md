# CA Office Automation API reference

All CA Office Automation calls go through Deskline unified dispatch:

```
POST /v1/platform/dispatch
{ "serviceId": "ca-office-automation", "category": "accounting",
  "resource": "<resource>", "operation": "<operation>",
  "consumerId": "<end user id>", "record": { }, "id": "<record id>",
  "limit": 25, "cursor": "<cursor>", "scopes": ["<resource>:read"] }
```

List responses carry `data` plus a `pagination` block with
`nextCursor` and `hasMore`. Errors use the shared Deskline
envelope: `code`, `message`, `fix`, `guideUrl`, and `details`
with a `requestId`.

## Resources

### clients

Operations: list, get, create, update, void, delete and batch.
Custom fields: lossless.

| Operation | Client method |
| --- | --- |
| list | `list_clients(limit=, cursor=), list_all_clients(), iterate_clients()` |
| get | `get_clients(record_id)` |
| create | `create_clients(record)` |
| update | `update_clients(record_id, record)` |
| void | `void_clients(record_id)` |
| delete | `delete_clients(record_id)` |
| batch | `batch_clients(records, item_operation=)` |

## Platform endpoints this client also uses

| Endpoint | Purpose |
| --- | --- |
| POST /v1/platform/dispatch | Every resource operation above |
| GET /v1/platform/coverage | Live coverage list for all connectors |
| GET /v1/end-users, POST /v1/end-users | End users for hosted connect |
| POST /v1/auth-sessions | Hosted connect sessions |
| GET /v1/webhook-endpoints, POST /v1/webhook-endpoints | Webhook endpoints |
| GET /health | Service health |
