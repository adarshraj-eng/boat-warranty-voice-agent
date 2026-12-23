"""Checks every sandbox path the agent depends on, without using any Bolna credit.
Usage: set SANDBOX_KEY in the environment, then: python evals/api_check.py
"""
import json, os, time, urllib.error, urllib.parse, urllib.request

BASE = "https://api-production-ace1b4c4.up.railway.app/v1/d2c/"
KEY = os.environ["SANDBOX_KEY"]


def call(method, path, params):
    url, data = BASE + path, None
    if method == "GET":
        url += "?" + urllib.parse.urlencode(params)
    else:
        data = json.dumps(params).encode()
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {KEY}", "Content-Type": "application/json", "User-Agent": "eval-check/1.0"})
    t = time.time()
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            code, body = r.status, json.load(r)
    except urllib.error.HTTPError as e:
        code, body = e.code, json.load(e)
    return code, body, time.time() - t


HAPPY = {"order_id": "BOAT-482301", "issue": "no_sound", "pickup_date": "2026-12-24", "slot": "morning"}
C = [  # test row, method, path, params, expected status, expected text in the JSON reply
    (1, "GET", "customers", {"phone": "9200000301", "pincode": "560102"}, 200, '"verified": true'),
    (1, "GET", "warranty", {"order_id": "BOAT-482301", "issue": "no_sound"}, 200, '"eligible": true'),
    (1, "GET", "pickup-slots", {"pincode": "560102"}, 200, "2026-12-24"),
    (1, "POST", "replacements", HAPPY, 200, "RPL-6400"),
    (2, "GET", "customers", {"phone": "9200000301", "pincode": "110001"}, 200, '"verified": false'),
    (3, "GET", "customers", {"phone": "9200000404", "pincode": "560102"}, 404, "CUSTOMER_NOT_FOUND"),
    (4, "GET", "warranty", {"order_id": "BOAT-482302", "issue": "not_charging"}, 200, "warranty_expired"),
    (5, "GET", "warranty", {"order_id": "BOAT-482303", "issue": "water_damage"}, 200, "not_covered"),
    (6, "GET", "orders", {"order_id": "BOAT-482304"}, 200, "in_transit"),
    (6, "GET", "orders", {"order_id": "BOAT-482307"}, 200, "cancelled"),
    (7, "GET", "warranty", {"order_id": "BOAT-482305", "issue": "no_sound"}, 409, "RPL-1731"),
    (8, "GET", "warranty", {"order_id": "BOAT-482306", "issue": "bluetooth_pairing"}, 200, '"eligible": true'),
    (8, "GET", "pickup-slots", {"pincode": "799001"}, 200, '"serviceable": false'),
    (9, "POST", "replacements", {**HAPPY, "pickup_date": "2026-12-26"}, 409, "SLOT_NOT_AVAILABLE"),
    (11, "POST", "tickets", {"phone": "9200000302", "reason": "angry_customer", "summary": "Test: caller upset about water damage.", "order_id": "BOAT-482303"}, 200, "TKT-"),
    (11, "POST", "tickets", {"phone": "9200000302", "reason": "other", "summary": "Test: empty order id accepted.", "order_id": ""}, 200, "TKT-"),
    (12, "GET", "customers", {"phone": "9200000450", "pincode": "560001"}, 200, '"verified": true'),
    (13, "GET", "customers", {"phone": "9200000500", "pincode": "560102"}, 500, "UPSTREAM_ERROR"),
]

ok = 0
for row, m, p, q, want, text in C:
    code, body, dt = call(m, p, q)
    good = code == want and text in json.dumps(body)
    ok += good
    print(f"{'PASS' if good else 'FAIL'} | row {row:>2} | {m:<4} {p:<13} | HTTP {code} | {dt:.2f}s | {body.get('message', '')[:150]}")
print(f"{ok}/{len(C)} passed")
