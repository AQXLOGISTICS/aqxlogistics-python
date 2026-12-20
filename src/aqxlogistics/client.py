"""Typed zero-dependency REST & Streamable-HTTP MCP client for AQX Logistics."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional


class AQXAPIError(Exception):
    """Structured error returned by the AQX Logistics v1 API."""

    def __init__(self, status_code: int, code: str, message: str, hint: str = "") -> None:
        super().__init__(f"[{status_code}] {code}: {message}" + (f" (Hint: {hint})" if hint else ""))
        self.status_code = status_code
        self.code = code
        self.message = message
        self.hint = hint


class AQXClient:
    """Official synchronous client for the AQX Logistics Public Quote & MCP API."""

    DEFAULT_BASE_URL = "https://aqxlogistics.com"

    def __init__(self, base_url: str = DEFAULT_BASE_URL, timeout: float = 15.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request_json(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        body: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        url = f"{self.base_url}{path}"
        if params:
            clean = {k: v for k, v in params.items() if v is not None}
            url = f"{url}?{urllib.parse.urlencode(clean)}"
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {
            "Accept": "application/json",
            "User-Agent": "aqxlogistics-python/1.1.4 (+https://aqxlogistics.com/developers)",
        }
        if data is not None:
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            try:
                err_obj = json.loads(raw).get("error", {})
            except Exception:
                err_obj = {}
            raise AQXAPIError(
                status_code=exc.code,
                code=err_obj.get("code", "HTTP_ERROR"),
                message=err_obj.get("message", raw[:300]),
                hint=err_obj.get("hint", ""),
            ) from exc

    def quote(
        self,
        country: str,
        weight: float,
        length_cm: Optional[float] = None,
        width_cm: Optional[float] = None,
        height_cm: Optional[float] = None,
        declared_value_usd: Optional[float] = None,
    ) -> Dict[str, Any]:
        """Calculate an instant US air-freight quote from LAX (Inglewood, CA 90301)."""
        return self._request_json(
            "GET",
            "/api/v1/public/quote",
            params={
                "country": country,
                "weight": weight,
                "length_cm": length_cm,
                "width_cm": width_cm,
                "height_cm": height_cm,
                "declared_value_usd": declared_value_usd,
            },
        )

    def quote_batch(self, quotes: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Calculate up to 25 multi-country air-freight quotes in a single batch call."""
        return self._request_json("POST", "/api/v1/public/quote/batch", body={"quotes": quotes})

    def corridors(self) -> Dict[str, Any]:
        """Return the live 23-corridor rate matrix and corporate metadata."""
        return self._request_json("GET", "/api/v1/public/quote", params={"mode": "corridors"})

    def mcp_call(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Invoke a tool on the stateless Streamable-HTTP MCP endpoint (/api/mcp)."""
        return self._request_json(
            "POST",
            "/api/mcp",
            body={
                "jsonrpc": "2.0",
                "id": 1,
                "method": "tools/call",
                "params": {"name": tool_name, "arguments": arguments},
            },
        )

    def search_store(
        self,
        query: str = "",
        segment: str = "ALL",
        limit: int = 12,
    ) -> Dict[str, Any]:
        """Search AQX Store (/shop) & Auto Garage (/shop/garage) catalog via MCP Tool #5 search_aqx_store."""
        return self.mcp_call(
            "search_aqx_store",
            {"query": query.strip(), "segment": segment.strip().upper() or "ALL", "limit": max(1, min(52, int(limit)))},
        )

    @staticmethod
    def tracking_info(waybill: str) -> Dict[str, Any]:
        """Return official AQX Logistics & 17TRACK (#10154) tracking URLs for an HF-######## AWB."""
        clean = waybill.strip().upper()
        return {
            "waybill": clean,
            "carrier": "AQX Logistics (17TRACK Official Carrier #10154)",
            "aqx_tracking_url": f"https://aqxlogistics.com/track?awb={urllib.parse.quote(clean)}",
            "seventeen_track_url": f"https://t.17track.net/en#nums={urllib.parse.quote(clean)}&fc=10154",
        }
