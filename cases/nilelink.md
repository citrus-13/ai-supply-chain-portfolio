# NileLink — AI voice-to-catalog workflow

## Business problem
Cross-border product collection can require repeated entry of product details, trade quantities and translated information. A spoken description is fast but can be ambiguous.

## Approach
- Mandarin voice input, transcription and schema-constrained model extraction.
- Reviewable product fields and source evidence; explicit invalid/unknown/conflicting fields remain unresolved rather than guessed.
- Human review and submission; downstream Chinese, English and Arabic storefront.
- Designed around requirements, validation, exception handling and integration boundaries.

```mermaid
flowchart LR
    A[Mandarin description] --> B[Transcription]
    B --> C[Structured extraction]
    C --> D{Field validation}
    D -->|Ambiguous| E[Operator clarification]
    E --> D
    D -->|Reviewed| F[Catalog record]
    F --> G[Multilingual presentation]
```

## Evidence and limits
On 28 December 2026, 107 automated tests covering voice analysis, field writing and recording controls passed against an existing local project checkout with **stubbed model-provider calls**. Separately, 21 offline tests covering public storefront pages, language and buyer flow passed. These are software checks, not measured speech accuracy, time savings or proof of full production availability. No customer data, screenshots, audio, upstream credentials or proprietary source are included here.

Next validation: a labelled and authorised set of sample recordings, field-level accuracy, correction rate, elapsed time, and human acceptance.
