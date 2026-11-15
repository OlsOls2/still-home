# Disclosures

## Third-party components

None. The Skill is Markdown only: no scripts, binaries, manifests or external services. All work is delegated to the NAS's registered experts using actions listed in the Uliya capability catalog.

## Data flows

- The Skill itself calls no outside service. It reads the user's own files and camera events on the NAS through the NAS's registered experts and writes only to folders the user approves. What the model behind those experts receives is set out in the next point.
- The vision, document and writing actions run on whichever model the NAS assistant is set to use. If the user has enabled a cloud model in the assistant, the content of photos, receipts, statements or policy pages sent to that model goes to that provider under the assistant's own terms. With an on-device model, nothing leaves the NAS. The start message says "Nothing leaves your NAS" only when that is true for the user's setting; otherwise it says which model provider is involved.
- No face, identity or number-plate recognition is used. Vision notes only whether a person is visible, so that photo can be left out of the claim pack.
- Photo positions (GPS) returned by the NAS are compared during the run to tell "at home" from "elsewhere" and then discarded. They are never saved, shown or written into any file; only the words "at home", "elsewhere" or "place not recorded" are kept, plus the date the user confirmed home. They are never put into a vision prompt. With a cloud model, the positions the assistant reads during the run go to that provider like any other step result.
- Room Recall sends the selected room photos to the vision model the NAS uses, including background objects. By default, photos with people are read only to date objects and are never listed or copied in the pack. If the user chooses "skip", such a photo is dropped as soon as the image check reports a person; it is still seen once, because the Skill uses no face recognition to find people in advance.
- The "Home Inventory" album and the "insured-item" tag may be visible to others who can open the user's photos on a shared NAS (not documented; pending NAS validation). The user is told this before saving and can choose "file only".

## Sources and licences

- Built on the official UGREEN Uliya Skill kit and its capability catalog (2.0.0), used under the hackathon terms.
- No third-party code, libraries or content is included.
- Insurance practice reflected in the Skill (ownership and value proof, crime reference numbers, damage photos, notification limits, specified items and average clauses) comes from public insurer and regulator guidance; no text is copied.

## Principal functionality developed for this Hackathon

Written during the Hackathon by the entrant, Olly McBride:

- Inventory mode: content-based photo and receipt discovery, item identification, ownership and value proof, statement lines, proof baseline, Proof Score, burglary drill, Possession Timeline with "photographed at home", refresh runs and the Receipts to file album.
- Room Recall: rebuilding a room's contents from everyday home photos, with tick-to-add and the burglary before-and-after comparison.
- Renewal Watch and the specified-items list for the insurer.
- Policy limits check: quote-only comparisons with sum insured, single-item, valuables, specified-item, outbuilding and away-from-home terms, the claim deadline as a date, the excess and the insurer's required documents.
- Incident mode: incident window rules, targeted proof search without an inventory, re-verification against the baseline, theft path with camera timeline and police serial list, damage path with damage photos, before gallery and extra costs.
- The Claim Pack layout, evidence index and integrity record, and the conversation templates.

## AI tools used

- Hark, an AI assistant that routes to several large language models, was used under the entrant's direction for research, drafting and reviewing the Skill and proposal text, simulated judge and user reviews, and writing the synthetic test generator and scorer.
- An AI image generator, used through Hark, produced the synthetic item photos and room scenes used only for testing. One scene shows a generated adult from behind, with no face, to test the "person visible" rule; no real person appears.
- No AI-generated content contains real personal data.
