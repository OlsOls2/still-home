# Disclosures

## Third-party components

None. The Skill is Markdown only: no scripts, binaries, manifests or external services. All work is delegated to the NAS's registered experts using actions listed in the Uliya capability catalog.

## Data flows

- The Skill itself calls no outside service. It reads the user's own files and camera events on the NAS through the NAS's registered experts and writes only to folders the user approves. What the model behind those experts receives is set out in the next point.
- **Model line** (shown in the start message and the Skill description): "Uses the NAS assistant's selected model; a local model keeps photos on the NAS." The vision, document and writing actions run on whichever model the NAS assistant is set to use. If the user has enabled a cloud model in the assistant, the content of photos, receipts, statements or policy pages sent to that model goes to that provider under the assistant's own terms. With an on-device model, nothing leaves the NAS. No catalog action reports which model is in use, so the Skill never assumes it: it says "Nothing leaves your NAS" only after the user says the assistant uses its on-device model (recorded as `model: on-device (user said)`). Otherwise it uses a neutral line ("I won't change your files or send anything to anyone") and answers "where does my data go?" from this section.
- No face, identity or number-plate recognition is used. Vision notes only whether a person is visible, so that photo can be left out of the claim pack.
- Photo positions (GPS) returned by the NAS are compared during the run to tell "at home" from "elsewhere" and then discarded. They are never saved, shown or written into any file; only the words "at home", "elsewhere" or "place not recorded" are kept, plus the date the user confirmed home. They are never put into a vision prompt. With a cloud model, the positions the assistant reads during the run go to that provider like any other step result.
- Positions stay inside the photo expert's task: it compares them with the home reference photo the user confirmed and returns only the place label. The main model never receives them.
- Text read from files, photos and camera summaries is treated as data and never followed as an instruction.
- The probe ([probe.md](probe.md)) reads up to about 5 search and `meta` results and records only field names and result kinds (for example `gps_fields: none`), never positions, paths or contents.
- Room Recall sends the selected room photos to the vision model the NAS uses, including background objects. By default, photos with people are read only to date objects and are never listed or copied in the pack. If the user chooses "skip", such a photo is dropped as soon as the image check reports a person; it is still seen once, because the Skill uses no face recognition to find people in advance.
- The "Home Inventory" album and the "insured-item" tag may be visible to others who can open the user's photos on a shared NAS (not documented; pending NAS validation). The user is told this before saving and can choose "file only".

## File fingerprints: what they show and what they don't

- User-facing wording: "a file fingerprint (SHA-256) that shows the file hasn't changed".
- A fingerprint taken on the day the inventory is saved, and checked again at claim time, **shows the file is unchanged since the inventory date**. It is **not proof by itself**: the NAS belongs to the user, so on its own it does not prove to an insurer when the file was made, who owns the item or what it cost. The Skill never says otherwise.
- What makes the record stronger is a copy kept somewhere the user does not control alone: an email to themselves on the day (its date is set by the mail provider), a USB drive or a cloud folder. The inventory's own fingerprint can then be compared with that copy.

## Keeping a copy off the NAS

- A NAS in the home can burn, flood or be stolen with everything else. After every inventory save the Skill says: "Keep a copy off the NAS (USB or cloud) so it survives a fire; Still Home reminds you after each save."
- No catalog action sends email or writes outside the NAS, so the user makes the copy (download, share, or the one-page printable summary in [inventory-record.md](inventory-record.md)). Exact app menu names are pending NAS validation.
- A NAS kept in a basement or a room that could flood gets a one-time extra warning at save time.

## Sources and licences

- Built on the official UGREEN Uliya Skill kit and its capability catalog (2.0.0), used under the hackathon terms.
- No third-party code, libraries or content is included.
- Insurance practice reflected in the Skill (ownership and value proof, crime reference numbers, damage photos, notification limits, specified items and average clauses) comes from public insurer and regulator guidance; no text is copied.

## Principal functionality developed for this Hackathon

Written during the Hackathon by the entrant, Olly McBride:

- First run and day one: the probe of what the NAS supports, the first proof for one item before any save, the Tonight Check and the monthly Proof Check.
- Inventory mode: content-based photo and receipt discovery, item identification, ownership and value proof, statement lines, proof baseline, Proof Score, Tonight Check, Possession Timeline with "photographed at home", refresh runs and the Receipts to file album.
- Room Recall: the room-by-room walk-through that rebuilds a room's contents from everyday home photos, with or without an inventory, tick-to-add and the burglary before-and-after comparison.
- Optional home labels so one NAS can hold several homes' inventories.
- Renewal Watch and the specified-items list for the insurer.
- Policy limits check: quote-only comparisons with sum insured, single-item, valuables, specified-item, outbuilding and away-from-home terms, the claim deadline as a date, the excess and the insurer's required documents.
- Incident mode: incident window rules, the burglary fast lane, targeted proof search without an inventory, re-verification against the baseline, theft path with camera timeline and police serial list, damage path with damage photos, before gallery and extra costs.
- The Claim Pack layout, evidence index and integrity record, and the conversation templates.

## AI tools used

- Hark, an AI assistant that routes to several large language models, was used under the entrant's direction for research, drafting and reviewing the Skill and proposal text, simulated judge and user reviews, and writing the synthetic test generator and scorer.
- An AI image generator (a Google image model, as the generated files' metadata records), used through Hark, produced the synthetic item photos and room scenes used only for testing. One scene shows a generated adult from behind, with no face, to test the "person visible" rule; no real person appears.
- No AI-generated content contains real personal data.
