import json
from pathlib import Path

from .state import ROOT

BASE = "https://www.googleapis.com/auth/"
SCOPES = {"read": ["youtube.readonly"], "analytics": ["youtube.readonly", "yt-analytics.readonly"],
          "upload": ["youtube.readonly", "youtube.upload"], "schedule": ["youtube.force-ssl"]}


class ReauthorizationRequired(ValueError):
    """Safe message for the owner; never include Google's raw response."""


def credentials(profile, cid, *, interactive=False, client=None):
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from keyring.backends.Windows import WinVaultKeyring

    vault = WinVaultKeyring()
    vault_name, scopes = "MMO-YouTube/" + cid, [BASE + s for s in SCOPES[profile]]
    raw = vault.get_password(vault_name, profile)
    if interactive:
        path = Path(client).resolve(strict=True)
        if path.is_relative_to(ROOT):
            raise ValueError("Store desktop client outside Git")
        app = json.loads(path.read_text(encoding="utf-8-sig"))["installed"]
        if app["auth_uri"] != "https://accounts.google.com/o/oauth2/auth" or app["token_uri"] != "https://oauth2.googleapis.com/token":
            raise ValueError("Expected Google Desktop OAuth endpoints")
        flow = InstalledAppFlow.from_client_config({"installed": app}, scopes, autogenerate_code_verifier=True)
        cred = flow.run_local_server(host="127.0.0.1", port=0, authorization_prompt_message=None,
                                    prompt="consent", timeout_seconds=300)
    elif raw:
        stored = json.loads(raw)
        if set(stored.get("scopes", [])) != set(scopes):
            raise ValueError("Unexpected stored scopes")
        cred = Credentials.from_authorized_user_info(stored, scopes)
        if not cred.valid:
            try:
                cred.refresh(Request())
            except RefreshError as exc:
                if any(isinstance(arg, dict) and arg.get("error") == "invalid_grant"
                       for arg in exc.args):
                    raise ReauthorizationRequired(
                        f"Reauthorize profile {profile} with auth --profile {profile} --client <local-json>"
                    ) from None
                raise
    else:
        raise ValueError("Owner authorization required")
    if cred.granted_scopes is not None and set(cred.granted_scopes) != set(scopes):
        raise ValueError("Consent scopes do not match profile")
    if not cred.refresh_token:
        raise ValueError("Missing offline grant")
    if interactive:
        verify(service("youtube", cred), cid)
    # Store the refresh grant only. Omitting access token keeps the vault entry small.
    stored = json.loads(cred.to_json())
    for key in ("token", "expiry", "id_token"):
        stored.pop(key, None)
    vault.set_password(vault_name, profile, json.dumps(stored))
    return cred


def service(name, cred):
    from googleapiclient.discovery import build
    return build(name, "v2" if name == "youtubeAnalytics" else "v3", credentials=cred, cache_discovery=False)


def revoke(profile, cid):
    from urllib.parse import urlencode
    from urllib.request import urlopen
    from keyring.backends.Windows import WinVaultKeyring

    vault = WinVaultKeyring()
    name = "MMO-YouTube/" + cid
    raw = vault.get_password(name, profile)
    if raw:
        token = json.loads(raw)["refresh_token"]
        with urlopen("https://oauth2.googleapis.com/revoke",
                     data=urlencode({"token": token}).encode(), timeout=20) as response:
            if response.status != 200:
                raise ValueError("Revocation unconfirmed")
        vault.delete_password(name, profile)


def verify(yt, cid, *, details=False):
    parts = "id,snippet,contentDetails,statistics" if details else "id,snippet"
    items = yt.channels().list(part=parts, mine=True).execute()["items"]
    if len(items) != 1 or items[0]["id"] != cid:
        raise ValueError("Authorized channel does not match")
    return items[0]
