# boAt warranty replacement voice agent

Asha is an inbound voice agent built on Bolna. She verifies a caller, checks the warranty and books a free replacement pickup in one call.

Class case study for Mesa School. Mock API and mock customers. Not affiliated with or endorsed by boAt.

**Call Asha:** https://adarshraj-eng.github.io/boat-warranty-voice-agent/

**Pitch deck:** [web version with playable recordings](https://adarshraj-eng.github.io/boat-warranty-voice-agent/deck/) or [PDF](https://adarshraj-eng.github.io/boat-warranty-voice-agent/deck.pdf)

**Agent ID:** `83253d0c-593e-4a8c-8035-6e9fb9556fb3`

## How it works

```mermaid
flowchart LR
  C[Caller] --> S[Speech to text<br/>Deepgram Nova-3]
  S --> L[Language model<br/>GPT-6 Luna]
  L --> T[Text to speech<br/>ElevenLabs Turbo v2.5]
  T --> C
  L <--> A[(boAt API<br/>class sandbox)]
  A --> H[Ticket: a specialist calls back]
```

1. Ask for the mobile number and pincode, then verify. Share nothing until both match.
2. Find the order and what is wrong.
3. Check the warranty.
4. Offer only the pickup slots the API returns.
5. Read everything back. Book only after a clear yes.
6. Read the replacement number one character at a time.

If the product arrived damaged, the wrong item came, or the caller wants a refund or a person, Asha raises a ticket, reads the ticket number, and ends the call.

## What is in this repo

| Path | What it is |
|---|---|
| `agent/system_prompt.md` | The agent's prompt |
| `agent/hangup_prompt.md` | The rule that decides when to end the call |
| `agent/tools/` | JSON for the 6 tools. The API key is a placeholder |
| `evals/eval_set.md` | 27 test cases |
| `evals/test_log.md` | What happened in each test |
| `evals/api_check.py` | Tests every API path without using voice credit |
| `deck/` | Pitch deck, PDF and source |
| `docs/index.html` | The public call page |
| `docs/one_pager.md` | One-page summary with costs |

## Run the API checks

Set `SANDBOX_KEY` to the class key, then run `python evals/api_check.py`. It creates test bookings and tickets in the sandbox.

## Set up the agent yourself

1. Create an agent in Bolna and paste in the prompt and the hang-up rule.
2. Add each file in `agent/tools/` as a custom function. Replace `<CLASS_KEY>` in Bolna only, never in this repo.
3. Set English as the default language and add Hindi. Let the language change only when the caller asks for it.

## Known limits

- A phone number and pincode are light security. A real launch needs a one-time code.
- There is no live transfer to a person. A specialist calls back.
