"""Check the public BestAgent VPN MCP with Python 3.10+ and no dependencies."""
import http.client
import json
from itertools import count

requests = count(1)
server = http.client.HTTPSConnection("bestagent-ai.com", timeout=30)
headers = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json"}


def request(method, params, notify=False):
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if not notify:
        message["id"] = next(requests)
    server.request("POST", "/vpn/mcp", json.dumps(message), headers)
    response = server.getresponse()
    data = response.read()
    if not 200 <= response.status < 300:
        raise RuntimeError(f"Unexpected HTTP {response.status}")
    if notify:
        return
    result = json.loads(data)
    if result.get("id") != message["id"] or "error" in result:
        raise RuntimeError(result.get("error", "Unexpected response"))
    return result["result"]


def main():
    info = request("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                  "clientInfo": {"name": "bestagent-vpn-example", "version": "1.0.0"}})
    headers["MCP-Protocol-Version"] = info["protocolVersion"]
    request("notifications/initialized", {}, notify=True)
    tools = request("tools/list", {})["tools"]
    assert all(t["annotations"]["readOnlyHint"] for t in tools)
    print(info["serverInfo"]["name"], info["serverInfo"]["version"], len(tools), "tools")
    for hostname, package, expected in [
        ("ya.ru", "", "RU"), ("ya.ru", "com.openai.chatgpt", "US"), ("youtube.com", "", "US")
    ]:
        result = request("tools/call", {"name": "check_route", "arguments": {
            "hostname": hostname, "android_package": package}})
        if result.get("isError"):
            raise RuntimeError("Route lookup failed")
        route = result.get("structuredContent") or json.loads(result["content"][0]["text"])
        print(hostname, package or "(by site)", route["exit"], route["reason"])
        assert route["exit"] == expected


if __name__ == "__main__":
    try:
        main()
    finally:
        server.close()
