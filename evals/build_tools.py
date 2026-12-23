"""Writes the six Bolna custom-function JSON files. The key is a placeholder; the real one lives only in Bolna."""
import json, pathlib
BASE = "https://api-production-ace1b4c4.up.railway.app/v1/d2c/"
S = lambda d, **k: {"type": "string", "description": d, **k}
ISSUES = ["no_sound", "not_charging", "bluetooth_pairing", "battery_drain", "physical_damage", "water_damage"]
REASONS = ["damaged_on_arrival", "wrong_item", "refund_request", "angry_customer", "other"]
OID = "Order ID from verify_customer, for example BOAT-482301."
T = [
 ("verify_customer", "GET", "customers", "Thank you. One moment while I find your orders.",
  "Use this first, as soon as the caller has told you both their mobile number and their delivery pincode. It verifies the caller and returns their name and orders. If verified is false, ask for the pincode again; never share order details before verified is true.",
  {"phone": S("Caller's 10-digit mobile number, digits only, for example 9200000301."), "pincode": S("6-digit delivery pincode the caller says, digits only, for example 560102.")}, None),
 ("get_order_status", "GET", "orders", "Let me check that order for you.",
  "Use this when the caller asks where their order is, or when you need the product, delivery date or warranty end date of one order. Call it only after verify_customer, with an order_id from that result.",
  {"order_id": S(OID)}, None),
 ("check_warranty", "GET", "warranty", "Let me check your warranty.",
  "Use this after the caller has said which order is faulty and what is wrong with it. It says whether a free replacement is possible. Map the caller's words to one issue value. Do not offer a replacement unless eligible is true.",
  {"order_id": S(OID), "issue": S("One issue value. Use physical_damage if the product is cracked or broken, water_damage if it got wet.", enum=ISSUES)}, None),
 ("get_pickup_slots", "GET", "pickup-slots", "Let me see when our courier can pick it up.",
  "Use this only after check_warranty returned eligible true and the caller wants a replacement. It lists the pickup dates and slots for the caller's pincode. Let the caller choose. If serviceable is false, offer to raise a ticket instead.",
  {"pincode": S("6-digit pincode from verify_customer.")}, None),
 ("book_replacement", "POST", "replacements", "Perfect. I am booking your replacement now.",
  "Use this only after you read back the product, problem, date and slot, and the caller said a clear yes. Do not call it for maybe, let me think, or silence. Call it once. Then read the replacement number back slowly.",
  {"order_id": S(OID), "issue": S("Same issue value you sent to check_warranty.", enum=ISSUES), "pickup_date": S("Date the caller chose, in YYYY-MM-DD format, for example 2026-12-24."), "slot": S("Slot the caller chose.", enum=["morning", "afternoon", "evening"])}, None),
 ("raise_ticket", "POST", "tickets", "I understand. Let me raise this with a specialist right away.",
  "Use this to have a human specialist call the customer back, whenever you cannot solve the problem: the caller is angry or asks for a person, the product arrived damaged, the wrong item came, they want a refund, the issue is not covered, or there is no pickup at their pincode.",
  {"phone": S("Caller's 10-digit mobile number."), "reason": S("The reason for the ticket.", enum=REASONS), "summary": S("One or two sentences: what the caller said and what you already tried."), "order_id": S("Order ID if known, for example BOAT-482303. Send an empty string if not known.")}, None),
]
out = pathlib.Path(__file__).parent.parent / "agent" / "tools"
for n, m, p, pre, d, props, req in T:
    t = {"name": n, "description": d, "pre_call_message": pre,
         "parameters": {"type": "object", "properties": props, "required": req or list(props)},
         "key": "custom_task",
         "value": {"method": m, "param": {k: f"%({k})s" for k in props}, "url": BASE + p, "api_token": "Bearer <CLASS_KEY>", "headers": {}}}
    (out / f"{n}.json").write_text(json.dumps(t, indent=2), encoding="utf-8")
print("wrote", len(T))
