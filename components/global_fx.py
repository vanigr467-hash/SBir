"""Invisible component: installs confetti, fireworks, music player, 'I love you' button
and the surprise counter into the main page (they follow you down the whole site)."""
import content as C
from utils import js, music_url, read_text
from .base import embed

GOALS = ["cake", "letter", "cards", "gallery", "wish", "gift", "dreams", "heart", "quiz"]


def render(stage: str, run: int):
    cfg = {"audio": music_url(), "goals": GOALS, "ily": C.ILY_BUTTON, "ilyMsgs": C.ILY_MESSAGES,
           "hiddenTitle": C.HIDDEN_TITLE, "hiddenMsg": C.HIDDEN_MESSAGE, "run": run, "stage": stage}
    html = ("<script>(function(){try{var P=window.parent,d=P.document;"
            "if(!P.__sirBoot){var s=d.createElement('script');s.textContent=" + js(read_text("scripts/parent.js")) +
            ";d.head.appendChild(s);}P.__sirBoot(" + js(cfg) + ");}catch(e){console.log('fx',e);}})();</script>")
    embed(html, 1)
