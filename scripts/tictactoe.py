"""Plays one move of the README tic-tac-toe game.

Called by .github/workflows/tictactoe.yml when someone opens an issue titled
"ttt|<square>". The player is X, the bot is O. The board, score and recent
players live in game/state.json; the board is drawn between the GAME markers
in README.md. Prints a short reply for the issue comment.
"""
import json, os, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / "game" / "state.json"
README = ROOT / "README.md"
REPO = os.environ.get("REPO", "amanetize/amanetize")
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
EMPTY = {"board": [" "]*9, "score": {"you": 0, "bot": 0, "draw": 0}, "recent": []}

def winner(b):
    for a, c, d in LINES:
        if b[a] != " " and b[a] == b[c] == b[d]:
            return b[a]
    return "draw" if " " not in b else None

def bot_move(b, rng):
    free = [i for i in range(9) if b[i] == " "]
    for mark in ("O", "X"):  # win if it can, else block
        for i in free:
            t = b[:]; t[i] = mark
            if winner(t) == mark:
                return i
    if 4 in free:
        return 4
    corners = [i for i in (0, 2, 6, 8) if i in free]
    return rng.choice(corners or free)

def render(state):
    b = state["board"]; s = state["score"]
    cell = lambda i: {"X": "❌", "O": "⭕"}.get(b[i]) or (
        f'<a href="https://github.com/{REPO}/issues/new?title=ttt%7C{i}&body=Press+Create+to+play+this+square.">⬜</a>')
    td = lambda i: f'<td align="center" width="64" height="64">{cell(i)}</td>'
    rows = ["<table>"] + ["<tr>" + "".join(td(r*3+c) for c in range(3)) + "</tr>" for r in range(3)] + ["</table>"]
    recent = ", ".join(f"@{u}" for u in state["recent"]) or "nobody yet"
    return "\n".join(rows + ["", f"Score so far: you all {s['you']}, bot {s['bot']}, draws {s['draw']}. Last players: {recent}."])

def write_readme(state):
    text = README.read_text()
    new = re.sub(r"(<!-- GAME:START -->).*?(<!-- GAME:END -->)",
                 lambda m: f"{m.group(1)}\n{render(state)}\n{m.group(2)}", text, flags=re.S)
    README.write_text(new)

def main():
    title = os.environ.get("ISSUE_TITLE", "")
    user = os.environ.get("ISSUE_USER", "someone")
    state = json.loads(STATE.read_text()) if STATE.exists() else json.loads(json.dumps(EMPTY))
    if title == "--render":
        write_readme(state); return
    m = re.fullmatch(r"ttt\|([0-8])", title.strip())
    if not m:
        print("That title isn't a move. Use the squares in the README to play."); return
    sq = int(m.group(1)); b = state["board"]
    if b[sq] != " ":
        print("That square is taken. Pick an empty one from the README."); return
    b[sq] = "X"; msg = f"You played square {sq + 1}."
    rng = random.Random(f"{user}-{sum(state['score'].values())}-{b}")
    result = winner(b)
    if not result:
        o = bot_move(b, rng); b[o] = "O"; msg += f" I played square {o + 1}."
        result = winner(b)
    if result:
        key = {"X": "you", "O": "bot", "draw": "draw"}[result]
        state["score"][key] += 1
        msg += {"you": " You won! New board is up.", "bot": " I won this one. New board is up.",
                "draw": " It's a draw. New board is up."}[key]
        state["board"] = [" "]*9
    state["recent"] = ([user] + [u for u in state["recent"] if u != user])[:5]
    STATE.write_text(json.dumps(state, indent=1))
    write_readme(state)
    print(msg)

if __name__ == "__main__":
    sys.exit(main())
