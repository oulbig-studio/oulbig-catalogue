#!/usr/bin/env python3
"""
OULBIG — Chatbot WhatsApp (API WhatsApp Cloud de Meta)
======================================================
Répond aux messages WhatsApp à partir du catalogue OULBIG (catalogue.json) :
radio, Hit Parade, nouveautés, podcasts, recherche de titres, liens.

Aucune dépendance : Python 3.9+ standard.

Variables d'environnement :
  WA_TOKEN            jeton d'accès WhatsApp Cloud API (obligatoire en mode serveur)
  WA_PHONE_NUMBER_ID  identifiant du numéro WhatsApp Business (obligatoire en mode serveur)
  WA_VERIFY_TOKEN     mot de passe libre, recopié dans Meta → Webhooks (obligatoire)
  WA_APP_SECRET       secret de l'app Meta : vérifie la signature des messages (recommandé)
  CATALOGUE_URL       défaut : https://oulbig-studio.github.io/oulbig-catalogue/catalogue.json
  PORT                défaut : 8080
  WA_API_VERSION      défaut : v21.0

Usage :
  python bot.py                 # serveur webhook (POST/GET /webhook, GET /health)
  python bot.py --cli           # discuter avec le bot dans le terminal (test, sans WhatsApp)
  python bot.py --cli --catalogue ../docs/catalogue.json
"""
import argparse, hashlib, hmac, json, os, re, sys, threading, time, unicodedata
import urllib.parse, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CATALOGUE_URL = os.environ.get(
    "CATALOGUE_URL", "https://oulbig-studio.github.io/oulbig-catalogue/catalogue.json")
API_VERSION = os.environ.get("WA_API_VERSION", "v21.0")
REFRESH_SECONDS = 3600
MAX_RESULTS = 5

LANG_NAMES = {"fr": "Français", "en": "English", "es": "Español", "ar": "العربية (Fusha)", "ma": "Darija"}
LANG_WORDS = {
    "fr": ["fr", "francais", "french"],
    "en": ["en", "anglais", "english", "eng"],
    "es": ["es", "espagnol", "espanol", "spanish"],
    "ar": ["ar", "arabe", "fusha", "fosha", "arabic", "العربية"],
    "ma": ["ma", "darija", "marocain", "dz", "الدارجة", "دارجة"],
}


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).lower()
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", s)).strip()


# ---------------------------------------------------------------- catalogue
class Catalogue:
    def __init__(self, source):
        self.source, self.data, self.loaded_at = source, None, 0
        self.lock = threading.Lock()

    def get(self):
        with self.lock:
            if self.data is None or time.time() - self.loaded_at > REFRESH_SECONDS:
                try:
                    if re.match(r"https?://", self.source):
                        req = urllib.request.Request(self.source, headers={"User-Agent": "oulbig-whatsapp-bot"})
                        with urllib.request.urlopen(req, timeout=20) as r:
                            self.data = json.loads(r.read().decode("utf-8"))
                    else:
                        with open(self.source, encoding="utf-8") as f:
                            self.data = json.load(f)
                    self.loaded_at = time.time()
                except Exception as e:  # on garde l'ancienne version si le chargement échoue
                    print(f"[catalogue] chargement impossible : {e}", file=sys.stderr)
                    if self.data is None:
                        self.data = {"items": [], "langs": {}, "links": {}}
            return self.data

    def by_id(self):
        return {i["id"]: i for i in self.get().get("items", [])}


# ---------------------------------------------------------------- réponses
def fmt_item(i, n=None):
    url = (i.get("youtube") or {}).get("url") or (i.get("spotify") or {}).get("url") or ""
    title = re.sub(r"\.(avi|mpg|m2p|mp4|mov)$", "", i.get("title", ""), flags=re.I)
    trend = {"up": " ⬆️", "down": " ⬇️", "new": " 🆕"}.get(i.get("trend", ""), "")
    head = f"{n}. " if n else "• "
    lang = LANG_NAMES.get(i.get("lang"), "")
    return f"{head}*{title}*{trend}\n   {lang}{' · ' + i['published'] if i.get('published') else ''}\n   {url}".rstrip()


def find_lang(words):
    for w in words:
        for code, keys in LANG_WORDS.items():
            if w in keys:
                return code
    return None


MENU = (
    "🎙️ *OULBIG Radio* — bienvenue !\n\n"
    "Écrivez un mot-clé :\n"
    "1️⃣ *radio* — écouter la radio en direct\n"
    "2️⃣ *hit* — le Hit Parade (ex. : _hit darija_)\n"
    "3️⃣ *nouveau* — les dernières sorties\n"
    "4️⃣ *podcast* — les émissions (ex. : _podcast fr_)\n"
    "5️⃣ *liens* — YouTube, Spotify, Instagram…\n"
    "🔎 ou tapez simplement le *nom d'une chanson*.\n\n"
    "Langues : fr · en · es · ar (fusha) · ma (darija)"
)


def reply(text, cat):
    data = cat.get()
    links = data.get("links", {})
    items = data.get("items", [])
    q = norm(text)
    words = q.split()
    lang = find_lang(words)
    first = words[0] if words else ""

    if not q or first in {"menu", "aide", "help", "bonjour", "salut", "hello", "hi", "salam", "slm", "hola", "start", "0"}:
        return MENU

    if first in {"1", "radio", "direct", "live", "ecouter"}:
        return (f"📻 *OULBIG Radio en direct* :\n{links.get('radio') or 'https://oulbig-studio.github.io/oulbig-catalogue/'}\n\n"
                f"☀️ Version jour : https://oulbig-studio.github.io/oulbig-catalogue/jour/\n"
                f"▶️ Émissions sur YouTube : {links.get('radio_youtube', links.get('youtube', ''))}")

    if first in {"2", "hit", "hits", "top", "classement", "hitparade"} or q.startswith("hit parade"):
        ids = cat.by_id()
        codes = [lang] if lang else list(data.get("langs", {}).keys())
        out = []
        for code in codes:
            hp = [ids[x] for x in data.get("langs", {}).get(code, {}).get("hit_parade", []) if x in ids]
            if hp:
                out.append(f"🏆 *Hit Parade {LANG_NAMES.get(code, code)}*\n" +
                           "\n".join(fmt_item(i, n) for n, i in enumerate(hp[: (10 if lang else 3)], 1)))
        if not out:
            return "Le Hit Parade n'est pas encore disponible. Tapez *menu*."
        tail = "" if lang else "\n\nPour le classement complet : _hit fr_, _hit darija_, _hit en_…"
        return "\n\n".join(out) + tail

    if first in {"3", "nouveau", "nouveaux", "nouveautes", "nouveaute", "new", "dernier", "derniers", "sorties"}:
        songs = [i for i in items if i.get("type") == "song" and (not lang or i.get("lang") == lang)]
        songs.sort(key=lambda i: i.get("published", ""), reverse=True)
        if not songs:
            return "Aucune chanson trouvée. Tapez *menu*."
        return "🆕 *Dernières sorties*\n" + "\n".join(fmt_item(i) for i in songs[:MAX_RESULTS])

    if first in {"4", "podcast", "podcasts", "emission", "emissions", "show"}:
        pods = [i for i in items if i.get("type") == "podcast" and (not lang or i.get("lang") == lang)]
        pods.sort(key=lambda i: i.get("published", ""), reverse=True)
        if not pods:
            return "Aucun podcast trouvé. Tapez *menu*."
        return "🎧 *Derniers podcasts*\n" + "\n".join(fmt_item(i) for i in pods[:MAX_RESULTS])

    if first in {"5", "liens", "lien", "links", "reseaux", "contact", "youtube", "spotify", "instagram", "facebook"}:
        labels = [("youtube", "YouTube"), ("spotify", "Spotify"), ("radio", "Radio"),
                  ("instagram", "Instagram"), ("facebook", "Facebook"), ("tiktok", "TikTok"), ("x", "X")]
        lines = [f"• {lab} : {links[k]}" for k, lab in labels if links.get(k)]
        return "🔗 *OULBIG partout*\n" + "\n".join(lines)

    # recherche libre dans les titres
    terms = [w for w in words if len(w) > 1 and not find_lang([w])] or words
    scored = []
    for i in items:
        t = norm(i.get("title", ""))
        hits = sum(1 for w in terms if w in t)
        if hits and (not lang or i.get("lang") == lang):
            scored.append((hits, i.get("type") == "song", (i.get("youtube") or {}).get("views", 0), i))
    scored.sort(key=lambda x: x[:3], reverse=True)
    if scored:
        return f"🔎 Résultats pour « {text.strip()} » :\n" + "\n".join(fmt_item(s[3]) for s in scored[:MAX_RESULTS])
    return f"Je n'ai rien trouvé pour « {text.strip()} » 🤔\n\n" + MENU


# ---------------------------------------------------------------- WhatsApp
def send_text(to, body):
    token, phone_id = os.environ.get("WA_TOKEN"), os.environ.get("WA_PHONE_NUMBER_ID")
    if not token or not phone_id:
        print(f"[envoi simulé → {to}]\n{body}\n")
        return
    payload = json.dumps({"messaging_product": "whatsapp", "to": to, "type": "text",
                          "text": {"body": body[:4096], "preview_url": True}}).encode()
    req = urllib.request.Request(f"https://graph.facebook.com/{API_VERSION}/{phone_id}/messages",
                                 data=payload, method="POST",
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=20).read()
    except urllib.error.HTTPError as e:
        print(f"[whatsapp] erreur {e.code} : {e.read().decode(errors='replace')}", file=sys.stderr)
    except Exception as e:
        print(f"[whatsapp] erreur : {e}", file=sys.stderr)


def extract_messages(payload):
    """Renvoie [(numéro, texte)] depuis une notification webhook WhatsApp."""
    out = []
    for entry in payload.get("entry", []):
        for change in entry.get("changes", []):
            for m in change.get("value", {}).get("messages", []) or []:
                t = m.get("type")
                if t == "text":
                    txt = m["text"].get("body", "")
                elif t == "interactive":
                    it = m.get("interactive", {})
                    txt = (it.get("button_reply") or it.get("list_reply") or {}).get("id", "")
                elif t == "button":
                    txt = m.get("button", {}).get("payload") or m.get("button", {}).get("text", "")
                else:
                    txt = "menu"  # image, audio, autocollant… → on renvoie le menu
                out.append((m.get("from"), txt))
    return out


def make_handler(cat):
    verify_token = os.environ.get("WA_VERIFY_TOKEN", "")
    app_secret = os.environ.get("WA_APP_SECRET", "")
    seen, seen_lock = {}, threading.Lock()  # dédoublonnage : Meta peut renvoyer une notification

    class Handler(BaseHTTPRequestHandler):
        def _send(self, code, body="", ctype="text/plain; charset=utf-8"):
            b = body.encode() if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            path, _, query = self.path.partition("?")
            if path == "/health":
                return self._send(200, "ok")
            if path == "/webhook":
                params = dict(urllib.parse.parse_qsl(query))
                if (verify_token and params.get("hub.mode") == "subscribe"
                        and hmac.compare_digest(params.get("hub.verify_token", ""), verify_token)):
                    return self._send(200, params.get("hub.challenge", ""))
                return self._send(403, "forbidden")
            self._send(404, "not found")

        def do_POST(self):
            if self.path.partition("?")[0] != "/webhook":
                return self._send(404, "not found")
            raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            if app_secret:
                expected = "sha256=" + hmac.new(app_secret.encode(), raw, hashlib.sha256).hexdigest()
                if not hmac.compare_digest(expected, self.headers.get("X-Hub-Signature-256", "")):
                    return self._send(401, "bad signature")
            try:
                payload = json.loads(raw or b"{}")
            except ValueError:
                return self._send(400, "bad json")
            self._send(200, "ok")  # répondre vite à Meta, traiter ensuite
            ids = [m.get("id") for e in payload.get("entry", []) for c in e.get("changes", [])
                   for m in c.get("value", {}).get("messages", []) or []]
            with seen_lock:
                now = time.time()
                for k in [k for k, t in seen.items() if now - t > 3600]:
                    del seen[k]
                if ids and all(i in seen for i in ids):
                    return
                for i in ids:
                    seen[i] = now
            for sender, txt in extract_messages(payload):
                threading.Thread(target=lambda s=sender, t=txt: send_text(s, reply(t, cat)), daemon=True).start()

        def log_message(self, fmt, *args):
            print("[http] " + fmt % args)

    return Handler


def main():
    ap = argparse.ArgumentParser(description="Chatbot WhatsApp OULBIG")
    ap.add_argument("--cli", action="store_true", help="tester le bot dans le terminal")
    ap.add_argument("--catalogue", default=CATALOGUE_URL, help="URL ou fichier catalogue.json")
    ap.add_argument("--port", type=int, default=int(os.environ.get("PORT", 8080)))
    a = ap.parse_args()
    cat = Catalogue(a.catalogue)

    if a.cli:
        print("Chatbot OULBIG — tapez un message (Ctrl+D pour quitter)\n")
        for line in sys.stdin:
            print(reply(line, cat), "\n")
        return

    if not os.environ.get("WA_VERIFY_TOKEN"):
        sys.exit("WA_VERIFY_TOKEN manquant (voir README.md)")
    if not os.environ.get("WA_APP_SECRET"):
        print("⚠️  WA_APP_SECRET absent : la signature des messages n'est pas vérifiée.", file=sys.stderr)
    cat.get()
    srv = ThreadingHTTPServer(("0.0.0.0", a.port), make_handler(cat))
    print(f"Chatbot OULBIG en écoute sur le port {a.port} (webhook : /webhook)")
    srv.serve_forever()


if __name__ == "__main__":
    main()
