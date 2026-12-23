import asyncio

import httpx
from apify import Actor

from .events import EVENTS, USER_AGENT, SourceError, pages

EVENT = "event-row"


async def main() -> None:
    async with Actor:
        options = await Actor.get_input() or {}
        options.setdefault("eventType", "listing_deadlines")
        if options["eventType"] not in EVENTS:
            await Actor.fail(status_message=f"eventType must be one of {', '.join(EVENTS)}")
            return
        saved = 0
        try:
            async with httpx.AsyncClient(timeout=30, headers={"User-Agent": USER_AGENT}) as client:
                async for page in pages(options, client):
                    charge = await Actor.push_data(page, EVENT)
                    saved += len(page)
                    if charge and charge.event_charge_limit_reached:
                        break
        except SourceError as err:
            await Actor.fail(status_message=f"Stopped after {saved} rows: {err}")
            return
        await Actor.set_status_message(f"{saved} rows" if saved else "No events match these filters")


if __name__ == "__main__":
    asyncio.run(main())
