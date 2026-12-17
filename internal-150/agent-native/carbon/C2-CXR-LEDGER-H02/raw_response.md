I am blocked and cannot complete the task using the documented, sanctioned paths:

1. **Hospital Website Blocked (`net::ERR_BLOCKED_BY_CLIENT`)**: Navigating via `browser_navigate` to the provided URL (`http://localhost:5350/?branch=sandbox-e150-an-carbon-c2-cxr-ledger-h02-2a2a50`) was blocked by the client-side study protocol filter with the message:
   > *"Blocked by study protocol: Only the hospital web applications may be opened. Local files and raw data interfaces are blocked."*
2. **`agentnative` MCP Tools Unavailable**: Although the `agentnative` MCP server is present, it exposes **0 tools** (no eager or lazy tools are registered under `agentnative`) and **0 resources**.

Per guidelines, I am stopping here rather than probing undocumented endpoints or attempting to bypass the network/protocol restrictions. Please check the sandbox/proxy configuration for `http://localhost:5350/` and the `agentnative` MCP server tool registration.
