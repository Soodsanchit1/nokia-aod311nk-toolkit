# NokiaODU - Nokia AOD311NK root & network toolkit

A colourful, guided toolkit for the **Nokia AOD311NK** ODU in a **single file**:

```
TR-369 / Oktopus  ->  SSH key  ->  SSH access  ->  permanent root
                  ->  superadmin web login  ->  network fast path
                  ->  other tools  ->  one-go stock reset
```

This repository contains **only the standalone script** and this guide. It has
no companion modules, no SSH private key, no passwords, no backups and no
firmware images. The root and network engines are embedded inside
`NokiaODU.py` and extracted to a private cache on first run.

> **Use only on hardware you own.** The toolkit changes root access, switch
> registers and boot persistence. Only the explicit stock reset is destructive;
> everything else is designed to be reversible.

**Credit: Sanchit Sood**

---

## 1. Quick start

```powershell
# 1. put your key beside the script (or pass --key)
#    oduroot_key is NOT in this repository
python NokiaODU.py

# shortcut on Windows
NokiaODU.cmd

# jump straight to one step
python NokiaODU.py 6

# print the exact command without running anything
python NokiaODU.py --dry-run 1

# point at a different ODU
python NokiaODU.py --host 192.168.0.2
python NokiaODU.py --set-host 192.168.0.2
```

Requirements:

* Windows 10/11 with PowerShell 5+ (tested);
* Python 3.10+ for the `.py` (the optional `.exe` needs none);
* OpenSSH client (`ssh`, `scp`) on `PATH`;
* ODU reachable at `192.168.0.1` over Ethernet or WiFi;
* root SSH enabled by steps 2-3 of the flow.

Key resolution order:

```
--key  ->  saved config  ->  oduroot_key beside the script
```

If a saved key path no longer exists, the local `oduroot_key` is used.

### Optional single-file exe

```powershell
pip install --user pyinstaller
python -m PyInstaller --onefile --console --name NokiaODU NokiaODU.py
.\dist\NokiaODU.exe
```

The exe re-enters itself for its internal modules, so delegation works without
a Python install. Put `oduroot_key` beside the exe or pass `--key`.

---

## 2. Safety contract

The toolkit deliberately does **not**:

* flash firmware (`fwswitch` is opt-in and asks every time);
* touch `mtd2` / `mtd33`;
* restart `ipacm.service`;
* set the ODU WAN service **"VLAN id"**;
* change APN, SIM, band or IMSI settings.

Prompts that always ask, even with `--yes`:

* purge / uninstall;
* revert offload;
* factory reset (the stock reset requires typing `STOCK`);
* firmware switch;
* SSH key rotation;
* superadmin removal.

Secrets are redacted from `--dry-run` output. Passwords are never written to
the config file.

---

## 3. The guided flow

| Step | What it does |
|---|---|
| 1 | TR-369 / Oktopus (MQTT) one-click setup, no SSH |
| 2 | Inject / rotate the SSH key |
| 3 | Verify SSH, ports, rescue path, password change |
| 4 | Permanent root and layout |
| 5 | Superadmin web login |
| 6 | Network fast path, NIC, VLAN, routing, persistence, radio, bench |
| 7 | Status, signal, radio, speed, boot log, MQTT, firmware, shell |
| 8 | **Restore to stock**: purge every toolkit change, then deep factory reset |
| A | Set / remember the ODU IP or hostname |
| S | Device snapshot |
| G | Guided wizard for steps 1-5 |
| H | Help / about |

Every step panel has a visible **Back** row (`0`), and every sub-prompt accepts
`b` / `back` / `q` to return.

---

## 4. Step 6 - network menu

Health first, then ports, then persistence, then test/deploy:

```
1  Network snapshot            offload + doors + radio
2  Doctor                      problems + exact fix
3  Fast path: BOTH ports       recommended
4  Fast path: LAN1 only        LAN2 stays stock
5  Fast path: LAN2 only        LAN1 stays stock
6  Port / kernel state         read-only
7  Revert offload              stock switch state
8  NIC offloads                show / on / off / persist
9  VLAN 1999                   show / clear / restore
10 Route to ODU                show / fix
11 Persistence                 status / install / remove / offload
12 Boot guard                  status / reset / off
13 Web UI fix                  status / fix
14 Cellular WAN                status / sim / retry / log
15 Bench throughput            pc / odu / both
16 Load pump module            kernel-checked
17 Full deploy                 scripts + module + apply
0  Back
```

---

## 5. Kernel-aware fast path

The RTL8367C switch register `0x7AA` (accept-frame-type) is **two bits per
port**. Stock `0x14` marks both LAN ports tagged-only, which is why a router on
LAN2 could not pass untagged traffic.

| Mode | `0x7AA` | Result |
|---|---|---|
| BOTH (recommended) | `0x0` | LAN1 + LAN2 accept tagged and untagged |
| LAN1 only | `0x10` | LAN1 fast, LAN2 stays stock |
| LAN2 only | `0x04` | LAN2 fast, LAN1 stays stock |
| stock | `0x14` | both tagged-only (vendor state) |

Single-port modes are **runtime-only**: boot persistence restores BOTH.

### Why the tool reads the kernel first

Only the optional pump module is kernel-dependent. The `0x7AA` / `0x2E`
switch fix is not. Before writing anything, step 6 reads `uname -r` and the
module vermagic:

| Running kernel vs module | What runs |
|---|---|
| module already loaded | switch + bridge + pump |
| vermagic matches | switch + bridge + pump |
| vermagic differs / module missing | switch + bridge only |

`doctor` treats a vermagic mismatch as a **note**, not a fault:

```
pump not loaded: module built for 5.4.289, running 5.4.281
(switch/bridge fix still active; performance lower)
```

Live example on the reference unit:

```
kernel      : 5.4.281
pump module : loaded  (vermagic 5.4.281)
fast path   : FULL - switch + bridge + pump
register 0x7AA = 0x0
port 0  CPU eth0  accept any (untagged + tagged)
port 1  LAN1      accept any (untagged + tagged)
port 2  LAN2      accept any (untagged + tagged)
register 0x2E  = 0x4c90
```

Read-only check any time:

```powershell
python NokiaODU.py 6      # then option 6
```

---

## 6. Commands

### Guided tool

```powershell
python NokiaODU.py                       # menu
python NokiaODU.py 1-7                   # jump to one step
python NokiaODU.py --host 192.168.0.1    # override ODU address
python NokiaODU.py --set-host 192.168.0.2
python NokiaODU.py --key .\oduroot_key doctor
python NokiaODU.py --dry-run 8           # show purge + factory reset
python NokiaODU.py --no-color --ascii    # plain console / CI
python NokiaODU.py --version
```

### Passthrough

Common network and root commands can be used directly:

```powershell
python NokiaODU.py net
python NokiaODU.py doctor
python NokiaODU.py nic show
python NokiaODU.py persist status
python NokiaODU.py bench both
python NokiaODU.py wan status

python NokiaODU.py status
python NokiaODU.py apply --persist
python NokiaODU.py load
python NokiaODU.py speed
python NokiaODU.py exec "ip -4 addr show bridge0"
```

Global colour flags: `--no-color` / `--color never` / `--ascii`.

---

## 7. Configuration

`nokiaodu.json` is created by `--set-host` or menu option `A`:

```json
{
  "host": "192.168.0.1",
  "key": "D:\\path\\oduroot_key"
}
```

It stores **only** the address and key path, never passwords. Delete it to
return to defaults. The file is git-ignored.

---

## 8. What happens on first run

`NokiaODU.py` contains the root and network engines as compressed, embedded
payloads. On first use it writes them to:

```
%LOCALAPPDATA%\NokiaODU\scripts-<hash>\
```

The hash covers every embedded payload, so a new build never mixes stale
copies. Nothing is installed system-wide. Delete that folder to force a clean
extraction.

---

## 9. Troubleshooting

**`no SSH key at ...`**
Put `oduroot_key` beside the script or pass `--key`. Complete step 2 first.

**MQTT `Error_BrokerUnreachable`**
No broker is listening at the configured address (default port 1883). Start a
broker, pass `--broker`, or leave TR-369 disabled. Steps 2-8 do not need MQTT.

**Cellular looks slow**
Check the radio, not the tool: `python NokiaODU.py wan status`. RSRP around
-105 dBm or worse is radio-limited; Rank 1-2 caps throughput.

**LAN drops for ~15-20 s**
Expected during `vlan clear` / `bounce` / NIC restart: the adapter restarts and
the ODU re-learns the untagged client. The helper auto-rolls back if the ODU
does not come back.

**Single-port mode disappeared after reboot**
By design. Boot persistence restores BOTH ports; re-apply LAN1-only or
LAN2-only after a reboot if you need it.

**PC route hijacked by WiFi**
`python NokiaODU.py route show` then `route fix` (elevated) drops a conflicting
`192.168.0.0/24` route and prefers the direct Ethernet path.

**Doctor reports a missing persistence layer**
Run `python NokiaODU.py persist install` once after upgrading.

---

## 10. Reversibility and stock reset

Runtime changes are reversible with:

```powershell
python NokiaODU.py revert --yes
python NokiaODU.py persist remove
```

`8 Restore ODU to stock` performs a **two-stage** reset:

1. `purge` - stops/disables the toolkit services, reverts the offload, removes
   persistent files, boot hooks, injected keys, and superadmin/reset web
   logins, and writes a backup archive on the PC;
2. **deep factory reset** - erases the device configuration and reboots.

The reset requires typing `STOCK`. After the purge stage Ethernet may drop, so
finish the factory reset over the router/WiFi path. Backups stay on the PC and
are git-ignored.

---

## 11. Security notes

* Never commit `oduroot_key`, `id_rsa*`, `*.pem`, backups, dumps or the local
  config; `.gitignore` already excludes them.
* Rotate any credential pasted into a chat, ticket or shell history. Treat the
  SSH key as a password.
* Review `git status` before every commit and keep the ignore rules intact.

---

**Credit: Sanchit Sood**
