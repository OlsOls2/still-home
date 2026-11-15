# Homes: one NAS, one or more homes

Most users have one home, and Still Home never asks about labels for them. A home label is optional and exists so one NAS can keep separate inventories, for example for "Flat" and "Mum's house", or a main home and a holiday let.

## Default: a single home, no label

- Nothing is asked. Inventories live in `[home folder]/HomeInventory`, as in earlier versions, so an existing inventory keeps loading unchanged.
- Claim packs go in the Claims folder the user approves, by default `[home folder]/HomeInventory/Claims`, so each home keeps its claims beside its inventories (a labelled home uses `Still Home/[label]/Claims`).

## Adding a label

A label is created only when the user brings up another home ("also do Mum's house", "this is for the flat I rent out", "add another home"). Then:

1. Ask for a short label, pre-filled from their words: "Call this home "Mum's house"?" The label is the user's own word; it is never an address, and an address is never asked for.
2. The labelled home's folder is `[home folder]/Still Home/[label]/`, made with mkdir (parents true) as part of its first save, counted in the save prompts announced.
3. Its inventories are saved there (`home-inventory-YYYY-MM-DD` as usual) and its default Claims folder is `[home folder]/Still Home/[label]/Claims`.
4. The existing unlabelled inventory stays where it is and appears in choices as "Home (no label)". The Skill never moves, renames or copies it. If the user wants it labelled too, the next inventory for it is saved under `Still Home/[label]/`, and the old file is read as its previous inventory.

Label rules: up to 40 characters, letters, digits, spaces, apostrophes and hyphens; any other character (for example `/`) is replaced with a hyphen in the folder name and the label itself is kept as typed in the file's title.

## Choosing a home

- Step 0 and Step 9 look in `HomeInventory` and in each folder under `Still Home/`.
- One home found: used without a question.
- Several: one question, pre-filled with the home used last: "Which home? Flat / Mum's house / Home (no label)". An incident message that names the home ("Mum's house was burgled") answers it.

## What is kept per home

Each home has its own:

- inventory files, proof baseline and Proof Score;
- **home place** for the Possession Timeline ([possession-timeline.md](possession-timeline.md)). A photo taken at another of the user's homes is "elsewhere" for this one. Each home's place is confirmed once, by naming a photo, never a position;
- policy and Renewal Watch (a different insurer or policy per home is normal);
- Tonight Check and Proof Check ([tonight-check.md](tonight-check.md));
- Claims folder.

Shared across homes: the probe's `capabilities` results ([probe.md](probe.md)), which describe the NAS, not the home. A new labelled home copies them into its first inventory instead of re-running the probe.

The label appears in the inventory title ("# Home Inventory YYYY-MM-DD · Mum's house") and the record's `home` line ([inventory-record.md](inventory-record.md)). It is not written into the claim letter; the letter's address stays "[you add]".

## Owners and renters

Still Home works the same for both: the "Renter" preset adds coats, handbags, shoes and sports equipment ([inventory-record.md](inventory-record.md)), and the policy check quotes whatever the contents (US: personal property) policy says.

**Deferred, not built:** a renter's move-in and move-out condition record (dated photos of each room's condition for a deposit dispute). It is listed here so it is not mistaken for a feature. The Skill does not offer it; if asked, it says it is not part of this version and offers Room Recall or an inventory instead.
