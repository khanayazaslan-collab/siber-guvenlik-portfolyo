"""Offline phishing triage: inspects text only; never fetches URLs or resolves hosts."""
import argparse
from email import policy
from email.parser import BytesParser
from pathlib import Path
import re
from urllib.parse import urlsplit

URL_RE = re.compile(r"https?://[^\s<>\"']+", re.I)
SUSPICIOUS_WORDS = ("verify", "urgent", "password", "suspended", "invoice", "ödeme", "acil", "şifre")

def analyze(text: str) -> dict:
    urls = URL_RE.findall(text)
    hosts = []
    for url in urls:
        try:
            host = urlsplit(url).hostname or ""
            if host and host not in hosts:
                hosts.append(host)
        except ValueError:
            pass
    lower = text.lower()
    return {
        "url_count": len(urls),
        "hosts": hosts,
        "signals": [
            *( ["Urgency or credential language"] if any(w in lower for w in SUSPICIOUS_WORDS) else [] ),
            *( ["URL uses an IP address"] if any(re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", h) for h in hosts) else [] ),
            *( ["URL contains an @ sign"] if any("@" in u for u in urls) else [] ),
        ],
        "note": "Heuristic triage only. Do not open links; verify through a trusted channel.",
    }

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", nargs="?", help="Local .eml or text file")
    ap.add_argument("--text", help="Analyze supplied text")
    args = ap.parse_args()
    if args.text is not None:
        content = args.text
    elif args.file:
        path = Path(args.file)
        raw = path.read_bytes()
        if path.suffix.lower() == ".eml":
            msg = BytesParser(policy=policy.default).parsebytes(raw)
            content = "\n".join(f"{k}: {v}" for k, v in msg.items()) + "\n" + str(msg.get_body(preferencelist=("plain",)).get_content() if msg.get_body(preferencelist=("plain",)) else "")
        else:
            content = raw.decode("utf-8", errors="replace")
    else:
        ap.error("Provide a local file or --text")
    result = analyze(content)
    print("Phishing triage (heuristic)")
    print(f"URLs: {result['url_count']}")
    print("Hosts: " + (", ".join(result["hosts"]) or "none"))
    print("Signals: " + (", ".join(result["signals"]) or "none detected"))
    print(result["note"])

if __name__ == "__main__":
    main()
