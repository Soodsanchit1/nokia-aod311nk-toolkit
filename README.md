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

> **Disclaimer - ISP-owned equipment.** The Nokia AOD311NK ODU may be the
> property of your internet service provider (ISP). Rooting, modifying, or
> reconfiguring ISP-owned hardware may breach your service agreement, warranty,
> or local law. You are solely liable for any damage, service disruption,
> account action, or legal consequence. Use this toolkit only on hardware you
> own or have explicit permission to modify. No warranty; use at your own risk.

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

# fresh-ODU door (VLAN 1999 -> VLAN 0)
python NokiaODU.py f

# the tool relaunches itself as administrator (one UAC prompt) so NIC/VLAN
# changes need no second prompt; add --no-elevate to stay unelevated
python NokiaODU.py --no-elevate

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
| 8 | **Restore to stock**: pre-fix switch values, purge, deep factory reset |
| A | Set / remember the ODU IP or hostname |
| F | Fresh-ODU door: VLAN 1999 tagged -> VLAN 0 untagged |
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

## 4b. Fresh ODU: VLAN 1999 -> VLAN 0

A stock ODU is **not** reachable on an untagged port. The factory switch state is
`0x7AA=0x14` (both LAN ports tagged-only), so the only door in is **VLAN 1999
tagged**. After the fast path both ports accept untagged traffic and the PC must
move to **VLAN 0**.

The tool now handles both doors explicitly and prompts at each transition:

| Situation | PC NIC | ODU | What the tool does |
|---|---|---|---|
| Fresh / reset ODU | VLAN 1999, priority 3 | `0x7AA=0x14` | `F` detects the tag, confirms the door, sends you to step 2 |
| No answer at all | VLAN 0 | unknown | step 6 / step 2 offer the fresh-ODU guide |
| After fast path | VLAN 1999 | `0x7AA=0x0` | offers to switch the PC to VLAN 0 (~15 s drop) |
| Stock reset | switches back to 1999 | pre-fix values | retags the PC before the deep reset |

```powershell
python NokiaODU.py f        # or menu -> F
```

The panel shows the detected adapter, its current `RegVlanid`, and the order:

```
stock door (1999 tagged)  ->  bootstrap key  ->  root  ->  offload both
                          ->  PC moves to VLAN 0  ->  untagged fast path
```

Notes:

* The tag is read from the adapter itself (`RegVlanid`, `*PriorityVlanTag`), not
  assumed from a saved file.
* Setting the VLAN restarts the adapter, so the LAN drops for ~15-20 s. The
  helper auto-rolls back if the ODU does not come back.
* The ODU stays reachable on 1999 even after the fast path, so the tagged door
  is always a fallback if the untagged client misbehaves.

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

### The pre-fix snapshot

The tool does not guess the "before" state. On the first apply the root engine
writes the values it found to `/systemrw/offload/orig-regs`; `8 Restore to stock`
copies that pair to the PC (`odu_prefix_regs.json`) **before** the purge deletes
it, then writes it back and verifies the read-back:

```
this unit, before any fix:   0x7AA=0x14   0x2E=0x4c80
after the fast path:         0x7AA=0x0    0x2E=0x4c90
```

`0x2E` is **OR-ed**, not overwritten: this unit boots with `0x4c80`, and a fixed
`0x4890` write would clear bits the vendor set. That is why the generic
`0x7AA=0x10 / 0x2E=0x4890` constants from other builds are not forced here -
`0x10` is only the intentional LAN1-only mode (`0x04` is LAN2-only).

If SSH is already gone, the reset falls back to `0x14 / 0x4c80`, which is the
vendor stock pair, and says so in the panel.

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
python NokiaODU.py --dry-run 8           # show the four reset stages
python NokiaODU.py f                     # fresh-ODU VLAN 1999 guide
python NokiaODU.py --no-elevate 6        # do not ask for admin rights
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

**The LAN looks dead for a minute after every reboot (expected)**
The switch register is volatile: on boot the stock stack restores the tagged
`0x7AA=0x14` / `0x2E=0x4c80` pair, so an untagged NIC gets no DHCP/HTTP until the
boot watcher re-applies the fix. The timeline is roughly:

| After boot | What happens |
|---|---|
| 0 – ~40 s | vendor stack brings up `eth0.1999`, `bridge0`, `sshd :22` (tagged door only) |
| +30 s | watcher writes `0x7AA=0x0`, `0x2E=0x4c90`, loads the pump (~15 s) |
| +~20 s | untagged door answers; the watcher bounces once per new client |

Nothing is broken during that window, and no manual step is needed. To skip the
wait, reach the ODU on the tagged door instead:

```powershell
python NokiaODU.py f            # PC NIC -> VLAN 1999, then revert
```

The post-stock delay is `OFFLOAD_DELAY` (default **30** seconds in
`/systemrw/offload/offload-boot.sh`; it was 120). Lowering it shortens the
window at the cost of less settling time for the vendor stack; raising it is
safer on a slow modem attach. Only the first ~40 s (topology wait) is not
tunable — the watcher refuses to touch the switch until `eth0.1999` is on
`bridge0` and `sshd :22` listens, so it cannot fight the stock boot.

**ODU reboots every few minutes and the web UI says "Not connected"**
A hard reset (PMIC PON `HARD_RESET`) rather than a clean reboot, usually with
`rmnet_data0` gone and the LAN dropping. On some units the optional pump module
(`aod_dbpump.ko`) triggers this on the modem/PS_HOLD path. The switch + bridge
fast path does not need it:

```sh
# root shell on the ODU
A=/systemrw/offload
mv -f $A/aod_dbpump.ko $A/aod_dbpump.ko.disabled
rmmod aod_dbpump
/usr/sbin/switch reg w 1962 0      # 0x7AA
/usr/sbin/switch reg w 46 19600    # 0x2E = 0x4c90
```

The boot watcher then reports the pump as missing and leaves the switch/bridge
fix in place. To go back to the full data-pump build, rename the file back and
re-run `offload both`. Confirm the reset loop is gone by watching
`cat /proc/uptime` for ten minutes.

The dashboard's "Service" line is honest when `rmnet_data0` is absent: the
cellular bearer really is down and comes back once the modem attaches after a
clean boot. Check with `python NokiaODU.py status` rather than the label.

**SSH is refused after a reset/reboot ("permission denied")**
The unit is trusting a different key (an older bootstrap). Re-inject yours with
the working web password:

```powershell
python NokiaODU.py --web-pass '...' 2      # option 1: bootstrap via web injection
```

The web login may also flip back to the toolkit alias after a boot, because the
WebAccount keep hook re-applies it; the stock label password then stops working
until the hook is removed.

---

## 10. Reversibility and stock reset

Runtime changes are reversible with:

```powershell
python NokiaODU.py revert --yes
python NokiaODU.py persist remove
```

`8 Restore ODU to stock` performs a **four-stage** reset:

1. **pre-fix switch values** - reads `/systemrw/offload/orig-regs` while SSH is
   still up, saves it to `odu_prefix_regs.json`, writes the pair back and
   verifies it (`0x7AA=0x14  0x2E=0x4c80` on the reference unit);
2. `purge` - stops/disables the toolkit services, removes persistent files,
   boot hooks, injected keys, and superadmin/reset web logins, and writes a
   backup archive on the PC;
3. **PC back to VLAN 1999** - the device is tagged-only again, so the NIC is
   retagged before the reset or the ODU would disappear;
4. **deep factory reset** - erases the configuration and reboots.

The reset requires typing `STOCK`. Everything is reversible up to stage 4;
after the reboot the unit is a fresh ODU and the flow starts again at step 2.
Backups and the snapshot stay on the PC and are git-ignored.

---

## 11. Security notes

* Never commit `oduroot_key`, `id_rsa*`, `*.pem`, backups, dumps or the local
  config; `.gitignore` already excludes them.
* Rotate any credential pasted into a chat, ticket or shell history. Treat the
  SSH key as a password.
* Review `git status` before every commit and keep the ignore rules intact.

---

**Credit: Sanchit Sood**
