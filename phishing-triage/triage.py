"""Score reported emails and suggest a response. It suggests actions; it never takes them."""
import re
import sys
from difflib import SequenceMatcher
from email import message_from_string
from email.utils import parseaddr
from pathlib import Path

TRUSTED = {"paywell.example", "company.example"}
URGENT = re.compile(r"suspended|today|immediately|urgent|bank details", re.I)
LINK = re.compile(r'<a href="https?://([^/"]+)[^"]*">(.*?)</a>', re.I | re.S)


def domain(header):
    return parseaddr(header or "")[1].rpartition("@")[2].lower()


def lookalike(name):
    """Close to a trusted domain without being one."""
    return next((t for t in sorted(TRUSTED) if name != t
                 and SequenceMatcher(None, name, t).ratio() > 0.85), None)


def check(raw):
    mail = message_from_string(raw)
    body = mail.get_payload()
    sender, reply = domain(mail["From"]), domain(mail["Reply-To"])
    found = []
    if lookalike(sender):
        found.append((4, f"{sender} looks like {lookalike(sender)}"))
    if reply and reply != sender:
        found.append((2, f"replies go to {reply}"))
    if "dmarc=pass" not in (mail["Authentication-Results"] or ""):
        found.append((1, "sender not proven by DMARC"))
    for real, text in LINK.findall(body):
        shown = re.search(r"https?://([^/\s<]+)", text)
        if shown and shown[1].lower() != real.lower():
            found.append((3, f"link shows {shown[1]} but opens {real}"))
    if URGENT.search(mail["Subject"] + " " + body):
        found.append((1, "pressure or payment wording"))
    return sum(points for points, _ in found), found


def decide(score):
    if score >= 6:
        return "quarantine every copy, block the domain, check who clicked"
    if score >= 2:
        return "send to an analyst"
    return "close and thank the reporter"


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "emails"
    for path in sorted(folder.glob("*.eml")):
        score, found = check(path.read_text(encoding="utf-8"))
        print(f"{path.name}: score {score}, {decide(score)}")
        for points, reason in found:
            print(f"  +{points} {reason}")
