import time
import threading
try:
    from urllib.request import Request, urlopen
    from urllib.error import URLError
except ImportError:
    from urllib2 import Request, urlopen, URLError
import json
import logging

logger = logging.getLogger(__name__)

PENDO_DATA_HOST = "https://data.pendo-dev.pendo-dev.com"
PENDO_TRACK_EVENT_SECRET = "171f34bc-1d91-4034-859e-2076c57cfa30"
PENDO_TRACK_ENDPOINT = PENDO_DATA_HOST + "/data/track"


def _send_track_event(event_name, visitor_id="system", account_id="system", properties=None):
    """Send a track event to Pendo's server-side API. Runs in a background thread to avoid blocking."""
    try:
        payload = {
            "type": "track",
            "event": event_name,
            "visitorId": str(visitor_id),
            "accountId": str(account_id),
            "timestamp": int(time.time() * 1000),
            "properties": properties or {}
        }
        data = json.dumps(payload).encode("utf-8")
        req = Request(PENDO_TRACK_ENDPOINT, data=data)
        req.add_header("Content-Type", "application/json")
        req.add_header("x-pendo-integration-key", PENDO_TRACK_EVENT_SECRET)
        urlopen(req, timeout=5)
    except Exception as e:
        logger.warning("Pendo track event '%s' failed: %s", event_name, e)


def pendo_track(event_name, visitor_id="system", account_id="system", properties=None):
    """Fire-and-forget Pendo track event in a background thread."""
    t = threading.Thread(
        target=_send_track_event,
        args=(event_name, visitor_id, account_id, properties),
        daemon=True
    )
    t.start()
