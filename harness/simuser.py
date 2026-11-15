"""Simulated user (Sam) for live harness runs. Synthetic only.

Replaces the fixed scripted reply list, which ran out or answered questions the Skill never asked. A cheap chat model
plays Sam from the scenario's `persona`: who Sam is, the goal, the exact answers Sam gives when asked, and when Sam is
done. Sam sees only the chat (Sam and Still Home lines), never the Skill, tools or results, so Sam can not echo Skill
wording it was not shown. Sam may use reply words Still Home itself offered ("all ok", "yes, save", "stop here").
The run ends when Sam says <<DONE>> or the turn budget is spent; both are recorded in the report."""
import re

DONE = "<<DONE>>"

SYSTEM = """You are role-playing Sam, a person chatting with "Still Home", an assistant on their home NAS. You are the
USER, not the assistant. Stay in character.

Who you are: {who}
Your goal in this chat: {goal}

What you know (use these exact answers WHEN Still Home asks about the subject; never volunteer them unprompted):
{facts}

Rules:
- Reply as Sam in at most 2 short sentences of plain everyday words. No lists, no markdown.
- Answer only what Still Home just asked. If it asked several things, answer all of them briefly from what you know.
- If Still Home offers reply words (for example "all ok", "yes, save", "stop here", "more", numbers to tick), use them when they fit your goal.
- If Still Home says it is doing something and asks you nothing, reply "ok, go ahead".
- If Still Home asks something you have no answer for above, say you don't know or "you choose".
- Never tell Still Home how to do its job, which steps, tools, files or searches to use, and never mention a feature or file it has not mentioned.
- Never invent facts about your home, items, dates or documents beyond the list above.
- {done_when} When that has happened, or Still Home has clearly stopped helping, reply exactly {done} and nothing else."""


class SimUser:
    def __init__(self, persona, model, max_turns=14):
        self.p, self.model, self.max_turns = persona, model, max_turns
        self.turns, self.usage = 0, {"prompt_tokens": 0, "completion_tokens": 0, "calls": 0}

    def opening(self):
        return self.p["opening"]

    def _system(self):
        facts = "\n".join(f"- {f}" for f in self.p.get("facts", [])) or "- (nothing beyond your opening message)"
        return SYSTEM.format(who=self.p.get("who", "a UK homeowner with a UGREEN NAS"), goal=self.p["goal"], facts=facts,
                             done_when=self.p.get("done_when", "Your goal is complete."), done=DONE)

    def reply(self, chat):
        """chat: list of (speaker, text), speaker 'Sam' or 'Still Home'. Returns Sam's next message, or None when done."""
        if self.turns >= self.max_turns:
            return None
        msgs = [{"role": "system", "content": self._system()}]
        # From Sam's side: Still Home's messages are the "user" turns, Sam's are the "assistant" turns.
        for who, text in chat[-16:]:
            msgs.append({"role": "assistant" if who == "Sam" else "user", "content": text[:6000]})
        if msgs[-1]["role"] != "user":
            msgs.append({"role": "user", "content": "(Still Home is waiting for you.)"})
        r = self.model.chat("user", msgs, None, max_out=200)
        u = r.get("usage") or {}
        self.usage["prompt_tokens"] += u.get("prompt_tokens", 0)
        self.usage["completion_tokens"] += u.get("completion_tokens", 0)
        self.usage["calls"] += 1
        text = (r.get("content") or "").strip().strip('"')
        if not text or DONE in text:
            return None
        self.turns += 1
        return re.sub(r"\s+", " ", text)[:400]
