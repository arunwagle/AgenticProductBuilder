# Task fit and cost

Use the user's explicit constraints and existing supported project defaults first. For a new MVP, resolve routine choices autonomously. Prefer simple, reversible choices. For product LLM work default to the OpenAI API through the official SDK. This applies to the product being built. It does not change the host assistant, authorize spending, permit sending private data or require an LLM for deterministic work.

## Choose per task

1. Use code for exact rules, parsing, validation and permission checks. Identify the tasks that benefit from inference. Define minimum quality, safety, language, modality, latency, context, reliability and tool requirements before comparing prices.
2. Check the available model IDs and supported parameters for the actual environment. Use current [model guidance](https://developers.openai.com/api/docs/guides/model-selection) and [pricing](https://developers.openai.com/api/docs/pricing/). Record the source and date. Keep model routes configurable. Avoid assuming the newest model is needed.
3. Start with a lightweight model and low effort for classification, extraction or short summaries. For grounded synthesis try a compact model with scoped retrieval. For complex tradeoffs or ambiguous multi-document decisions, compare higher reasoning effort or a more capable model only where simpler choices fail or cannot meet a required capability. Compare the same synthetic examples. Label estimates and untested configurations.
4. Compare total incremental cost per successful operation on a common workload. Include input, output, reasoning where billed, tool charges, retries, review, latency and fallback frequency. For connectors include any extra license, compute, transfer and maintenance charges. Existing entitlements may reduce incremental cost. Never assume an unknown price is zero.
5. Reject unsuitable candidates first. Choose the lowest cost eligible option and prefer the lighter setting on a tie. Record which constraint or failed case rules out each cheaper option. Use a bounded retry or escalation only for a defined quality or capability failure. Set output, time, call and spend limits. If the budget is exhausted, return a safe partial result or explicit failure. Recheck choices against observed cost and quality at steps 80, 85 and 93.

When credentials, prices or data permissions are missing, preserve a working local path with synthetic fixtures. Never commit credentials. Do not claim a live test or use an unapproved provider. In consultative mode raise material budget or privacy choices when they arise.

## Step 37 result

Add one models entry per inference task to the result. The example uses fictional labels and relative costs. Use actual identifiers and a common cost unit in real records. The provider defaults to OpenAI API. An MVP provider change requires an override field explaining the user or data constraint.

```json
{"models":[{
  "task":"classify a note",
  "choice":"light",
  "evidence":"Synthetic comparison per 1,000 notes, see case 37",
  "options":{
    "light":{"fits":true,"cost":1,"reason":"Meets recall and latency thresholds"},
    "larger":{"fits":true,"cost":6,"reason":"Passes the same checks"}
  }
}]}
```

For a single candidate or advanced choice include justification. Mark an advanced choice with `"advanced":true`. Use null for unknown costs and include uncertainty explaining the gap and spending limit. If a suitable priced option exists, choose it over an unpriced option. If all costs are unknown, keep the selection provisional and do not initiate paid calls. Use step 37 status na with evidence for a product that needs no inference. The runner checks reported candidates and costs. The director verifies completeness, task fit, estimates and actual implementation.
