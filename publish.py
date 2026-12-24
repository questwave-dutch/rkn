"""Explicit, outbound-only status. No requests to FPP or other local services."""
import getpass
import http.client
import json
import os
from pathlib import Path
import re
import ssl
import sys
import urllib.parse

CFG=Path("/var/lib/rklights-link/status.json")


def address(value):
    url=urllib.parse.urlsplit(value)
    if (url.scheme!="https" or not url.hostname or url.username or url.password or url.path not in ("","/")
        or url.fragment or url.query or url.port not in (443,8443,None)
        or not re.fullmatch(r"[a-z0-9.-]+",url.hostname)):
        raise ValueError("Gebruik het HTTPS-adres van de community.")
    return url


def send(cfg,action):
    if action not in ("start","stop"):
        raise ValueError()
    host=address(cfg["site"])
    ctx=ssl.create_default_context(cafile=cfg.get("ca") or None)
    ctx.minimum_version=ssl.TLSVersion.TLSv1_3
    conn=http.client.HTTPSConnection(host.hostname,host.port or 443,context=ctx,timeout=4)
    try:
        conn.request("POST","/status/v1",json.dumps({"minutes":cfg["minutes"] if action=="start" else 0}),
                     {"Authorization":"Bearer "+cfg["token"],"Content-Type":"application/json"})
        if conn.getresponse().status!=204:
            raise ValueError()
    finally:
        conn.close()


if __name__=="__main__":
    try:
        action=sys.argv[1]
        if action=="setup":
            site=input("HTTPS-adres van RK Light Shows • ").strip()
            address(site)
            ca=input("Absoluut pad eigen publieke CA of Enter voor publiek certificaat • ").strip()
            if ca and (not os.path.isabs(ca) or not os.path.isfile(ca)):
                raise ValueError()
            duration=int(input("Duur in minuten (1–240) • "))
            token=getpass.getpass("Persoonlijke statuscode • ").strip()
            if not 1<=duration<=240 or not re.fullmatch("[a-zA-Z0-9_-]{48}",token):
                raise ValueError()
            os.umask(0o077)
            tmp=CFG.with_suffix(".tmp")
            tmp.write_text(json.dumps(dict(site=site,ca=ca,minutes=duration,token=token)))
            tmp.replace(CFG)
            print("Ingesteld. Nog geen status verzonden.")
        else:
            send(json.loads(CFG.read_text()),action)
    except Exception:
        print("Geen status geplaatst. Controleer certificaat, adres, duur en statuscode.",file=sys.stderr)
        sys.exit(1)
