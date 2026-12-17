import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

days_allowed = int(os.getenv("RETURN_DAYS", "30"))
if days_allowed not in (30, 45):
    raise ValueError("Expected a 30 or 45 day policy")

def eligible(age, limit):
    return 0 <= age <= limit

orders = {"1001": ("Running shoes", 12), "1002": ("Backpack", 45), "1003": ("Cap", 46)}
page = """<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Return desk</title>
<style>
body{background:#e5f3ee;color:#103936;font:17px/1.6 system-ui;margin:8vh auto;padding:1rem;max-width:550px}
main{background:white;border-radius:22px;padding:7%;box-shadow:0 12px 40px #16463412}
small{letter-spacing:2px;font-weight:bold;color:#09705e}h1{line-height:1.1}
input,button{font:inherit;padding:12px;border-radius:9px;border:1px solid #8db4ab}
input{width:45%}button{background:#075b50;color:white;cursor:pointer}
aside{padding:16px;background:#f1f6fa;border-radius:10px;margin-top:24px}
</style><main><small>RETURN DESK / POLICY WINDOW DAYS</small><h1>Can I return my order?</h1>
<p>Check the WINDOW-day return window. Try order <b>1001</b> or <b>1002</b>.</p>
<form><label for="oid">Order ID</label><br>
<input id="oid" name="order" required placeholder="1001" maxlength="12">
<button>Check order</button></form><aside>RESULT</aside></main>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/health":
            body, mime = '{"status":"ok"}', "application/json"
        elif url.path == "/":
            key = parse_qs(url.query).get("order", [""])[0].strip()
            result = "Enter an order ID to begin." if not key else "Order not found."
            if key in orders:
                product, days = orders[key]
                status = "Eligible" if eligible(days, days_allowed) else "Return window closed"
                result = f"<b>{status}</b><br>{product} &middot; Delivered {days} days ago"
            body, mime = page.replace("WINDOW", str(days_allowed)).replace("RESULT", result), "text/html; charset=utf-8"
        else:
            return self.send_error(404)
        data = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    print("Return desk listening on port 8080", flush=True)
    ThreadingHTTPServer((os.getenv("HOST_IP", "127.0.0.1"), 8080), Handler).serve_forever()
