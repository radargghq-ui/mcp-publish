"""Reads SEC event rows from the Endpoint Factory API and shapes them for the dataset."""
from __future__ import annotations

import asyncio
from typing import Any, AsyncIterator

import httpx

API = "https://endpoint-factory.up.railway.app/v1"
USER_AGENT = "endpoint-factory-apify/0.1"
PAGE = 200
EVENTS = {  # event type -> (product, column holding the event's date)
    "listing_deadlines": ("sec-listing-deadlines", "deadline"),
    "reverse_splits": ("sec-reverse-splits-upcoming", "split_date"),
    "merger_outside_dates": ("sec-merger-outside-dates", "outside_date"),
}


class SourceError(RuntimeError):
    """The data service didn't give a usable answer."""


def query(options: dict[str, Any], ticker: str | None) -> dict[str, Any]:
    _, date_column = EVENTS[options["eventType"]]
    status = options.get("status") or "upcoming"
    params = {"sort": ("" if status == "upcoming" else "-") + date_column, "ticker": ticker,
              "status": None if status == "all" else status,
              "since": options.get("dateFrom"), "until": options.get("dateTo")}
    return {key: value for key, value in params.items() if value}


def shape(event_type: str, row: dict[str, Any], as_of: str | None) -> dict[str, Any]:
    _, date_column = EVENTS[event_type]
    return {"event_type": event_type, "event_date": row.get(date_column), **row, "data_as_of": as_of}


async def fetch(client: httpx.AsyncClient, product: str, params: dict[str, Any]) -> dict[str, Any]:
    for attempt in range(4):
        try:
            answer = await client.get(f"{API}/{product}", params=params)
        except httpx.TransportError:
            answer = None
        if answer is not None and answer.status_code == 200:
            return answer.json()
        if answer is not None and answer.status_code not in (429, 500, 502, 503, 504):
            raise SourceError(f"the data service refused the request ({answer.status_code})")
        if attempt < 3:
            wait = answer.headers.get("Retry-After", "") if answer is not None else ""
            await asyncio.sleep(min(int(wait), 60) if wait.isdigit() else 2 ** (attempt + 1))
    raise SourceError("the data service is not answering; try again in a few minutes")


async def pages(options: dict[str, Any], client: httpx.AsyncClient) -> AsyncIterator[list[dict[str, Any]]]:
    event_type = options["eventType"]
    product, _ = EVENTS[event_type]
    left = int(options.get("maxRows") or 20)
    tickers = list(dict.fromkeys(t.strip().upper() for t in options.get("tickers") or [] if t.strip()))
    for ticker in tickers or [None]:
        offset = 0
        while left > 0:
            params = {**query(options, ticker), "limit": min(PAGE, left), "offset": offset}
            body = await fetch(client, product, params)
            page = [shape(event_type, row, body["meta"].get("data_as_of")) for row in body["data"]["rows"]]
            if page:
                yield page
            left -= len(page)
            offset = body["data"].get("next_offset")
            if offset is None:
                break
