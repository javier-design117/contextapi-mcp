# ContextAPI.dev — Deterministic Micro-APIs & Hosted MCP Servers

Unified suite of **15 deterministic micro-APIs** and **native Streamable HTTP MCP servers** for EU compliance, cross-border trade, FinTech, healthcare, ESG, and AI agent utilities — backed by SHA-256 provenance and a single `X-API-Key`.

- **Website & Interactive Playground:** https://contextapi.dev/
- **Free Sandbox Key (500 credits/month):** https://contextapi.dev/#auth
- **Unified MCP Discovery Manifest:** https://contextapi.dev/.well-known/mcp.json
- **LLM Context:** https://contextapi.dev/llms.txt · https://contextapi.dev/llms-full.txt
- **OpenAPI 3.1 Explorer:** https://contextapi.dev/docs.html
- **Postman Public Workspace:** https://www.postman.com/contextapi-dev/contextapi-dev-deterministic-micro-apis/overview
- **Glama MCP Directory:** https://glama.ai/mcp/connectors?query=contextapi

---

## Hosted MCP Servers (Streamable HTTP)

Every endpoint supports `streamable-http` with `X-API-Key: <YOUR_KEY>` (or `Authorization: Bearer <YOUR_KEY>`):

| # | Service | MCP Endpoint | OpenAPI 3.1 Spec | Product Docs |
| :---: | :--- | :--- | :--- | :--- |
| 01 | **Business Calendar, ISDA Roll & SLA** | `https://api.contextapi.dev/calendar/mcp` | [openapi.json](https://api.contextapi.dev/calendar/openapi.json) | [Docs](https://contextapi.dev/products/calendar/) |
| 02 | **Agent Search & Clean Markdown** | `https://api.contextapi.dev/search/mcp` | [openapi.json](https://api.contextapi.dev/search/openapi.json) | [Docs](https://contextapi.dev/products/search/) |
| 03 | **Link Unfurl & SVG Social Cards** | `https://api.contextapi.dev/unfurl/mcp` | [openapi.json](https://api.contextapi.dev/unfurl/openapi.json) | [Docs](https://contextapi.dev/products/unfurl/) |
| 04 | **EU VAT Triangulation & VIES Audit Vault** | `https://api.contextapi.dev/vat/mcp` | [openapi.json](https://api.contextapi.dev/vat/openapi.json) | [Docs](https://contextapi.dev/products/vat/) |
| 05 | **ICS2 & EU Customs Pre-Flight** | `https://api.contextapi.dev/customs/mcp` | [openapi.json](https://api.contextapi.dev/customs/openapi.json) | [Docs](https://contextapi.dev/products/customs/) |
| 06 | **MedTech UDI/NDC & EU EUDAMED** | `https://api.contextapi.dev/medtech/mcp` | [openapi.json](https://api.contextapi.dev/medtech/openapi.json) | [Docs](https://contextapi.dev/products/medtech/) |
| 07 | **ISO 20022 Payment Pre-Flight** | `https://api.contextapi.dev/iso20022/mcp` | [openapi.json](https://api.contextapi.dev/iso20022/openapi.json) | [Docs](https://contextapi.dev/products/iso20022/) |
| 08 | **US 49 CFR & EU ADR Ground Hazmat** | `https://api.contextapi.dev/hazmat/mcp` | [openapi.json](https://api.contextapi.dev/hazmat/openapi.json) | [Docs](https://contextapi.dev/products/hazmat/) |
| 09 | **EU CLP / UFI & ECHA Annex VI** | `https://api.contextapi.dev/chemicals/mcp` | [openapi.json](https://api.contextapi.dev/chemicals/openapi.json) | [Docs](https://contextapi.dev/products/chemicals/) |
| 10 | **US Clinical Reference (ICD-10-CM, HCPCS, NPI, RxNorm)** | `https://api.contextapi.dev/healthref/mcp` | [openapi.json](https://api.contextapi.dev/healthref/openapi.json) | [Docs](https://contextapi.dev/products/healthref/) |
| 11 | **EN 16931 E-Invoice (Peppol / XRechnung / Factur-X)** | `https://api.contextapi.dev/einvoice/mcp` | [openapi.json](https://api.contextapi.dev/einvoice/openapi.json) | [Docs](https://contextapi.dev/products/einvoice/) |
| 12 | **EU CBAM Scope & ETS Estimator** | `https://api.contextapi.dev/cbam/mcp` | [openapi.json](https://api.contextapi.dev/cbam/openapi.json) | [Docs](https://contextapi.dev/products/cbam/) |
| 13 | **EU Packaging Tax & EPR Eco-Modulation** | `https://api.contextapi.dev/epr/mcp` | [openapi.json](https://api.contextapi.dev/epr/openapi.json) | [Docs](https://contextapi.dev/products/epr/) |
| 14 | **EU Dropship Logistics-to-Tax Guardrail** | `https://api.contextapi.dev/dropship/mcp` | [openapi.json](https://api.contextapi.dev/dropship/openapi.json) | [Docs](https://contextapi.dev/products/dropship/) |
| 15 | **EU Battery & WEEE + Digital Battery Passport** | `https://api.contextapi.dev/battery/mcp` | [openapi.json](https://api.contextapi.dev/battery/openapi.json) | [Docs](https://contextapi.dev/products/battery/) |

---

## Quick Start (MCP Clients)

### Claude Code
```bash
claude mcp add --transport http contextapi-vat https://api.contextapi.dev/vat/mcp \
  --header "X-API-Key: $CONTEXTAPI_API_KEY"
```

### `mcp.json` (Cursor, VS Code, Windsurf, Antigravity)
```json
{
  "mcpServers": {
    "contextapi-vat": {
      "url": "https://api.contextapi.dev/vat/mcp",
      "headers": {
        "X-API-Key": "${CONTEXTAPI_API_KEY}"
      }
    },
    "contextapi-calendar": {
      "url": "https://api.contextapi.dev/calendar/mcp",
      "headers": {
        "X-API-Key": "${CONTEXTAPI_API_KEY}"
      }
    }
  }
}
```

See [examples/vat_vies_check.py](examples/vat_vies_check.py) and [examples/calendar_isda.sh](examples/calendar_isda.sh) for direct REST usage.
