# BestAgent VPN MCP

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-vchernega-bestagent-vpn-mcp-d50af23c/badge.svg)](https://www.tensorblock.co/mcp/servers/github-vchernega-bestagent-vpn-mcp-d50af23c)

Find the default route for a domain or Android app and interpret a connection problem. This repository contains the client configuration and a runnable test for the hosted, read-only MCP service.

[Service page](https://bestagent-ai.com/mcp-servers/bestagent-vpn) · [Manifest](https://bestagent-ai.com/vpn/server.json) · [Health](https://bestagent-ai.com/vpn/health)

## Connect an assistant

Add `https://bestagent-ai.com/vpn/mcp` as a **Streamable HTTP** server. No API key is required. For clients that accept an `mcpServers` object with a URL, merge [mcp.json](mcp.json) into your configuration.

```json
{
  "mcpServers": {
    "bestagent-vpn": {
      "url": "https://bestagent-ai.com/vpn/mcp"
    }
  }
}
```

Try asking “Which default route applies to ya.ru from the ChatGPT Android app? What happens in a browser set to follow site rules?”

An explicit app rule takes precedence. The default ChatGPT package uses the US exit. A browser following the site rules uses the Russian exit for ya.ru. Local edits, the active connection and the route an individual packet actually took are outside this service's view.

## Tools

| Tool | What to supply |
| --- | --- |
| `check_route` | A public hostname, an Android package identifier, or both |
| `list_route_groups` | Optional exit filter such as `us` or `ru` |
| `get_policy_version` | No arguments. Returns version, expiry, checksum and policy URL |
| `diagnose_connection` | Interface, core and exit check status, check age and received bytes |
| `explain_error` | A startup code such as `N01` |
| `analyze_app_usage` | Anonymous byte counts. Background usage alone cannot establish a leak |

## Run a public example

With Python 3.10 or newer, run `python check.py`. It negotiates MCP, lists the tools and checks three sample routes. It uses only the Python standard library and sends the public examples in the file.

## Privacy and scope

Your assistant and the hosted service receive the arguments you submit. Use public examples or anonymous counters. Keep QR codes, keys, activation codes, IP addresses, private domains, device reports and browsing histories out of prompts and issues. The service cannot install a profile, operate your device or carry your traffic. This repository contains no VPN credentials or Android installer.
