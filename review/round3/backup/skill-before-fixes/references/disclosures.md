# Disclosures

## Third-party components

None. The Skill is Markdown only: no scripts, binaries, manifests or external services. All work is delegated to the NAS's registered experts using actions listed in the Uliya capability catalog.

## Data flows

- This Skill uploads nothing and contacts no outside service. It reads the user's own files and camera events on the NAS and writes only to folders the user approves.
- The vision, document and writing actions run on whichever model the NAS assistant is set to use. If the user has enabled a cloud model in the assistant, the content of photos, receipts, statements or policy pages sent to that model goes to that provider under the assistant's own terms. With an on-device model, nothing leaves the NAS. The start message says "Nothing leaves your NAS" only when that is true for the user's setting; otherwise it says which model provider is involved.
- No face, person or number-plate recognition is used.

## Sources and licences

- Built on the official UGREEN Uliya Skill kit and its capability catalog (2.0.0), used under the hackathon terms.
- No third-party code, libraries or content is included.
- Insurance practice reflected in the Skill (ownership and value proof, crime reference numbers, damage photos, notification limits, specified items and average clauses) comes from public insurer and regulator guidance; no text is copied.

## Principal functionality developed for this Hackathon

Written during the Hackathon by the entrant, Olly McBride:

- Inventory mode: content-based photo and receipt discovery, item identification, ownership and value proof, statement lines, proof baseline, Proof Score, burglary drill, last-seen list, refresh runs.
- Policy limits check: quote-only comparisons with sum insured, single-item, valuables and specified-item terms.
- Incident mode: incident window rules, targeted proof search without an inventory, re-verification against the baseline, theft path with camera timeline and police serial list, damage path with damage photos, before gallery and extra costs.
- The Claim Pack layout, evidence index and integrity record, and the conversation templates.

## AI tools used

- Hark, an AI assistant that routes to several large language models, was used under the entrant's direction for research, drafting and reviewing the Skill and proposal text, simulated judge and user reviews, and writing the synthetic test generator and scorer.
- An AI image generator, used through Hark, produced the synthetic item photos used only for testing.
- No AI-generated content contains real personal data.
