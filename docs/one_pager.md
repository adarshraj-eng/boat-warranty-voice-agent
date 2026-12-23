# Asha: boAt warranty replacement voice agent

**What it does.** A customer calls because a boAt product stopped working. Asha verifies them, checks the warranty, offers real pickup slots, books after a clear yes, and reads out the replacement number. If she cannot solve it, she raises a ticket for a specialist to call back, and the call ends.

## Results

| Measure | Result |
|---|---|
| Scripted tests by text | 19 of 20 pass. One needs a voice check |
| Direct API checks | 18 of 18 pass |
| API response time | 0.14 to 0.43 seconds. Slow test customer: 4.67 seconds |
| Voice latency per turn, median and worst | To be measured in the voice round |
| Cost per minute | $0.04 (Bolna Value rate) |
| Cost per call | About ₹11, assuming 3 minutes and ₹90 per dollar |

## Business case

| Each month | ₹ lakh |
|---|---|
| Human call cost removed: 28,000 calls × 60% × ₹55 | 9.2 |
| Asha on every call: 28,000 × 3 minutes × ₹3.6 | −3.0 |
| Monitoring and upkeep | −1.0 |
| **Net saving** | **5.2** |

Setup of ₹8 lakh pays back in about 1.5 months. Asha breaks even if she finishes about 26% of calls without a person.

**Sourced:** 34 million units sold in FY25 (indianweb2.com and outlookbusiness.com, October 2025). ₹55 to ₹75 per outsourced human call (caller.digital, July 2026, a voice AI vendor).
**Estimates:** 1 call per 100 units sold, 60% of calls finished by Asha, 3-minute calls, ₹90 per dollar, upkeep and setup cost.

## Where to find things

- Prompt: `agent/system_prompt.md`. Hang-up rule: `agent/hangup_prompt.md`
- Tool JSON: `agent/tools/`
- Test cases and log: `evals/eval_set.md`, `evals/test_log.md`
- Pitch deck: `deck/Asha_boAt_Pitch_Deck.pdf`
