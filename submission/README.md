# Asha: boAt warranty replacement voice agent

**What it does.** A customer calls because a boAt product stopped working. Asha verifies them, checks the warranty, offers real pickup slots, books after a clear yes, and reads out the replacement number. If she cannot solve it, she raises a ticket for a specialist to call back, and the call ends.

## Results

| Measure | Result |
|---|---|
| Test cases by text | All 27 pass. Four failed first and were fixed |
| Voice calls | 2 completed. 3 bugs found and fixed. Voice retest pending |
| Direct API checks | 18 of 18 pass |
| API response time | 0.14 to 0.43 seconds. Slow test customer: 4.67 seconds |
| Wait after the caller stops talking, 21 turns | About 2 seconds typically, about 5 at worst. Measured on the call recordings. Background noise probably caused the slowest turns |
| Bolna's part of that wait, once the caller's words are transcribed | Median 0.62 seconds, worst 1.29 seconds |
| Full answer after an API lookup, once transcribed, 6 turns | Median 3.9 seconds, worst 4.5 seconds. She says a short line first |
| Cost per minute | $0.04 (Bolna Value rate) |
| Cost per call | $0.14 for 3 min 54 s and $0.07 for 1 min 38 s. About ₹11 for a 3-minute call at ₹90 per dollar |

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

## In this folder

- [Prompt](system_prompt.md) and [hang-up rule](hangup_prompt.md)
- [Tool JSON](tools/), 6 tools. The API key is a placeholder
- [Test log](test_log.md) and [27 test cases](eval_set.md)
- [Pitch deck with playable recordings](https://adarshraj-eng.github.io/boat-warranty-voice-agent/deck/), or the [PDF](https://adarshraj-eng.github.io/boat-warranty-voice-agent/deck.pdf)
- [Call Asha, or play two recorded calls](https://adarshraj-eng.github.io/boat-warranty-voice-agent/)
