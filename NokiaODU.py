#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
NokiaODU - a colourful, guided toolkit for the Nokia AOD311NK.

One file, no companion scripts. The root and network modules are embedded and
extracted to a private cache on first run.

Flow:
  1  Configure TR-369 / Oktopus (MQTT)
  2  Inject SSH key
  3  SSH access
  4  Permanent root
  5  Superadmin web login
  6  Network scripts (fast path, NIC, VLAN, persistence, radio)
  7  Other tools
  8  Restore the ODU to stock (purge + deep factory reset)
  A  Set the ODU IP / hostname

Safety:
  * nothing here flashes firmware or touches mtd2 / mtd33;
  * the WAN service "VLAN id" is never changed (that is the cellular APN tag);
  * destructive actions (purge, factory reset, firmware switch) require an
    explicit confirmation; the stock reset needs STOCK typed in full;
  * --dry-run prints the exact underlying command instead of running it.

Usage:
  python NokiaODU.py
  python NokiaODU.py 1              # open one step directly
  python NokiaODU.py --host 192.168.0.1 --web-pass '...' 3
  python NokiaODU.py --dry-run 1
  python NokiaODU.py doctor

Disclaimer:
  This toolkit is provided for educational and authorized use only.
  The AOD311NK ODU may be the property of your internet service provider
  (ISP). Rooting, modifying, or reconfiguring ISP-owned equipment may
  breach your service agreement, warranty, or local law. You are solely
  liable for any damage, service disruption, account action, or legal
  consequence. Use only on hardware you own or have explicit permission
  to modify. No warranty; use at your own risk.

Credits:
  Sanchit Sood
  GitHub:  Soodsanchit1 (https://github.com/Soodsanchit1)
  Discord: bossbaby0107
"""

from __future__ import annotations

import argparse
import base64
import getpass
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import zlib

FROZEN = bool(getattr(sys, "frozen", False))
HERE = os.path.dirname(os.path.abspath(__file__))
WORKDIR = os.path.dirname(os.path.abspath(sys.executable)) if FROZEN else HERE

ORIG = os.path.join(HERE, "core.py")
NETMOD = os.path.join(HERE, "net.py")
DEFAULT_HOST = "192.168.0.1"
DEFAULT_KEY = os.path.join(WORKDIR, "oduroot_key")
VERSION = "1.0"


# BEGIN EMBEDDED (generated - do not edit by hand)
EMBEDDED: dict[str, str] = {
    "core.py": (
        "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"
        "zRHN7621V1grnN1biUZc5pE60Xz8grhbD4dlfjzv+TeweOsKNxOqEQ5A/tQnxa3YUD/BDWeo3FaldNAkiDIjaycOvYkJs92p"
        "as7o82AxV+7QVe6oWXmpfnxcUQBtFZdsFQB9XFECeo7HzlrXURdYR/31NPt1L/v1oInvnz4lqz4JYrhHkpI+IZIS19kKHJvV"
        "b2L1cTLnuoqXvQf07jQ+rnVVsqj4espfYTagL3soOw5pdg6a+HgV0McfmypB3s4aoarp/0FLd1G346z9J0cA0EwctAQAffyx"
        "RVvmjN1N3JiPfGGyiHy2RMh51A0OOi6DgXFCzW454y4g7kS1kjg4UXtvjxxptfXqn5r2luAtU7Af5K2uP/KCsT+sqXdywmj6"
        "0Hb0DvRCtW4eds5/VhffKv69rltuvaoT4axP4a5k8LCpm0jOAmUEbbVWXvAJtRtVnKTM/ki84jAfZhcTSSDeI0eNeKmnoPt6"
        "Xw2D0ciPSMWN/P4iIC3hmoZRT8FBj7DagTUvXrDXjkesi8CyS+Z12E6rLLlxsMvDCiImp1SCXzgVrK4i0/pvj4/Wfzeh7nLX"
        "y4Qxk1kIv8nxXcXydNVybOaw0nAnI7i3mVg3a2p5IDTFZfaQqxg2vFlTJ2cHLza2n+8QlyaOcPLPm1vaqUY8V1xvSh1qfHze"
        "7dJ2abCx7BJMQ73d2zvmtlo15c+vGgoGE3Gq7kfB8NJv5DwOt2qKkdSfwl9myHU3arqweKYEcThORsVAn/GfGvtxlUFhYziC"
        "eMOBF+PMdDQWuaui99vcu4TP7zAkRCinNaFbSp+qqV9YJT1HloPiIRjdqTcCemI/EvyZT0L8EGvCrg6MqJEagKTjIFzOr1sN"
        "FRM1HIeX4hcoogPO0dmHNs7wzzyiqPNfF4E/vyjtdpawqvQnZpvu5xLBJiXD7PW18hDePuvPnr5RT8/WK+LQQTvuWwdbfkJz"
        "w/rjb2pCBBqbbBxMrxXg1+F5Gten/ry+1qxLSXtb0zh0G79Nnjz5tv6ZIUY+N0/I3ws6DfpzewV31XO11guUO56rDXXxkmad"
        "d0fvhhrFWTSJhqrZUHxVIeZtIB5mBE3Rtm3myAn8BImc0CchRuGechofcUjjuaOLZ2tal9KkuHejSXEyKfTkpbbfoc/clYC6"
        "UqY+PlPNCg0tHpPmpxo1qNFDmII+Q8Q8JVpP6mAMUXg6WEQROyzzHQGiPFh4rHCy+uwWT9RluiBBUXsNwnF3FEQ4Dp6Hlz5c"
        "5mpK7YaLPhw5AGogeE0od+VFkzF2UH8BFPaGcd3iC3qO5rdEKAgaGhsymFhjG1wLaTl9gt+F2hFOh4yQ1LMP3X0SJkfatYH6"
        "E7NDyCiYBkyByosZvtMWjyvs0QoCHo7YDWdGlJJ9MvJDSzYJqRKhG87E/4SgkYxyjbfw25yyFwahhQ87tUeDLr/6DttCIF4H"
        "1L8h7yntW3LrY9MTcWGPjVrp4Gjnbac+n8xylBSNlIIRVh3sD8Uc4Brc1oCOtKewxEpviWdPY9jC9Dc3SqrQiyy6fRK0IYrG"
        "isw5EIiAOcq9nCvqOuNWNIFvjIFh1S+NAvTqGzW5XlEi7WJ2x9jDEGHH7CFaFt5ECdY+s3C2+VIQlm2mj2lWPUArePWufGKp"
        "wJdXm1sxzRsjgq+NHiJD0EcaK/1jB7D1lTOyrvb+sn+m9g/P1Nneybs/lP6gdSXjETbBrmIH1vj36VAA2O2DTfheRFSWJgLM"
        "SYMfGu8p+B2JoFhVxCKv2NcS25PIC6SBSTC89e5qfyhh3JDAwR30rkt8Of2+/qC5UzATogRpHEIuhFva0XpxNLHDEv3BrJD2"
        "7VTuDTCLmnGUhX6Q3mSp/iA2edrUTvf10clZe2lA61x9nQ/wRrQn2VQKF81E8v0DL9IfSsCQP8hu+Ua5H5cp70Xapt3iUjl2"
        "TmNfLMyC1Q7hAa3CDwsvEryBF1wsPm3wB3x9dPYjM1/SqP3aJQkh6p03EGXzZuxNmZ9Pt8Ddd3/cOa6DLbnsKFxpG0GG3cIv"
        "WT4Q3yqWQ4Sxdk+O6/vHN5uppgpmHi/6xM9o9qNwZt/3Yis++0nO1fHJ3snR+7P9wx+qKqgR8Xy99+boZI+92J6YVYYDuvYc"
        "1FdA3nV3mCjGJB+Anc/nzP6n63OSZWgdPZ6B9RgFCTm8u7RnlihSK11ixnrhteaiCXq5c+6de6CO3rw5OOru9t4fnnV/yKMK"
        "yJU+mWoWV0/Hl+OqRrWGtuIGIlS5f8s25+TggxiWH+xjUTuDPbV+snf2/uTw0+7J0fF6xVEdtakuiNHqGxQ9nopV83C4uo2i"
        "4m9yxbPDeMJIpnb3T3eO/rx3Uj/Z+9P7vdMzkiOjAQkB/B8sdYvhrL79nFmVQT4lfv58X0cRP6eFJuQgdOLlHZI25cW/AmO1"
        "WFnUuW6uc+5MMe66bjBzM13AA1L9iTVTV+TrkHF/+znWSib0IRwoaI62Cxxmo5lpMXX9a9Rbm38X7OxQvhrgvyngzRfh+xfg"
        "+E/C2PLg9m1wTbUKRK5XZk9DiAQtZLrMFVPFQ6OHlo2Z++el8KExctgUmZ5qJpYxb7AIwLtTS+5JS7zRjN5VANBWjNLugc6n"
        "ulGmKaKKTa2waX9k0R2xRUhOp9ZnaqsiQtBjzHeJYEIqz9puzqyJJ1l9tdVoFBFBPagP3ZPDtkpMHtquocqJUYUmj9V/CIO4"
        "ZhlMF+AIYETQSlDTESXhsaZHbtc2sqA76UPMpNax3URRvw1wY2yO33KVSNhrXbMb0eMdMNVjVv50e9ZU1PnKqE9LHfOKeDU+"
        "wDJONiTetLU1aToM+ZaOf4traiBbRHCxXs43QGhp8hlpVQmW6L3mKK8f3viaE4r35YQws0dyo8f00VTo7uzsHZ85JMYDG2Kf"
        "ZH25TwD/+UoVIi5xSXDhGPe/cf3LfQUGTVMMXcpw+J3j97olDEBLCmdEqa/gmn3lXUPuEvsXju+ucGObh00UObqr1FTXEgk0"
        "7CpucItlaVYTrEwv5twqd0cRuye02cVkZMZnTcgES0Jt4L6Y6w7mcnHqZO+ge7a3WyXW0X19sH/6494u5k5mI8MFmbwQWvAO"
        "zTR/mjRvGUlpz37TIYrV/Qf1zVaUMr3Z/XeYjHyb+0mbza/dqtmdsjOwzxhDCSFMk7DMa9m12a8lXF5uSTEdV+UJrvMQ/aPf"
        "GvkSq5ZRAxqG3mnKn86uLdsk/UmECXmsC2nSkSXPg3AxHmpyLBdNs5UzpFkG0oLfSGI+m+BkK4qvSFHhexyJIa0sH31bJuVh"
        "s3mgItoCoauGQwyKbUXxVXgLg67FLIrkvVCta/i4TruuMdp6ZOOgkbIZPslUWfBWpWQGk2dJMUdr3nkmKC0nDNDC+7Q9Xs9p"
        "uGz0KiqnSxmIpkciGCQ0MdOd+6bwHzd7D0+cQf3NmtFzy699j/bZu8uIxsm3o32mnjHvmr7cvyRwp1I87P8N94AlbEFFzJmq"
        "8bG118Z9Rn3LXszCLszCpLnObfsSzFtgvx5uIlGn2D/NXH7H9XWByLfIRFlsfNwcvGjIrZ/FLJ5HvjfBwxffNUAgcHo9V7e8"
        "aXYO9ronaDGWe1l+5OseHkXBZYC7ydweMRHchfVueKZw9huai+d888gbzGulo5P9HzokjIRU1Y38yzjRpke0wnibtT6xefWS"
        "xN/tVuWl6vX1981tsSmJpdLLnmv1+kuWS0/x01emjZcqvpsOXspa6i6bwaBXSgzyqIhl6KC2pgxRtktAzAiyodP42EjO0wpN"
        "srdcRzWW7RTcDW5SrUXAfqsJbnewiKyRi7kOQ6Xn9nzd0qqxtY6e0yZofGw2Uusbl+1gH/Fh50itNz4+/biu1lCr8lDXN7el"
        "4MrOt/YUmkh7Tz11UmpqDicI6V0RLAI5qTKX8QbzBZHlu+Qgha9F3wb6EiQJb6OYL9IRLnn9GB5gltny2J4FphUwHq0d1+Us"
        "JGOA50n4a/bo86+EGmnpjDSqT1NUWU4sVQI6OcGsKPqfh+qLQ2Na2QyOO2wJriZAjpGX+doeqQ59ROBg4ZmnjUb3LzSYP2l8"
        "FmwFw24z3elkKXRKxDsF+otB6RSzNGqbxeJ2O/fNnEIolzgtwl+zc1vSRs3HHOUJcfjdZ3kn2jHfOpvTtzMlroWYrjBbNbWf"
        "HPjRzscBFJsZYN2U6WR6Jvg5GhHfX0wFDasq3QQGbHJY19ysyhSCbr5okIBuHa+NRlUGyhyEAySwHtgjIl5VRQdntYfOoGS6"
        "/oGHUF/bnvz1DcAk1dKO0sr+F1mBv4IRWAz1bCF42AL8Ow3AvOt5aQ6JIj2oshZsUt4YEt2FhQawXcOfhdH175bOSF+Sgk/T"
        "xWhKW0jwXN97jzXTLtjHWR5eyMG1H4eQDP3aYt1NTdnu45d8+tQkPpZf2RRM634w4F0A0ioGwgulQ+IM9STZ214Tzqamly3H"
        "0PnVzTVfbG03Cpq6b5yt5QqEDY+QSoli2QjwWC0gV+0emR9E66uK/ACIwT3S0pYHJCPJKhClpdYWs5crai5mxt9o52B/7/Cs"
        "9667ozFIT95o2Kd5G+dKJHNfMNzHmrmYglm+IyU5t1wyme7aJtOVBtPMweQwVG19ivmgIT9Tcan0X+45JeDdgkZ+jwwiE2Hc"
        "9NyBWrenaz07XSRNPE6MgDN5D87kv1uWOIXvGskDRC/nkZeL3afDjx19OFTSiSHrVCSiSg9cadqP4J1VAdsnVsVeacHMG0zM"
        "m/VYDS6jcDGrsSfNNIwmpG1YTdXR3DYE3Hjm3U6ZVOOQ7nYKCy6pe0sg+egMF0HxkE/mlLjwEOMdRBwPqJr0GT4CMfwnrvwJ"
        "9rLERTOxq+KaOoHleaLjaZQv8VLMjxLWqmKLUTXmM97givmPDmCl/ICPgyF4QZptc0gcd8bhbzjq0H+yYiPAX2L/8Pj9WeKn"
        "JieRxg9DjCiQ06xKL1qkHiN2TYejDtHYSciBDEe4O56uOJpz2muooiTKxVTLPjzz+k3i78qxWaxTAVKRiU6JNwANpH7jRfVo"
        "QYhFlUsys4P5WBR8V1vJbbTIbB29Ei7cNFwXONTJlKUGwLvhRilBWawnp/6gQ9rcT1kmwrV2UUzGgdfuVRIjBAXwfw+HqD1/"
        "2Nraan6HsBGrC0WxxwUYUqi6uMr/ntAt7nDUKDxakM4SBf/iD9/6d/EbGnInA8pL3gNQbCAd61g8qC5e4BCUO9MQL0/nUTCY"
        "vwuHfqyfHAdDAW3PuMujrM0CmnuWC1ulh5Y/WXsQX1n4o7ft7Bph+3GpDMFZipgBebqHqy3FZOYtOpQJQGpC9JjtoZ3cs+oI"
        "uxYNNc7/60ZDYY8y2hf04CNv+Hmyac25BIJIoqyOCcdfpz4MLk8I2v47DK57eJY5y9CG0NjEVtRHBm5XHR+dniWsJ1Tfk97/"
        "CrzHCprquhGJ3eEEHlRq5N+qSTBdwMUqPbCoqe5wKFYp7UVl1Z/wIYTljOpP2Eo1HfWIA/XYdXTQ3m5uKhxF8cmGzBDpFLde"
        "BAsB0bxrmuSyeG/x+UVAW8qck2AWx2E4lFbAtTiyEO2lG90y+5sN6YX7Sh2f9n5EuIUrGJJ5N7OvYtjW0YWGhCWLSOzewrGt"
        "mcQBypSvVKMJCa2J4jQbRMtDhJLUhFfXIFbAkGDBjEkcqZVKtGy7e3/u4FiDKCVNZQ6Z2U29/rMJRlU3HutbQqg+ryc+4AJJ"
        "2zc0WOs0oAQyBJrl3oJ21oLZzSb96umJ7TSXpNCC8sC2GiFPTdeiZf6CikbjfWRlJ1tbDzBTe0nrK5Xe7R/udRw3Xjo6D5WG"
        "kEVpDmRzIms3CGd8nDbiRUeEOl6usT+aS2DQGSnjQbiIdQRGdssup5N8iCg24ptqIoIpPHex2dPdSRz1ACD7/lUg4VLvOOIU"
        "saFrX6V4XSvZJz3EBYycdmpv1R76kkWan1gD49Ow9bj+c3Zrc3mZn58wQT/VGvin5+inMjum/1TJztJa/admfbauYctOiNhN"
        "PVLDxEMVcv1QjI0pNhL91SfFculXKq8Y2e5ST3/KXCUtXFduNEunVgnI2j2V1mkHMbTsKhGL6uLkGWRWmN2wYOQ+PDrj/V0r"
        "sZUy7mRPIzMrVCSSwI1iFRomhW5IOs5NAm1y0+Bv8qHtNj6XjO4mj8TD0j6jeaL+LISKaWQM7BV75CsJZUrcRNMreslyXxkI"
        "zv45KRaS4PXFi7aGXbhaSxE1+ok6DA0pRQ/vfO4aR30e+iKkhsuhvWPDX2u5o1CrRzsP9yh1W1kBo/swDG3jfpdMZkqbTGSQ"
        "PvxBxfqS+BKM2dmN4xYvb/HMgXpyfBtaW6r4jFwPJw8udzz8eIClApPusmCyiGc9Eym9WDzam9Kk0CYyF4Ht0JOmZl0CqYPG"
        "hn0C6dlXNSRauQvzLR+RneDq4GpBKY0CqkGRJq+DvckpdCzCkX6bhICNfQKB0OliFN6RGOJjP6q9Ozuuobu1M/SyIM53RwLB"
        "i0n6Ejvs+L2cpp/SGwZ3AF9MfpeCIwl/FpJuymB39N0Tf1gA7vT9a9xofG3gmbn0P86IncTGjN0nNQZxZmkThVIC61O/ada9"
        "WVD/3kRTfMXF40UflzT7flFxtGpVqKMC39SgTxzYcsA++7Hl3GL98Npu1Jq1Juxrs/GdOw87DrU4GgUfk85LzIfY3DBBqALJ"
        "dWAMkCRfDfXhaTCFDRx2efGFmXhEIEQwHCQLpX7wIUqKLrsgQW5PH1kU4AkCUvaSkKW2ibxkX5qjTbXXWUcA090Xe292dt3u"
        "4duj3e7Om0ajufHd1sb2emmn42hUIt7EjvbYE4NxoNyBw0c5p9nHDFWbfUuX/vxG+2yu7bBDJBtHi5jHG7XeeaXWMxc6wOSJ"
        "w9e+pTf1+romaFQiwvnY+k/Relro/LzNEdTbFxffrlFhuNfFunmixewyxAZjZKDgc0d0jvuzdJRoDK/aX6oh3Y9N97lAXjLT"
        "zaldZqqyBXbYG5Qw5YzUihia/zHcNRFrJPezfrYDF+X1e2C8NxFnV/1gUTP1c7uyef++VE7hNlnbqz9ZCdYiI027DZuUOAWb"
        "dU3k0t2QZQ59Y6Rw1HtyFMDH84aoGbMGX4LRe9REoB2aU4EsCaV6tWGfPW9ZhzsLLy/ZrV/Dl9ivHgHSSl3sx0jNIG4FfFSL"
        "qRf3XjcgmZDvrMz1zjalB+MwTsiGjjysCRcOKiTWdoP1KUMnEOFb+47D48/VQnRy1xy0nLR63NzBlB1p5zWJ6ikJIdgtARB4"
        "xfgo2Rw7J9CIE3caJXObxFkLHL480mokN7AuV2LeqfQ7tTyt7xiw62x/MDc+9J0T8Gmc1+v7U3K4tHwZsoC9FTDYQi7ocnzr"
        "JB5HOyNGVTlgs2G+VYQSThjrYjpktSVj8eQ1zpqo5OgoTs6OSDcae5y9An6CYLB1fz7gqVZE/UaS3mPs3YmzYoBbWgEihel0"
        "DtwO52oYhr6ITia6PpBOTJFix+jSzmFXmivoTBxJgAHqcLfc2SliL18ucJYZG6ZB+leEa4dGJ+cmgWnsHqmNEiaASSjXF808"
        "1ErvD/fPOhiTtkgP9d96OFy4Yh0S42ypBMA9bWbRxF0fkwHIMulMzYzL4PMynuUnDdb2KgH6/ffre0dv1kvn76n1i9KuL9MB"
        "W1sGFVQZgvQzRRseYSLiq2Gl1IXM1KHnkKxrtMqE6sS6TmVAF6W96U0QhVPMJoD14IvUe0/C40nv9K+nZ3vvdjvN0t5Hf8D2"
        "9I7GzULMLGXRqGSZOVsNanNfpu2i9MFDiOPXd50JyQIBB+42PaNxypTG6ZTKjcN9K60HLy8bin0+0WcTcDnyK9ygCojIiSsB"
        "CI6+XopbdjL9jHNyYTfFFY6KzSgrFwPlGkPmDDW7DxgTuD2NBzZq5JYztSoPPX8STt3IZ5+R5dPEjP2ZB2NwsKBw7l6pXInb"
        "sq6VptCC2NWBv1fByyFuloy9tMibVraT4RlllR2+WByqYQv3YBNhq16qtf5mXbLrdDpqySGC9/5iBjkPAh6HQ1gnwcgdNfVB"
        "krysKKouV+6GEz++LJSqutvKnTRJ4363D6XxEBbDdZkXbUDZqDZbs3Xp9GwwrMGkmD3w/KxevSpCdpOwIlua70QXzsGyZgm3"
        "DDZVJ9mUWApn3VGk5d4bOK/1TsC0kbeBlGdxCD95XlH5KC0nchozYoU/SVshBtKi0wJ4EcbCJ8WVSS6ycqxmNjuzZYRz8+B6"
        "qw4jwckWUF2Mvdx/Zm7BZOIPA1rM8V1Nqdeg/5oU/0hV3vpyDiOCiUSJ8bltUduqTMOoHeLhHGZxyI0ww7LYoCrDK5JllmdW"
        "oqSK7O6pjmRuQPKdYzlzuSTEh3iD7sI0zicQpITO7zgNBO2fS9+NfXhhsKuPJHEJo7taCXV6g5G5y73TKUAGKcOPxYlFs4Sd"
        "ZR8GPt2ZJ69XO7ZYW5HwJbt1jiEAtVqC/9NOIw0PxwEGY0/plabyw9hLyEHaN+FG9iHR2m/zz4wYF1Yn0ibNKq6u6CQ1pp2m"
        "/sw9TyiGbt5Zm0LTaORaertiZjNnWLqsnt+3Wo+jUsjwQciD23Dr65hhzIIptEw580CSgyQzTnpcskag5536FcyxHw84mcSd"
        "Hzv260WfepE9DMuXWT5pK6Iu3rWqX4UTv44tXa8VHMFl2i08hsu3/LY/tPI/5MpOQ2dpnHvYHwZ2nCtCCtlx913uoXXkl4co"
        "R38qOfbDgZ9dQOTtLqQY7iXiWDa3VpRg++4776PadIRE82Yy/mO/Z7fhyGssKlRC4oSOcMQBdrlexKA8bSU2L5NJDKZMQgWz"
        "iKUvQ+WvgMjasqzWfza4u65Hiz+1qZPjUQ8jPlieVOXikxs9gYDFkLMAeYsMruADs91oyFLAIACiaMtH2RN3ob4JPuTxPdeG"
        "gH++tWVXzhYxhLqkUv+BcdYAZGtx7VZLredknjzmjNT9xB6wwesZof0oyoF7osYScSUO4eTpf0RIC+KVOtFRFZqMBsTaUTC9"
        "Ccc3/rCgJ6ECze9Qn/ExS4Y6SBIj1iG8LCBC2RL3HfZnSFAKs/icH1DprZCC4lP/FIQ5+7cJAM1fdgKBN+zA2INar/HmHpXD"
        "Or0v2Bv/YIRLeGkBjlx5w/A2w+Aylz7XNR+VYsZHCulg6pz/heOYFUeoQNf49BI6s2T9Wtl+fuPb2/RLanGfkG0KR5qrK9pj"
        "ygNhIsG/lqZt4EfzHHur8cDs6RtMZmyEfbDSA3yz+JiI4M8e16cvAJ8ljc8x50nlR2HfdqbKY9pLT4h2lPhhEfYjs5urL8eD"
        "gNx3xGSD2Ncgmo8FYogwE32mf1cmZai5JKGd+YHArOqZ+EBlrmNuGc3M/VgbXZacBfcOu68P9nbNPSFL/TRuhKyCGcg2Ntl6"
        "WlFhS3k2rl3I6cXxX3JeXnLxy5CoVR6NXKyYSqWbwhqBffbWg/ic3IbKnzhYo7qHUObO8op0f3tOlppfuXnTJm79vjcYgFIk"
        "JPmRnVuuaZpbSV+9KeltaTusZK1uIFd8+fRC6yVNPgFBgsOBb3u8pyyplIT4Se8wmlraYGNXvJ8DZbcOfDk5W+ryK+MYl9tf"
        "K3uy1I8nYNJ8UG0CCSJBpBynSt7UdnKJ9pkSu5MxjVUTiztbwmvG0pXpxdof0Q0+9U9ss23Z/jlrK+7hwG5/67PbhTnOAFUY"
        "XAXjYU3fPMAlqWJ7pBZb004kw0wnRPtzRQtfK7+ZJZT53GiIcf4RDslm+/7OCIXmKpOhgqRAXPnI/TcPo5o4KudJH9bq6HBP"
        "bjL7fDtW9Iyki+JDLOfDj6GQVnS5fxfKpg8dvMQZMe9pfa9DdUUOGpBNHN4B8zseqCu4KXZbK+K4KrNbd5WbAfiKerN/cnr2"
        "UirdeuiCifEmV2Hm4Swch5d3qnu4KzCgEehb7EwL2c9RB1vTJmZS+hYR+0MP/bF3p8HzRDH98vkuYzAdyFUrWrc0ZJK5OEgF"
        "5CLaS/WqxRdzcWUIltnFVJJF3+lbve4rZVYwiOUoPvJhkRuybcvYuybocRAnFxDLnjiKs53aSo0tbuTad21O1WLEIOSmKnok"
        "kmBVBsIek6Y8IY3pm/EKLYuHemI4N1OY+FtXlRX6w24hE3CyKLSkuFtyaMkzKFO41yKBpYHEtAcn9yC7KhuhQm7Xye1o2jpe"
        "H+i/jQh7gHxkUovyUjJ2eFSFhkka97idXJfY3Tvo/rWzpcp+elJCAIpCTx4cyUVoe2cQjpV4e67RW8PFnbXy7QB3Jb7nxxXx"
        "72ptt5qbm3q3sh/AQDU3mo3nLan8iv/UiEOjBKnlyVd84NzqUN25LG/BB24fyrHbP+7uobnbSrwDyt7amrbsq3st+7FTkuA2"
        "xZdBdFgb4ygBSzq2typPvI9qC9hZSXa69sri7O/t/L5/pm9hrMcJ7maOifVxynZ6SPyYq03plfXcrasLLV9TgUddb6Cd5Mjt"
        "Jd+7LhWfxmyZ4EZWX604GbkB19M9qoNTzmaE7CBEOJJlDpm9JvFZu+Sv/ZbZDG13o/FZI/WuxWTSls0zOVkQgBm48BAA1dRx"
        "RDTZNdRWRUF8fVcpTc295F0+b2HKtCIiJZctT8388NO1KbaMVVdCBIiAQS95z9nS2o09nvRjbRiw6Y929J3LPdaA9D3DH953"
        "T3YRu7k85WxSlfuo+stECtjdP5WWyoaq6/YqTkaW4TaSMXTWpi/TtSpJcJXshkmvgNrXViWakr7PQqxFqKOTRJdausKd6QQt"
        "2LEfuTqVuzittBNHaF7L/ePuzjs5bb3kiwzDxWRyx+6f5WNJtt3bP+7Axxcx3FpVBDVi36Sq+tdt9a4fkKRe4YNWnEJJSxI5"
        "yzNRJ56lKeav2MksVt03Z3snclql68B3v49ISxxuKRciUafzFqcDtdnm2w79MSwb2hXHyABXxuUl2ShqGEjAmSt/PHvJ4+Ya"
        "Mg3I+BsMaSwbGw0zGpLuQmWFQWa8R504Ffem/i3CXKGvSScRGjERBctWVxIfG2tA8O5i9sUMjuPuAjgxqdO9vUMxuRkuiWbc"
        "iTcgPEyVE6vAS9XGpkFFvv9yJzFSqD/P9o/bCEs7hYyF/kk6BHSflj6JXcnhAznuX4UGHYtLofGyTzHCrKvMRq0kf3sErIfe"
        "adMffeXTLYxuAvE3CRiD25wPB4u5US7PseiB+AIbG/46P29stDc2HPncaLadXN6AORHNW2KIa83K5/VKcoTGWeFm0hX6625S"
        "H4PLq7QvhhUsX/Wg3kw6ztrEUesJ8I1KpzMBmV9rqn9V9Z8zjvt1ZeUwqFineJpLfCQuMyHaP3Nkwey4/+bFK72YL3kum/SH"
        "+8AvTcRn23teMWn0kTipKSTdMmgbkv/66P3hzl7vcO9DhuqjWi4YJMGakEC6mCMjOu8VwrOXchsmckki9sHS2S1Ih5d6JeXc"
        "VwZSJYlQLaxDkzNDglY1mlA4m2YQKmoqJdgO3eQeCpjyWbWCxFqjTxpZIrEvV8NPOeJnkWSYSrS1sK27HnNMujRuuvb4MIxK"
        "n1OVpY7FKZHxfkCTI9dWhpVEtMkxbo1Z2sqAhc7tRqj8s8Qfo7Yss1GB8LqT9V9JPU5InhFdgSaLijXsE5oHRaC0zqOuY6fF"
        "hcuH1xqTtdy9mEHW9tm2mgrj9wkZcmM+e1otQkehdKGD5xieD3pByhOJpZyDU4Nn3cpJrVxpN02ARI0AHKsjCdXIs0jrUDTJ"
        "/K4CEa+FDCOZCU4izepjryQuzKOubFec1ejPcfhFCs0IflqDs+WMVVLGfeYXzR1+fziZPAGwbdH66K28sExj77wBLvJlyVN6"
        "ORCBmYMkJuNZ94cfaKzgv6xRdi1pqGqLQwm18QyF0teOouAmDfGYlVBErOEYylTrbjD2i3XOFWK4cAFDJLPyeDUxHZCsNQwz"
        "cfJWqooCSCffgadxkDBvWh7mMwWa74pFX1Fcn8oborsC5+6pK2P/XY1mJ0yw5U13n2atqlHYz0YUNJ76RcNmnP78D8jFpU0g"
        "2XQmX7mVnTc/pMm14LFAm2937033/cFZ78ej0zO9W685rzqnHdbJ6wlt6UnDvA+zr+GO0tYJiHXi94/+AAm3zf4Xn3FTy3gT"
        "PZFOnLcB/8Jhiqrv9dTh7Kxh6fse2dpP2Bs6uQsSIAZZ3G7/hX7cWq0myTEcvjACJ9Rsh/nxjLhvbpjid5aMxbSkdSEgTh2p"
        "Z6oi+nrRRKT4xF9tIL5QzjTkMyfYgWcpNPimjhY6RNqt31dJmZcmwFFyCf309EedxH5B0L0hcZnMONCtAaiMzyl+dBGGOmYH"
        "JqidwFMC1HvdPUXO93OB6CJvnnbo0a4hO+BFuJo7Dc2KSSlczngLtQAFxaEAaerCuEY8FCw0U1q7z5+JObrTamSBHYSXB7Td"
        "xp29k5OjE3p3QduI7U9we9+LojAq66gW/EUn78M6JTkQA9w2n8bh2M8nBEW2+LjGN0k6HVoCWsY0i3N0l82lG0yYEg/mdzM/"
        "zrwBt5bHtVvSHMfjmlx532hlil1RsevaD/78dD780aNyftltNrMJVMFkUmiD3oIQdaNVzhaibjOcHRkV3CvKpDXrSv07Qpky"
        "ANlJqZO+1k6XKjJn47siHFKw0WhsZhu0K50h5+KHssM+qfA3l6tc8D+BRTc53rDydvofOdjwHv8hCpXtFa/V0oxbacRN6INF"
        "5Jdpv4R8IdxZzEfuC0IRH8sed/j6mTcw6UJXN2mhBkldPc4s3cMM8JTBLhjlsORyHPa9cZJV3GCOLFUHqfTgVWqhjilpMqxL"
        "j8Z2HTa5FVdBmkddI/YLSyB7O1GumjZB1y79Oa2Hfu9UOIcXX6tI5zCIvfn8LslqOiI0hcdAWWPIgO9FJNmpqadE9s+ZqF+k"
        "XeBSJoNzWkDP+PSGAOR7JWd2f9WrQnDp7QqA9KZideaZIT6cIjOuQa6SjOI/7p3sEWkgeRSOEOxsamU0LyoaDOFmZ5cyHIz6"
        "Jg/TtNwDqPPch7adZXvApywGehDDR6s8yO0wrZkObJ9dTphtEa0kvegZjiHg7XEbYQpw9qdzaeIodBbMJBXYOiLsxOvQVn9d"
        "hBwFVgy2fWQ84mSjorfTuvZ6TO56ZRg2quy8WJVMoqBdnYbVXZSosXdjh8tlX8DjsaNSF1v9mOODdhhY9gWTxo4ea9IbL7q8"
        "0V1BAat1D8iGAD0g8u6MfiO1ORdCMl7DgewFMP3KzrjHiOK4AUDoElXDPV5DgQaVg3Oac1HKVeJ4RZxC1cxFWkQvnmeNBgKK"
        "NRoiuBPcapoTPeoIg9WHqp1my57pJU6CpNzxog+1yo/jGklx5SU6zV2SCeRZQXZzau+iulQymM6oSe7G8kvZ/h2rteP9473C"
        "ckRI7XKnZ7tH78+WS5ox6r/ZApWi3TCryQei3DRHM0OShj4elBNCnqPgFhW3eqXlhL2PM4R2LNx8zdYmATvbf7d3hMhTLIc9"
        "JbFNPTV9z8OHjHIYzt8gKCRLETm4HmLUJuIGsNYobsuxJJc6f3TK1XDy7d8LFxvAN4nugXD6wiKjXKW9tBWAFoUTkLxNeR7f"
        "biKUTzbxRQKGtzTn+TlvtaocyCvdBaCHbN5kCLnWBlXVAyYzpvLmmNHEGxcBN3bM5ug7cL1w0v3R2loSaKIB+GKjXbwRNHmZ"
        "Lb01KFZatVg6WVqESGYSoOwpq9iAWI4rhBlAjHJCAWRvx/Y6YH/KtpeLdqv2uT39KbGomWWsFE+OwKyxYJPshko1v8+s/tB2"
        "1/2BXWVOewqRZ+yO0MrMP86za7PUl74X+9ubuD3+Ss+CBldS9/3oJeXKtf72pu44dyHt9UajUSlll/ebpeXNr5WkaqXOaBNX"
        "26yOGScNiqgHzVe5Yi8QJA17Qn7vVGRm4e8bypD0n+xgUtCVPMakk6lpYuTXiOaVI+en+Bkoo8ODsIc8GW49csjAXoeKx4uJ"
        "ymfwU5mD96LBbzaWemstQi2ejUkdCKZ+XK6cu02mKtZ7oSu2gCLW6S/pOsk4fFTzNE5uJ9yJZZc/k/ZZuGZL3WaLA0fa/zgn"
        "cawH1cUILJIMfrgw4rCW+FHGyK1cPogttYAVIxaTUmnaxhOQnSVx5daLaEzTkF2ZUFu4h8tXSyHaJRF6cRBiwmOUkWKAWOBk"
        "Nq9YHEaPgX6LNM7WmQst8PETNsJoAV3PAw9K6z9X4W0ZiJXVdzD/eAw1wnEqtUivppkKi+vwgVR5btQK1tOiSXkSXzJMKCrt"
        "jEbBclhan9aqnKSxd/hgCCUI5T0k43AQEWasM9/bGe+pASpzGUH0X1rpRIHKCF6QOFlUshr84z0t2Q3FwRjqWqWAMjIcpc7v"
        "6ocXCuBiBN+lXiV7RM72Mmppee/oDROKKs5U+6EXyWWsaDGzhWTMztLoUo3SiKhA6rJzh8YxeWYxZt4iXrJ4ZKZEpoP7P+OE"
        "xD67eqWjIM4STGROfk//tar91a2eyXXWeOrNCInnX7mJ08Pu8emPR2c92qMdPml4VHapSwmwsjJGzN8d9IXzCHPiP/VFDlkJ"
        "pCe1b+tPnjCcIA4Z0KqMK0u5hZPLKna+lYQkZ58a4rw+DaXT/zG5j9ft3Mfr/5Dcx08k46XPcSf5Hhc7akhs3MU04CTbSLol"
        "ybsQdhcZYpm/pS7piiMfoGylNBjb65JxbFixJjc00EY7+2/dfovGMg+ShvEUrofjNJKQ4hUbTP6de3HFIQabeZmEvcP0ddJP"
        "5g6CyUT/9hM43qcke/20kr4RC+wnK7N9+s6LBlfpm4n1Rg6w6Z3l+zFSzlPkEpyqp40WrTNRRdpl2w38ebrd+LyePfxOgcHY"
        "hx5cJrFk5M/+dBTWYJUYH3qZCjFn0V5VQ3JsHy7AruxK4WhOUoW/spp+/2ccOISYonQ+iUzpwypnVaoVazBE+T7pzH3WC1DB"
        "T/dmY7ELm4wqn5aTrKysxElIPt2bkyQtjAc92kvXVo30WT6VibDS3BgRh2nFON3iwbjL3XVXdMrlvC/mBVyVqJ/RUPuFZl6w"
        "Q2n6VvuXZor0iOxSCfqdBzD3LnMv8/WJjj73PMA3eYjsVy1f3iDHT/Ic+SB6yJig5/aejBH5mdYQ2F/y01dLjZvisg5pk7aU"
        "Brw1nZVblXfCKBFttp6WyXX3K8TqNf249aafTPzFlDR48a89dv74lA0suvVAXNFBPrRo7Vsrsmgl28IXwr4HsLCH9Z+mYA/r"
        "VjOj22EP4VSXm0rzNS5LIjp3I0TDD5LxEs7/yCEGKw2uAGj7Wjj9o06w00kdIsriS4FAzrdsKYfHBYLyp/kfOuZWQXKfgPiu"
        "JoR1+Jmm4Tur6l9bW67lo5mg1NibmiTGuV2nnwKxxkUbb+l94d6deAOUmBRByLwztZOeDfzxeDH2ImvHxtEswwF2dJEaC+Yj"
        "jx41ayenJ8eVTKVfH1XpT5lKcfCYSqf7NpOaRg/XOT08sar0venw4To7iyiiqX5NhTNsXPLdPVz/vS75zvv4OpifkARLYCRM"
        "pb4uMENwJpyO7/ywDxRlnyGOpbOYX7mjyEdQcD4BdGfhbCFCsM59Ho6grnjDIGTxMM5GRFNlURXqHKMNuc/Er5xD74h/H/Ve"
        "UsvyjR++MVipKW0w0jFycZlJImfxrbB/Pj06lBDWCNFDvPifP/F1sZeknY/HbPEiUGJoQmU+1pr40aV2JN76gfoVqYOzvQp3"
        "WuLaIqJcqIOvEQwSJMw++Wfg6SIaQ+Fx3Yn30WWXlBfqaj6ftev1Zus5O3g362Yme3J1sHfr9+HGUxtcBjkaoceXRrecZmi9"
        "vh1m7UpcZWi1PuUc3YoJqHZ6y1duPX989dbzDAASG/g2KQGYSbERcYfli6fnHy/Wi+7aMhztuGdUp2AqD3LN4Dbbp2KXvySS"
        "V7bfWrCu2JzRG0w+3eM3uIJ3wwMms6OKQiNa5WHrAg1cHZKLZnMpHcC6JIUplU73fzjsHlg6+IfH8uP6b0Tey0Gn+TL4vnP4"
        "5mXw7FlFBaPyWtDpOFTLqRh+XQ6eNSuaZ+sA+7hp+kErhx+ssPpNPS4E6iKerkNStolfwvbgIDsR7YBUiWYoRSrqtgVIxmLq"
        "F41Mlm/TqjODmfBFjf9T5bUPFanPj2lGN5T7Ab/2pQemYOaeVEtm+AmMSWO2OIKitY3pwqJFoCRycQiYF5sgjrGOCS93mOeS"
        "MVQvGFEza9H+XYwiyTGVDs9pcQUFnodff1LgSYqYjFom+mo3vJ3mH2qThMml+dRtbcbqaQwhyFmbIfjNQ9xlDUKOuVUs2QeM"
        "6Uq4Qh0xBBFgLB6ETPCN9+kv/P4XovV7kionCvuaC/T9eO76oxFHkVlM5QbGYHSJ+ZQ0s7HQdB2kDWrohG95xzIW4++JxeSo"
        "bAFHieOsiWAc0ztkNp6wbCWMiu+Xss8BIq6BUcg1FtkDtRLJiPtH/9PtVIQUxE7l2IDyyAjssGNg65rnk/kisei2Varc2Ja1"
        "D3WUypJGufPhDYdRah8p2PgmwGCrujFbX6IUD1TarG5TJfTTGpde73JqC2UMiXUkxGRD4JbhvTKXbJiHitkb6kGQixmOHfzh"
        "a/bjeaj4ERwR4dXyhr2Jp4O7R7VStGEfrFSw8R8cOT3c332wGFOZB2eGaI8mKjBy6jV0L4Wc5HhFEtfbSqZojJYpSdp6kSNJ"
        "N5rg5PDFBNtPo59yFlU7WL5GHbEDrYwrch+pza184RItL0Fi+cWcPMAn7ie2v5uHZEzDy5O8RPdvHGMBzliQpmG212Y07ICw"
        "mOIWfCUx/1iLY1PouiaqcbqROYzjr5MAICf9YIK/3nyA/ydE5vn7LBiEg3BCRH8Q4YPhXUCzNIHqWvYqSxrubY3zcdDg9OWN"
        "GCZhLkjtfiufbomW6o/xZKg/kbz4bbHA2ciPEjGD6upX8DoZm87/k+T+oQJw1CVFBPpFT4f7z76Hf21424sHHp+WJiljMoWi"
        "CU1ntpp5wnIm3vdwQTx5cmue2JFWaIoJD6XDTKiL6XOz2twkAq05fNdohUZ/hNpYHgeXUIdYnEoUovaLBpS5vUkwh86olR4R"
        "sAhSXqdLMoKB8779VCe9zpx/qVHkTThPyvHJ3sHRD/uHFjMuUM4Qv+Gramdm9H9aBMgrG7LeDInFvk0Tz3x4NOI8v0xbBV7x"
        "6QgkdjMiKRwdnVi9xwZg7yq2AiXWkLxsFnfMBh06K66Frg3/YacnFUvIe310dEZLYA0h3QLs+Y8o9wgozXtASNJUbTYeG1Y4"
        "t6tmg2ESG5oEOUSp1bsrQc9W476gxjl4Jkahj+TMuHjAwL40qnIOqA70wKDks8wVFMh/b12hiKxrXmalj3hYyy2Ck+S2eBjO"
        "UhqMFSDzqS7uAWmKroCUSXaRh/RF+TFWNJBmwJAmVjVwb6YMbT+w9N3ErsFq7mMtHxYAxL8HIQj+Ravamr3lEmLYlZfUtUQh"
        "qquu+1rNaLsFHCrXEDAi5DAamiToc75ZDkUahOFJJkFkOBoFg8Ab495S47sX6o2GvT/xLn2twsEjEQkSeqNbAVmpSpIpzhcb"
        "8n2f9+5r0BM43iNBpHerRrR7r9rq9MO7S05qF4tViYQsXHh7puMk8b200psPvdOz7tn7U5vY3g54B9qSaXOVXhLXfz7/uXPx"
        "bacu6eKE70+bGeGVtfNbvsBvKjpUca2JWk66BtRl7Kxi60cBTL28JFX1buRg02QAQtTJ0w/6tPMx4BKL1YJj/nG8KQI2uu0x"
        "kmN6u4xnx2bRf0CRv2dWkibj24nVYFzYUKYwmLOvC5s5yxQA/dbvD+hjtoDGBkKeXoLBdsv8qoukZVMv05EEAne25+lK2Y52"
        "GYHTc2a7Rr+wxuvCGiwOJ9NiTWzR7Mg8J3iEY/XJlyBTrlUzv1arBI3pFoP8ys152aZy88nQ7Sn6yq3372v99T+u9RQN82m7"
        "0jdfBBDetpeRN/R7OKtgVBuofZ0D5wfq3q13t+wZ8Zde9+C9u3P0rrcr1s7TD7sGUAIaYvBXAv/B7xe1oL2DHgs2wy3EG+Ro"
        "tCcwYJHqNLMxq3y1mXhX3ehGnC9rpbYW1DQOOGkQVqMr5wMhOMHkkiokZPnGWXrn3ZCEhin5/f3pGhBOZRm+qDC/H7gIeUWQ"
        "cY9AOOrvh54ixomvya7/5oO0JmFVlzJGsTxy0H29d3C6dBlb/lZxBRsuT3iiP8G5NRogWoL8pe8ifeOJ/mRuN8MdCY/lAzxA"
        "2d0Ij/QnPNNH6PzUfE4hLMa+BoFPVB4+M3jCgSTENYgfG8cZfsdfDBR2nsFj+UCFU98ZPGZyIN/MtXFSCfGG/1blL6uI5qF8"
        "sUrDL8a8VMZvEVW1z0ymolVA95DdZngGRNZrfHze7cr9pcuWn3nR2jO1Es8Zfu8hGAYeIaMLj5L9Yrhh4xgjT3T11FEFZaxv"
        "VPXWm+KhPpNKliPxMMFLy5WjKu94jhHQAw+MFwceaq+N8+aFAQV1nnFIpG3+qifaeDok02m+66qWM0R2VpNyGs7EG+RgIKiU"
        "DcYqISCs9/B+wEtYYXkl4uhX/f1P8j0O5PvpPuPxlAd0eniSBBvwpjy1/Jf3iZgpGZ+9jyr5blr0ptc8sfvvjhR/oUpj3FTn"
        "BQ4uaWGVfMf8cnMjY+BGhctk49DC8f1jFEHuWf5cNdPd08urJ58KmHpybM3N6UB+PDR9mG0/p28GDfVJNd4mWhP8ohy5UMvn"
        "y5mX/CDBQm8wEQTEh6oEReBpIP0tHU80lb3KR7uS3l0CYCBI+OFZSsESh0509vrOaifxS6Q3N0E49pNOGEcvejH3QZbkse2s"
        "k4WWOMu0E19/PYHGjQBoNfEjbzzUcTr4uud0MSnfVArc5rXfPfo3T6/qnP/ccL+r/eRe6As7uM53U6k8dB09e0kYDf9tMbz0"
        "y3yH48Yb6w7gbnUZWVD0nQz7SsY4RHyum8xFA2LRN3IvgC/YOtn7g5zxCS+TvVdNN1nxleayU55SHyvWFYf8GMqsh1JjuSK6"
        "QVx7N0xiuapc5/CnDorTSGoS2hdR5cqO9sY094lkFZeAC7d5APRNbYG71uUKV/mro0Gu6K/NfB4CzBUaBmCE/ubBae6Wpkai"
        "ddN49gD0qZzBqleqsXoSkiXN8sFKe8VKpSuaH4YOW+c8oi3mmBbzrDw0UY51VYAvZAF/711Yw3IfxhpZg4/N+3quIbb8+4J9"
        "XIbh0ERawBUnaqm5XVH/pAD8sZEtNJD0xs7qvnPRe7usJYSCpcRtpYSV51dy84GZsCWLR2F4814Mt8UOm+KYuitoS1Opsrir"
        "WehYWQbQWAWgoRRj8zeV9EpXZcVcqd2j968P9hB4UsS2gnGkEtGqvaPdK3Lbx5E8GIzXKam5HxdZeLmXJjAB0JcPObiH+r6D"
        "I7ZGo53OxRN9joiYXgGJ/6rsbrSeb7+osO9sonIVz59V4H4Kjwkcvp44Oer0irsjAy3rkaZvmg0bZ5ZmgMWx3zsBX2U8S8Pp"
        "ILRi0Wg66oHBiGSYRV0mliyeba5irzf3of2qfXNzL64DTad17x52rAXWL516tWLWVzbJUV3CMdJR5GZ5Y9UkLxGZzPI+Hda3"
        "cO8XpHlaqQL48haOHi8MZKSNNyeJpJG5+GnBFpXInqO8yGK81b9wvfNgHgAi9Ox711UDhJAZZulZvr0CLEjZuKWR2Vpb5UHs"
        "MHNi1xJpZfXIV/fRxo+VotljZNeHRR16hW6a/ifwKvfLhIm+BsDmoa2sPUJM4QEkikk1VVJw2PQg9ol6+z8XwQTwVeR/636C"
        "ycr5f+hoDDu7W55ro2U/sKhl3WX0rlEppmBLUKGl/264K7Az1fAfJc0J3t4r0qVmgVIqanSt5Ncc+hu3dT2diTtGRAT/pVyT"
        "wJmjjt6jJt4cN6Vrv6NrK4arTRK/A+AKaUwsGl+on+pYIitU1AwJNlu6VOq9QSy335qwuZ00Sf5d9N1tkKgWP2mp8mTywcMN"
        "gMQkASrBR1RlK+KL4zgnOjIHTTUnfjfUxL7AwbmWvfQ6C/sUDUllrkl0jrP0Xor/ccZx5bd+UIcnoFW//MItb/3AjcfIq3ne"
        "uGAz+y+/MBE9ONtD6FzOIC0WE+qLyJ+pQMp+hwRU36Jh+8v0kntbsZohWGk7v/wi2HIMx6JbXBaT2Gc8JlpRyVktYS0RUffG"
        "Gwfi9F0zs8N/4TWN6f6cxHlLGMnS2AxBzvbEuS+kFwPnVeG4dwSbt+z5b58vKpgqDoYHUA4/1914WIW0O23FFYlzkZ/gKxdM"
        "F/7qDkLL4AgY83I8l+5gkrT7pqMJzCN7pYE1MmFx8AyowB9e3UOerVhzejhYnGxRvVy6qImTQw/NVljMEAa9HIW3sQ54khrL"
        "OCp/VZWvq6rHiOUTEeVE4lw+ZwvDtl+K04Jy58EFFjUBXjCWkilrghimpU0Yjh7freqZfVeO/QH1mPC3n+7fXb6NxZvinz+p"
        "mXfHoYMwmaOQ9qN9g+yZeNfxObW5lIUrkLS/JBYgR9ohPEzxhgaJ5u7BXl3+b3E4rXFo6vJSSCLu8D0x2x6LOmnXJNYjbTMT"
        "hscsHXyYqjyrWDvMV2bBknCtqWE3uxcEJOpnUUqnzpFojii0FM5HVz2/sIIbDtK1tSU2Jlo6IBOjap44oxUeLDOEdClsTDfR"
        "vAhRb3IivuiN+Q4WYJ/5ueHtAptzxjhsw1uGY7YR+k7bCN0opeFbECsHujmM2UIyTg9PEopRyRZkM0ZaMkNclov+mi36p5VF"
        "5WglKUpf96dDpBwmBSxf2Jy3JL3lY5jTOUG+nF9xHGG7zijiKZOyye2DEz6byciemNZRVKkF8TC4DObl3FJx2yNME7F0hgYq"
        "SxWq4OMSVIy+VTJR9UQHSBgGTn6ECJ9fFIFPlI6qupUKcL+wR5MUtVSRpLB4znAblYJNoZOen95Ncbcr0OGmMwd+2E8iQzC9"
        "8SOX/Rx19BMXGWDY7KeFuwyJ8TXj6UmgNtC/rM6Z5z7zggoZpdQqr8nNnxG+OBe8Ee3OEz6F4LNMU+0NCFoKe3c4l0vosVJl"
        "fXWcU7nHWrE2rgDjbPwrU19XSQ8n0+vmcj3dqu4vV0+utvP5pypnr7Y7BdGATU2otWz6tG/NI6tPRQdd+xKCmjlDKxXRCWG3"
        "jj4Cxp/lQI5ohuUAsNDGBf1DvLy8ycRmtLVgytAb0snaLESAvyI81VHG5B6zCfb2nQnCmIaP41huHD/OiuVUEFPRkPiU6A8W"
        "kc2PwPbSl5hMk3qTw9xZ4e+y1iB6ltEQTj/lbTjSUBklz1vtC0O0qyAAWRHQYkFUyWK046KW/nmpJYzBAMg39xC0twSNVxPd"
        "RUZGktaWWdLMk/iiUh2TUnY+QZNZwo6xPy1zaT5/21jGB2rnvHmRsFwuSw+q0sZ568IKAMmYWSheOY7Ef2apJaOF4b2RzFLq"
        "wlKbvhzYcRxLjuyt2jisQlTFuIsSS+y7WLC0unJj90s3rrtGHGvoR/oqBvcxF8ftoW09i+KsIHN/d+f+x3lVm2j1+TPLAplF"
        "jlJJSFyRRNWh2UPgTwPBZsqQSsvSTapdVXL+z9XkqTO4IzZlVZGQdzIJpOcRp58XDR+vr7wYjZPaXBCDddE3x+EYsL3SaUA+"
        "2e9IYxArO9h42dk/7iZ5YXQeVccKi5rnY04le2iK/ZIvo49iMwVTiPkacthX0Sd4VtzysnMMXyqdPFafi6/omj5sFyjmCH0J"
        "lE5NtAoIH6qbw/LVHbYOyiv6pC5bWAxZdhU5DK8kpi36ZXfuVKJXpJ5LzOWG4QLxpQ67Z7CUZEabnjxW9KFJBt7+8c2mFfYF"
        "h89ZANZJaCEAROzMZLSl+suj0vbCim2xy4B56/szj600+kpgrhuJAa9iG60yII6u5+FsESt43ajU9lTlLSEWLGyt1ChVsWPc"
        "PzF2GW2G4VPD9RiyxFylZtPUbJMJWgJP0uk6BD8qrOElN819JAjheLc64SpvYLmdAKnSQ5jTGIlMvGtXO0nBXYivrjHmacvC"
        "MrJAuzAkH196Yujp6CoWaxLctK0QSQzXtKKl8zEBSHU8URrUgl12VRkgWg3YiBnhErCthtH+nqhdCGN6sO1cVicJFcMZI5PU"
        "TnZsIpaig1hD0gjo8423RIJk/stiKPIeZ8IV4VaINquqW7SHu4MCyxAwpsIq9u60aN7TsqM9vSycJbZQLrF6hjLxmdKwTFoo"
        "5MqGxq44EjMsGayLKG/5Xffkbe/obdYRgh8eHlU1nyt2lsgeJGU5IxdDLgfu/0UpZUmOXixH2Gc19f8CeG88Lg9I5rCyQTAE"
        "Y9uNwhgKotlMuGKEDKCjxVhdkdYiqcU5igJtBDZwCo+5P+goZ4jh6nYaDiB1IU2HaFL0/JuU1qcryHDNAjpK2TwELUiFthK/"
        "YaDyxEOyQNrYE6RQUE5xTHCnnEZCrV2HTCHmOnf2MBiNfOj0GmqlthLKkcZU8Zut68ubOiFbPA/G4ySbuTlq4BYtjC0moN+k"
        "BHT1ZKQE2bqn3Vanc3+mttW//a//m9pQZb6sOvRn4/CuQkIGKSxzQpN45ZDYvm2yeUyHJlF9wR3Pj6psnC0r1og4r+wKcr56"
        "LMwRJHEWbUwOeg8y1taZAyXPnClANFOPFmTlvpEk+XeGHOvCj2kAnAGDM2sL1UEYas61mxw+sHHDWiOLbKckmg/yWo3VQ9pJ"
        "zjKEMHM4FDAQVeagCxoAU+i2Qp7BpDcrhxRiEnwmmsZVNxxw+FaMSObKw9WvqWf4KyJe5SikjGIluVs+us8PzSKkS2kEuYFy"
        "Gv2tZmcQXDUwYzdwkxSDS5kEJYJP5OEOIlrdOX7vrgKXciObA0UcsdxmQjVaJRiCuLXD/Z311fuCeR51R5Vnd7STibTi+v3s"
        "TjqJUEYISaYvNN+/vbyhN+Mca0mu5jiT0BFk6C5cfOGqwRJ035rJbVtJ0UPdTw1HNb7/mcy1th7pziCr+qqxJGnOhdKhPr6l"
        "kQupe3cJesRwH0gkg1UwOQl08RRb88FjWxVuHNN3BeaXK5VEsb+q/ANie2umpI9AvjJ4aI3XYa9/N08NNk/UcRSEUTC/a+Pc"
        "cxwMCP9c9zqs8rUmOVPF3WVJde2yUDEIZ4EfpyU0JH/S94fYLjA7VCVflD4Cn7J0xkeXJlM5UaG+b5bVRFISQGWgEk5+Qtp9"
        "HIKQWCmob1oUfbiryokoEppK7gxdBMzJdCpl5jK1zI2CMSEx9YyIXwi4GHCtks39FdqB+jm7d0j9LicvIZX3YR0igeeq8KBv"
        "dIX7UkMYtZJapUxamXJBtq63R73D7ru9Sj4PSVFiLwkpMQo+Omm9rCUul7BrlrONpeOa3TOe4jFJ0hncu+6g8dfbm2gwiFk4"
        "IHJUlodVSSmnU2FI9+VNxTYxLicB8W4TWxcbVtPvAqyvT/uWzvfMcSljoZNgZaD1OEyEo7HjQId74GBiM75cJSrhgnPcesyZ"
        "vDGGfFeEq6Extib5FGs6xccpMbI9+NfUkUnBLM5SJ0O2BhUXrqokjwpWGYcP0rZTKsq5kpVFk9RMVkIEki57RADMlijLDF3T"
        "d9uXgmOcqV9+McU630c+p7B/9csvmERvqron7xQambPyRTvwWwD5NnGl8JEGkYVUjgHgj4M+nz/TltP3Il2Pth5R/EFbh/rU"
        "sreWr8AFERJFFMPysN+bf2R6o16fnsr9IfkavWhCladdPPHgiYPwOKSpUKvIviCr7sExQtZUK0E6Z4HY6Wn1xzdmgjlKMuRB"
        "5qEwlBN335/r4PUQMCAGwzyJi0zhNHH20P0XDxJtWkhoD/BWAs5p7SCmDrhjPpdTenZpMq/1PdIAwUdw3i9rJqPgg+ZEAeAs"
        "5iy6kqK1d/DGhCXlMA817c6i9Wr/IykB6D2xTiaPVwGLMrzzbr0UwUWkGKryVm2z1tregtGRP75oIruczF5Cc+one93dd3u1"
        "ybAixB7BVG/CgMQuLB06pycFt5f9VP8/3tGIIn47sdKISBSfozz4lZf8J3V5g0VzABeqqmx9CeTgxSHieGEIchHIH83B5cMF"
        "5izr/zLBkbhfi33cBC0ToUuwu/zT6TPYNthWbqsfkxUURXLdIdpVbn3TVGhaHRUSMYaZZlLjC/3lZupE4MWDIFhO/AYigiod"
        "3pgr+sBTlZzS6IMFesg6Hz5bm7q4cpIajFEsQbC2ehph2Z9GgmIkVAqaOvelxXqqygyUW63oTSaY2+FGz9sTETNpApDgEAWT"
        "nF8yEUg7w0UnNciazUr7wj4g0PDsoessPiTV+T2Z8TLtroHf4RsnuQw8hAinKAkfKb1sLkmGEYKNZClnjsxrTDXahFEZNWrr"
        "zVvV/Yst/kFqQIIghlAKU8dmEYGFCR29ZAZQ14Sftu8pglHScxK80MbMx4Wh8V0Wp7PMxzr9k8xRJvODlXiuqRPPYfp1lqOV"
        "uawSZluc0yqzVbKY2if5gPT1BWGxzj2XkdyyM6esDBUrkv0kPj1EhJAnzxJirVcJ9UCivCVWJ2UYP62OW+d4kpkqWTDZFchV"
        "MoNlCGx5muQu47PCwk0aTEdhWVuj0tU39HWicUTPgLhGpH3KHnEXg9LbAKnheJtKgjh78wm5G24hr6kXXxHrrSFbGjvl1K78"
        "j8MAEeYM0nDiMCpaKIHYS8w7S2R6I+Lo/GX6IRoxTxDUb7hlqVbXyUjMXPC2HWpPRD0dqvyUKPzTuMKDwniqgHPebrYueO3v"
        "SXYV1uD9kckIKLnMQtkSVvfMsPDqm1xPGXd1V3U+PpOMD3NKfaQaetZRH8712v7vcGcr92Sssqbh7xm+PXShgaRPLaKECOYo"
        "X+J2aNHJf4TuimvJyAP19ZXWYdhjobRncteXU3n1eNEfB/EVa1jr5v36BYhngbWRs9ibUpq2I8CauYmNOFGRpvVaVRA/RLZ2"
        "muR0IGZs63WD5OSavXuN9AaloY8DJB0wOtDyI9HlWNyAXdf0giWwy+DGn2apu953NC7xYTLlCy55pCmzcXjEumZS+qKWS18H"
        "oP5sNYwsV5lPAPJ4jwR+EIfs/E39W8fafFSW5ArqA5X8aepU8kk9i/lU0hFncEXYqbY3N3Wyw8kNIsk/jfVXRMqhnVeyhA5u"
        "kX8V99BZ+cJSr/NJE9NsrLz0vmjqaULALFlD8gID1STs9Ger6ZTwmZQ7irb1NM71j6Cg55kNr7mh2RJijs/v9uzyaVFgcj0M"
        "SKybyWQyeWGCL9NTWU4cCTNPVQzluJDSqNouQJpp8BEdwt2WT3dO9o/PTq2Z0W6u+sW51LjII4TFfDmv9sP8KkVJ3Qla2RQN"
        "c6iYMoF78U6CIVwhos9v889JVgLBxudbW/w0QUd8+S36nDM9OngvSUbxMp9ZtEbTRsy/PO9wx6KO5kRZG49ZhO1G+jztvzCy"
        "35N91DIHMRAOCz4vuKv9rKOamaeZ/JT6lDI5ilyVnNLw4OSyh+1kFedcpwTFjIE5nyC2uA84FOWTzwd7IEeVhfB41bi0NWWr"
        "Mz/CyMRdzYkKT0n0IRo1TE670my3ZehhUokA44vZJw/JCBY4fdIGxQe7w6UJDUaBNIA1S85hDR8Eb7JpEu/YPIsrs60j5UEV"
        "sd5Lo+Ys/nEsz2KUWa7n6fNCDc4YLizGJyH12bURp4RGNHRnUXgTwEhEAhJuVAlfLBACzNjLJ35FQsCKJcYcaLJ1E49GkU+U"
        "5S6dTT1U0rS6codLrgdNjSXbi8YB+haGc0INb6aQgVYOKPqpDkh9JvyjcjBGAw8+iiHklyRKp4ZnItSak85feK6I/ru4Pmbs"
        "7Hx7bBj64svBQra68+fEe/RLDW3MYZCNM8VkNoo57KNCCoUx9ZNtMTE1Ooh8HWiC1gJBsCvawq4B7U9wJAZaIF7N9MVttRTH"
        "zeEO7vy4f7CLgZmO88rq0WAGcj27DoAz4YKjb3KO39iPsZI00bshJCN9DWvozz02D8wRB5aPAHn0ZUKRmDDV+HDoZkmVHrD9"
        "pKJNdvpUUtLb45BOdgo0zRBZlmewhkn/NKiBeNizVQPiNnIMS0TpWrH6/NhIq3Zed809r7wbn+8MKuvaXVaISM6gTNGUrgiq"
        "kHZudYEjErtCW5JeuAatcjl1Cs/aNLChS4OjTUioJ3fIXBetd5ZgFoFI0rcP1LokA229VJlOZrB83SnSax8/vK8/uEcO7arY"
        "UcGV+mZYeYwR4GBDq3IcxUD5BcZo0hxpblGcc75AMHUSEA4TiVWSaV7KNNVyBFKvWJJo3sp6rTnieftF40ITWsylRAit8pVW"
        "+Qwc50TSf3RSr2F2s4X5sNxq2PcGYU9nzClbvtE9Xv5eKrUW3+C7T36T4HaYUV7wx2eIqhThk/PlaawKgJhVx1R1cumt+JnJ"
        "cWVTkK2li2TmgOeBG4+2b35mHQt99NlcjtLGab34ytSSPzzPbt7BPosbOT/4Do2uWTm37Ino2B+z81XsfM+TVNRYBvm+qDFq"
        "xu6pRZ7BV2y4Ra5TS9foiiuIfbewmazuaBCybbKfabSV2lWzPd1wyrRxEfkVx7JAPtRdIQJpI1psIal5wUmQqBUIL6bNMrMh"
        "Y39K+1/JmSTFJYAEF3HMWMxeiidIKOJXNxioqzC8TuSPOJESCvkBi9FpJy0ntEf3SChvgNwCU74QDTBXC+rhCkq+RKCdVZY1"
        "kjrFDPgYq5qcPrDWkFYvqvxEmbMIbQ68vSJNxfJVsA4TcgcO5fyRoJbpjGUnawls32NRXz4+uL65//SgYU4PYIO/yRqWeCEy"
        "Fv52YuDW/GO15YfW6Wlcx0yZcxh58jRWrUbDtlfoP+kRedK5F7p3SHgBAviQtYlJ/PrP6dmPMpmsZfLihFgfHp31kJp3b9ep"
        "FjJlq4C+GlVsUB4Gw8Tf1MkjsSqYtnwJ7dwCy/HyGRPsiMhbQZLt0/gl+2JMY9gwWG9ZBTLyR4tYO/MYHOu+3tf+q7FyETGf"
        "D7WvCVad+QwtSyhKzyqonqAw8BZHaonUz+hhXLmAYNKidiWiBWoXzAsR/KwnF9x1aK28+VV9Htazp3e5uS3Ur601n0H2mM7F"
        "OSSZgLJQ1b4/Dm8rzkOYdNzhXGmyIlZ36omjQWxLGSKn/ORIQOBOLnd4RUlE4M5yhvCK4jsjnWwq8MpPjnOPMRNzaFk47qFz"
        "8DG+K6BU/njk4pZMm+1LlmPvrR/5WokXVR+uA6xqm5Wui4KW3JSYLaJLnzat1sMBbYLcEvHcVt+M3zir707qyJIhdHLFccnZ"
        "RjscymCIiiwLxcY/0ozC3N5w9SC02qj7lb0JjYYty2uh11eKajlavPKOZg4zOKAyLbJeSgRcqy/iqB6ziiKxlSP/UkWctrww"
        "x2YzyQoT7qn1xsfzhvud544unq2tV5ZREYGaH9Xe5vYXt1aAmtsaNZdukxaYNfPHoX2favliuUOR1ZOqecoSPhDB0jwk3SqF"
        "nEOOAb7p2NHemJgzKL3ahPFP2RYXDR6gObn7dKpMnUQPIOWxTxT2/n1iCBeb5/fn43aD1P0P3g5P1JmJ0sPC4i0LMhF8hAV4"
        "W0nk/r3D7uuDvV2dl489fFiRjXyX515Ds52dQSoIjf611VBx1sWTCIc+gdOTICuS4kk0kVOmummWsy7VzNRxUhQWMIucmC0b"
        "RjwnkVjXcnmAtpGoCO0ejbzp8v392Cuwvhh9pRoMdqFOiHuDiAPxfRg7A1rHSyjrOM4779rPrJ82xensPLEqm8WQbGGEzIny"
        "Dt2iUsudkt6P/7wcjP2QW37KHgdwTZw4JSeFH+XqjH0aZQ6yrDLJaVYlc0z12P0lQWwI2yFgJVvt79lf97MW9opTvw0/GzyH"
        "5W46eCkibkO94neYKL5EaiPvMscQUQUyyjmfiaVQJXckF7qzROhpWMB3sJIEIsmFba/WerHilk0/a8CZ47Vhh5fe0gq2V20O"
        "xwyBepmY0pYF99SCJrqsRSeSvXjPzkFDPMrGCsWgcJC4RTQNhUiyJm1oMacpBtI4j2Q2t+bAQihnIGcB4nDL4JN9puVgw4GE"
        "2wqngysuPEfDUJUn/nShtrGfm/yLvcPE4YGvz2rnnjHf2bUVQ0kBo7xLL5i2FdFci+AqVeYzKl+T6EpuarPE5Wu7rXSPD0lO"
        "Pd1/R795TjTZot2N0CKHEm9fner9S6N2kiqOCjnGU+Xr94pQeHpHeIuQTIjusBhqh3TtryzGAfREZ0xjN3+FIHKSvQyx7X75"
        "BS7KT6z7y3yuM1V/eXeg5sjSaY7l+IKfBUlSnUsSS74CR0w1GNIOIGgfuoeS34UWd8i5WllST1p2L9lRPJHnscFn5rRIQu5R"
        "v3sne6dHB3/eM8nXjjuc7HKKjdIi9NogorSpE/eg9c6KVDNJb2prUyu3TJIjt8uOw8fssNKsUcOOpPCxk7wBfnFWxV/VugXg"
        "p1rzJ4DorFtZf447GsDLxDg4CiRvjU4TdIyUukQKjzsPDaH1qBFIPpxUb5v2mL7lgkTAOYqThydxEamq6PnvT06P+SK/BASi"
        "J+/CPklM3WPGDCqXMFjtV15mpGe12Fktt9jL+szO/gmU6tA8mAxYs2kuAfRxfvrFgaJD7KXlFuSKSuv+vVOayyH1mG7Et97s"
        "7+9D+oim7ZRAPqbpRRTP8lnD8Kw3H9YQv64wb9hAbZGUmPQe6Xc6aZJ3kl+jWyMq1WlpakjNk2O12JowKLFqCMeatCZ/mzD+"
        "eDNEiux9W/s4GasHS+jNzSKEszbSm8Q62TDJ2qRiZ22kjLQQqvXvgWyH3sR/df7z9xfffl9Pvq8LtMK0zBUnySh1r+0wu7v8"
        "eZn+FniU+7K7kju/2CS4MM+YUVWZlSnaataNGSLyrrjci2gtfocBDJG46mgSbWoZfGnhzF0UYe7UYybgv/yihyCclegy9KHE"
        "TZ0vPw0kZtY8635IlXBIiz8FOVe0cEpvcwINT0Cs/MlsfufcLxmJb3iNDYXlyPn5vOv+L577L0gj03Mvnq3RAmHSCxqAMwb7"
        "UwJXOAwvX2aO4bVzGczp73ptnX65+NVbv68fIpbTSAtI125naZZLiSeds7brEC88NQmc5wVLWJflS0QuWGfZf4JVsGQlglim"
        "/9H0kIR1aj7Zqk5pwIeVxQQBJc0DlOanGej/MZu730HP1jjUJp81oFRFD4hY/iyp6az19a59AokTDXKatmTCXJA0l7O/uhBV"
        "3Vhm0OmBtPZ6Dp/yUO1WRVifvgDuDn1Zf7ZEIS+3NxwmchUHyB0Zha1SgsyQ5pL/269Fx/znq9chTRRIVV3Xiy7VtdXDdUS7"
        "rp3tHqAfnwjFZ+Uah9H9BCnL/1heu65UxExeE88+U/hZR53/5lBZp712XXXmw32Ud9rNqjMOb4+xwXFbzXfara1tvD+7m9GX"
        "RtXBNa3j4eJEbmLQo88X8BtbNypy8UBe6bzU+tnUv029I5feFIPQ8I2mKFxtMRtyornS/8/em641kmQLgv/jKbyVFY1UIQkk"
        "ICpQFpXtArFEgACxQzJKl+SSPLSmXEJAdt6vf/UD9DfPMK8w/+dR7pPMWczMzdxdCxFk3js9mfdWAO7mth47+wLc0w/Wesrk"
        "SZJ04adt1DkHqF/oiFL/MSCsWMR/hmmP2Y7LcP8wm2JprwRA6C9Fn3jpm+TsKvZP7bp6Tu3UrmqEU9yfWGYMbswrmTFAjlkR"
        "tJZUEMzYeiZryBdN83TYmCWaJ2lGqOElmjtbNhdyjifDjCiXEN5eBDxk9BdIycTRSoMZypxqASy0sjKKhNPA44xkGPRuxtCs"
        "FLv3iyRS1hATgKE4PBkm5hpa+jO0uRR/i0XsXYWFJNeAeGtV3QgmLFxIsfas8SmKb1+SPY+jcVzftGnSGA1/4d+CfzSapPiy"
        "IMkRn5Af9SIkLRoTipY834h3AdhUpgcun1voJWZE4z0gcpsi1KGmHkP0eELDOS3i8ZWJqOT4zBXXEDqRG4jBINSziUZqUTTS"
        "3DaoYC2R+hGf/dZ8T99j6mQcqDEbvYVwmRhRjdlYZeylLb6WUM9j8AW9eGdx9XYNc3wTqljmzgdnOkcZJ/gmdeEn/WVuuK65"
        "ZrOzXn103j31vd5iwfoSNUdOo+f1RVJydWHhxaqLb4ejAflHc2XTqGTNuidqukjA1kTq7e3t6ODwMPGOfBnLg47nZPfdvjvy"
        "6udc6hH+HOMnNn7Bdaup2cnu5QXgoA5grpXfEmJrMMN0IRF6n0gn0KiNzFKicP/w+wpzPtISmF/TJid8mnCKdYybXzw3aLoD"
        "LbFs8BtPbF2fmHYm/nKz+gNmtKHPSNwonBjwcWJSmh4vVjXllawVPM3/XsJ/cO8Idf33U5kuBR8HSoYSKbxXlChsTICQCGXN"
        "oaG9oTWCCxtf1nx94aU2b5BL2YonvludwN8FIndRusezZjGq/ex7mHKGwDvpd+Gy51KcbMvle8IP8ykhP19iuQ7a/xWfXc8j"
        "gI4p6qD/pCdCrnwrvDV6NgcamdWh5HKeDrz0lfih6oSgq16z6w2FVC0cX1gax37Y1ABNnFY2SOh13BqJoEA34yL9Uq5ytDbh"
        "UmcK5VgBlWsQoiOj2FER5yMyjsrqCduvg8/fEuZ+QXvgiX5HsH2Pwy5hYZp9ic4Xo533Pt8PPbxPLEXT0+Rj6QcXgNWdXkOl"
        "YBOYPUIRFmyOSJqeuponNbwIW++iM5fUh/iEUU8mprAymCADg4uGWAmoNlAGEIQMPDRK/Rl3cGMgOokl9ldlDVIUeDZqsFY0"
        "6IYF4LVPhHzfQq0UeggoeC6FnIT+4Rxm7ufE34Y/J9A3bJb7+88JF1a9/bfh9nv/54RhD0Qeg9z8cLf4Ni327UMKz7jcpVSL"
        "mB4FrvbY7Rf0QFHoNRGPUuJOw0AvqlwXm8OEeZqDa36deCMRwa1f6THqdzKM9NRtXsJKLpNdR3mNc8zbAuhn3Bb4UWr8AgMh"
        "GnVGPZGoTmQ0nisJzOT9pZ7dsO8Cq7zQvCvZEkrdXEVV4TCug6ywBDYytecMtV3cpTJKS8+33Xg7tfo2UJeHTMyGe8YiA7Pq"
        "LlCdsyuXbrOe5z86vy/8RNPCz3UfFL6BCxYrM3++Ivwhphfcm+4ABTzBOuF+G44U8DbsBzayVn7ur1gr/30lzPNvzeYOJOQL"
        "kEjGZWwZDM2khuhIKv2AOI21MGQLdyrBB6ssQKm51yBAQOwFFDWHKKegWW9iAFrDa/N8iZZ0HVrofTF70rNv1myvvJD7NGMs"
        "hRD6A+nIoDum0br6sYLSuQsYSSFOjFBkg4mIxtNCBK1kkGqUHRcao8EwOD8jIEh3lSIvFh4gJhZvdjkmTBCmheSLKZI3cEbl"
        "UFUTYTc1TN5VQ3t5Hu4F8ATAI/sqwRqcwpD1MF4viauKbkeMN8E8/wPB3trdruBfgUF0uiogV3jZjtvArLfavCmrO3v7wKRg"
        "XqPuM9mA+pinjdgsIXbydmN+SzQAAcrqDdmDA5ghF+nHyDXZTnbLQ7JV0CtDBXZhOf/iyckFphQ4Pzy/KJV3Spp8PhiOk8C4"
        "pi2mZ/jVB/rqA606o3tdsBSsyiOYfVAdYTS8YRdooEIflVXlOhJTV5Y+W+fPiCzjsFbS5AkefWLWqYNHb9B1x+EeNvAVea7p"
        "9RHEvEHaHQ18P4DDSGFi6mMT3+wKZxiDjmvrj1axpW+prH3RqXei7yPBcvU2lRAa6rHzdqVyci03NRI6n4jWzRJXJ1k62aMI"
        "tLT1xX2uDUhCB6o0mgzHsT5pugsbpxYTk6/RP2IFvybmf0whTriOmALQhtdD+E2gtgm/CbNasWPlQ2MFaprSRUirPH8qbEEN"
        "HUJC6KYx553T70CDOubK7KYKVgDwM0uYRWyu+k6zQKLUZFKBHKv2ku45P8WF12nLkmrqSJtoJgfTUZtX1Y2kp+edllPly4uz"
        "JAEQSMhPUg8fu8awPZ7yMgfrpovEvmqsfaIigeN5i9SJVyw4rM8Gh6PSzgV5gS0LggEOvPRnqTniEJiJ+/BbQ0oBckW5Mqm8"
        "aZA6Qai4YhHaMkglFrHQFkxqb4Bdvg3DxMa+yjp1OK8YbBG+IMNZqibOLcCRjAORjn8e8GjqLQ76i70PzTgQndntPLhUsClX"
        "mo9ZKXMzSlMmOK3uM3F25FgaAySz03Pz+pDVpvjKZyx5p+WYl/6DqBVLpJbddnfWbmM606nzvOSmc57HP3XXZdD9MgRNGS4m"
        "fUqeLZxFCdchmsPSTbE4ZyN0rIDLAmf62C82E5H6W9ryqSqAFAqExVL5pYPs4ceJVLF7FSe1RRqhXibiSSvFpKikxh4zDT39"
        "Y0yeoDn7WG/rNbcmvptM6dKJX5+43xo2g99WMR9KKHZG88pfPojD6CwayTFDuxnbdd8dU23rzLjbj9MArhSwvLq1ogl9fXdG"
        "9Cq9mmVxwzlzQhgKXFW1nxaGiwQfqo8Qsmheseqw08vKfqnKgRbSJxit85lJrKLqdDuqv3nXHbTgpH+zpIZl1HIL1t/+nvjR"
        "+h0dx3NZizQKCi7HXIQbXZhXKabdx6xNiN9o5ljuSoZfk2/yYJp6FxbbY7QqWhvp+L6gmaEBoLEXdDerqdBjuOO62LKG+Lkq"
        "Z5AVS45vpPUrG+rDO4BL+hksNuiY4w4x9c+sjBlPK0Zb1B8l1Mbj0odoTEf/rKxVYe5VoicTWSSpLrbbbFIlD6/h9oYDPMZU"
        "YPWPiZkiNQhcxhmv9amxpAuiOZlq4XpZfbxlu9bpyflF5eTy4rC8X722y6jwzm3ls7mPn7Jr2bXV/Ab6pI56cC+rSArXrMxX"
        "vXaboc9pDKzCj2xbD0batfZOKtd2ZRf18kZHA0sUzLMyPSrHMh45lNumPuZdqZSO7IvSbroECKV4dHh+AFgehsdqg3CVIjuv"
        "tlYYxmnn13HnA88TDvHCVA6iDFGSqQgbqGI1p0obnXpXgZmcVEq722uaL8npquPVq/hlVuQPk04ZyrEEqdZwQWs1tnqPzzV3"
        "fDV4ThiHENjCywlcOJjYBE3hCMoFS89ezLsS7iLBbv7w/7B7G7R7gKymbs2iQpy+CpQL+Q0KC0okq5GY/xwDS7yT+U3VnuC3"
        "Y48r+GSv3ZpdJ914Vtg1uehcaMQ3GUsOBCLJCH3VhC9CdCiBllAbSttTBeb+ndhxbc8oEVBCbOombiqxLl7/K5V+YuM4Z1fp"
        "kfaf09k7DZh1zcMyi5Shf+oNgS0UY7YHPXd1BMC5mgWsturACkAKfnEbVeqNQK2jwVUdLkWoVRY/x3NUDn8CefLIUu8PXGlz"
        "leaFMrB558XxTnja+tchbbxokenOaiS3TV82X052naSX5o6p17CrH7PWLnDPY1cqBdmXjHZr1GS3Zt453JmnBPn4rD5la07n"
        "7/QIMRPTkXbCfKC5Jlr0JpR2kJsjaamKO2S0DiVA1V/xWhPa7zgf42/0vR6GxncYPM3pArhFnsd9JJJSoT7OeC7QkfmRMJpw"
        "S4qaCtZb559ePTSOxF8YeiWQm/EcHwXLVI/hgonWem8e5kmk9+qLdqeKxm3x68h3EkAlE3+T+DEBTFaOaWNw3vFIFwACvd7D"
        "3l4MagYYaaAWOJc0SeOkOSgJc5WgQ9g1cGlozGgQ/Gl2i1OYbal8odjYFhDNwIImqQ/sgdbB6dId6FeoYGlWvVdeb9UhuoyT"
        "q1cwo8UYaMnJIl4in3Sj70VYa9neHZm1SfSutiKWm4snwrFbohhp0fEiyQXHxOZoSETTDgMZ+QeYYW/E3cfYDA+AAmSQAoig"
        "C43ZF7EZlDZTQG3PaWDaLSLubE6ZbzHUpZRlHBvjg/Bp7q+OwY+sJLhuf0agrEOKT5/sdOT68kGkfE/9ASnfUeUh1fQF012S"
        "/RtUQFTCKGNfH3RJNWSEKZm1wekEsJYy+rypMyDLcmBUiwi478wScTEVytlDSy/aLYAV1yKS64SWIgKsh46Ud8SwrMMTfmpB"
        "ChYfjWVcHZSw6Y+BPp+zMXCkGGn69XQdYhtCanddCxTWjYn8kTFK/ChkTrTdDtIIzaqrx/XVOKW9AOiwooktCBlpEiygbwuK"
        "4BGdUjabXUZfraeiiFM/K9swVoqCZzO0eNLSJ+tBiFzvT9q11aF2Zgb4mGzu+J00tYRARFpzhDRhAIjQBph1H0VNKxRafM3y"
        "I6DIyNoRhgsx1hsCg7moKDR8z4apMw3tmDwntSGGZVbfP6fR8Oe4T0hPbqW7USLujP3rLUhr8la7Glr5224r5ysM7SmbuoOy"
        "ySbBUVkODXBmvWsEnJViUPSh6Wj1w2XqHvqashQIffYqJoTkPGLGoV5wrh/WVthHRzoDIKm+JJ8hpF8wOrKioJGOUX2kVdZL"
        "BR7pUD+kM9E4SmQ404FUi04wSrL1J9Azi9GBYJw1OrSDpNeyvibQnX5jMFrxhZ6CPsNdcFCsTqLdpoa6dtKf6zVQqVgI5kDR"
        "il06faSk9DQmX2cExXLzsJ0bgwytFehjBXEX8WPaRlvK3KgMg4bT7rcZB81LEKLdWNm8T+V7aGXhzGKzL6J+8XSolGyZ8MLB"
        "JTbCeFoPJquj99NzwWqPx0O/sIrJLdEJhytt55GPLap084+eQ8fPMOKhDBYquEYHhw48CUzP/O66VMTQrtJFdbdUOsXjWxVE"
        "oAr9IFHO1lveTw1AY9UmXLDB6DmhfVQ+qRzbRzM/k89a3ZrGgWML0RdLy0mcTxonjr5V9MvEd0fbCYJnLKqA3olkKlXs+gVw"
        "MC1hFuSdFC78omfWCSkfJ2yGG3N5qIXO4wOYqjUcYL6wX36p+6Nmlcopbv+TfmDlyjFGw8cs7pdfflRp4nF+QCJHHtYjAbzI"
        "gBvULU9L65k485EoYEgVtdGPW6j8RJ7zsZtVNQ5x1TKBovjaqSOAi5q16FAMkzMdr8boIFIdd2ShMxczr44794mTxiTxQNu9"
        "nQjgCfkROoJYGycdhTgScpSXp4KHBZx8Y1scnO7zDIiEykx6feFHwpuPnBLALzJg6F8d7TWlZpwlXJQE2K8NfJkdlxbnwGVC"
        "6SoEu3jV8BzIHzsMotrUUCUvmDDuKqX2feKjB0LjGTrHGYycaRVhI8nt0EshgBDEV0lsRX+KCAIxQ5ekvyR1ZWZBCOJff8Yt"
        "RA+H+0J+be1BYgueBtmK4XHayq9thPCGCeAKGJIHFxenmPNYr3XEbuxyackEV6TD+XF9PpyoLMw3m+ITG2sOO3IFEVLDqmTw"
        "cjQaZWYhouq4PqxSBWG+/FxkXQnGWZn+3SAblC/Ih5vijrOcWKsaOH8mtZ60IADxMz4LWlABSyRNPw/lTI+Z+dTxxtXmYITI"
        "QAypJ9VTGOra8biKigb+WJpx0HO5PIrIcco7usq8XpCgjmAVx8JrNBlStDFQbpFH1+hIXicxjTRd5pQCayqbQCn08R+BE3yA"
        "bawSDK8ChpHNWFpTDE+hDv4p1xhszWRISMY8xo2NdfMUw3npJsOQX1QwD3UYgeeEeBki1wHx9ESlGYLCc5wSb+r77FpT1MOL"
        "WU0qNRcWQhUHNhTTE50O3QwxlyDCR56LyC4Jx0bIRgBiDG8kxDLuhzPjTpHvpI3JCDyP1w4ZMhyjTbZm9ghPpOax5SahDaBz"
        "F1GleaeRedBgNQn8JIapMQ2bjMh0g/HfLJSkogGpZnfJBhV+kSzJ5aH01AhRJ3QsFuTpnH2MgUQFr7LkbbytMy6caMbvVPHP"
        "Kmr7kuNOmlrzd0SnkSSFniu9DnQrm4QOUyxe0rZIzI5jblo818fnSVTJ3JO4LQ2EAyU5Bhy8KRJwtmuR61K4UgGrgPIDCgNU"
        "do6Ul6bAovL5oeo2JBNwBjcEV7g8MnOqrM7EVYqAZmOICDascsPq37MAe9nWy58vEYj9zEj2ThcN5pUalvEa/x+SHYKujZ0K"
        "EnxGGWl1YdImkC+xNfK64ScRVi/MgMfMdqFSLIaLmKMSi90HL0R91XLnskiAkIdkucxYAdlgeZfySkZkLsYBpsRlYSSy5uPA"
        "knJIEWB1nZqrZxgVHFgwTw0zm+lZFRKVOc5FjyL/ayL1mjKKvIz3mY08sNubDatIlFCWt9NKyoUrLKZkjTljzw1llSg8GWSm"
        "FQw+oCJywjYK1i2vtgqNqjvKBVsmS2qEtkwU3DVUTFoBDp0aAg7TiODehDYaxyloRdv+/X/+L5Vqnoxh+CCwGja9J3rC6nCp"
        "s8Mn2jRiqGMwWJQQitzU+8AISjMJwouiggTy1MNsSqnavI5kqs9EETL+NtqhnGOJ0tMTjdKppPMIl5n9RgZ6BbwkQo8IESL+"
        "netsyfc6/WDtfn9QVW91xacARFy977erg46QZEMoKfi4SsW83MZs/GzSoyjXENqaEAsRbE+Ul1ian9CWGjdLVfYFuLVcQe79"
        "SFJ8D+vooKApdxunR3utC+P89epmgUsLoEChenA4DD0wiSyxzdAkbpfnhuWIYDlt4oK5VR1RqteoAmtOtJI21YYONA/JgAQG"
        "hyQdMZanh5ZUSW3HH/eyvUDTSc+tAgsQR0MVqASnKCraZTDIB1eIfgSuvD9RPDIvGmoZU1Xs6LFUOWYE6bXN32q01gTS2BpO"
        "5PKrIFEkgaa2OtznC9ahwMYYrzd0vJGunJcdhAE+jwAv0DiCVswnloL6OA5LwJU0FrwFVFGVE3Sy2CY5Lf3dADYftHT7o1q3"
        "pGyihmDq+xg6s7dFrFykZF/IPyGAGVlxNYCFC6MEIdk7Hj1ggRC+gLdJCXFY5DVTVa6pGE/aQocsraynkWNQd0f1fFUhK2tA"
        "4XrB2uVs6qHU/GG4Ww/BXTiTf3Yu0M3M20+7LdKOirTub3OCRmcLefFOtDRBzFnRRmwULJtYJC3uNbxZG7hZKoRED5BduE0R"
        "h4Fo8YRQyZX+oJ95cUcDRKwcC8bVeDF0KJF6xZaZ/S+/c/r6RGL90J7BbhyFbKbIQWEhvzGWUmJz/Krw5pB9IfulpdCP0P5N"
        "3GVsSXhQ6zrYZHwKxN5QBxobHzQIzLZL7RgfiRiQszHEbxiWJuRBTAqhTxi/N/OVJGYr1PQPyycX8uPM7F3kUs2ho5k1L40Q"
        "K7o3ZzZxza0kkXRsgDW5CsbhyJJvQYzTAieYb3SAifBVsY4vy3MSCxxeDCcDFs2Ag3S6VdTICMkOwUzo+flHUvxl71UPy6WL"
        "tHx7frLzpbq7X7GPY3CF38kK80AyqclCaWsrauyAtrCt2CumU0ym7oVJZnYeCPEh5mlg2Rwdqrqh4bsDLaysPhl1q/4QOLkk"
        "/JaG4wQqs40dmDmLuAtsjdvQngBQZqdtr94GARoecjma6POs++SGPEzg6ewJ13uY7uu+TnNJZHy0R2UG8O/AzzbcR/SuxCeZ"
        "nvOUwenBG2DypJUhZTAnicwUP3//m++9uKQkR8j93Xr/GzavjgeAvfAvWn3wPqHsXrQXwVxxbpigGIb3UPOGbxNixx7k7LNw"
        "Ud0+bWbM6aN5wp/UiHf2ffLChG9wDQ3caO3V6eFpaS6rBZ+4o5H+yW7pqnx5dBQxM1kfrPU1PaxwNEad5jDLo8K+kp7FReWi"
        "v50Q1kBZb9f0d0NNCnVAZYXWYw1Y6jC1Z4jNxvwlQHEqbTzIhR/kH1KvAHQNkCkLXNftMiwDZLhOz9/+GA/WW5phrDKBzhi8"
        "JSAA/RoHxR3xox/lsEmCnWrteYzVJqcwZJWcJGWOEwuzbGOakZ1TMQlOF4M1UjEvKdZ7o0xXgyYgPxCh+jDoauUCyIHX84Bh"
        "JOM8VxqEKWdEH2OMGAPxS+YHbjojOBAf1e5OX1hknC60GDp1DFNAjwIYpOc6KKH7KiOg02qN3Ba6sA+aIDrAzMinnTYLswN6"
        "mOnCh19gAxyrNhpMhe7VUZtDfQGD6qC/A2BPKlVrIbYyrf5/OMJA4EdovucbOF6LsSsaVzBU01ssO8SyvSUaWoCOBLrR7lgI"
        "7SyPfrSWETSk15v25Vsd35DB9FuR0bK4SaNxdIVgk9eya8bZUFpAmmVhsTtsrTuoESrDqLRJH2O53GQs+gOsgwBXS0STA/BM"
        "YGsZBSWx04VIETu7T6wlHrDn+a64MUW/ZbqmCH2etwPI82WHA9QW4/UMkjEt3CYaM4thrXHpTxZO15iyuIC0aemQXX68pum1"
        "makI68WF89NwIs2UjCCU5w99hTzKpNHsOiMXT3a1StflJ8K32+8bQokN1wi+zG9W19bW8H/Ct4DuM7z4yEgESW7Ay+k+NzvW"
        "kV22nEZjhDhU8oTeUG8kU5CK/wownHVcRMZVjJRGs4MkO3J0yoggEIsUpa4JrWKeicaAFQRkz4RZDPo/IaZ2UIauew3h6gyQ"
        "gH6RJB1hOSy2IMBifvs9itTiwjt2T04q1fODgN5taEyAXrBUzzYaX7BUhtdvU2w9vo4CSSdtPcaWsF8eRBv3HWkFfSCj6zj5"
        "aBb7jYHbK/QCD3nIxALuEtnTkDlAYZKlGXfcxswYa8CcaE+yua2tLXosiRRXnqKK5WH5Ck7X82WR6At7f7+0y8efVF1R1M/O"
        "6aV24Gkk4eiB+W/5zcz6mnVc88arfsQk2PSeCuFy0pP+2GkpgQ8m54ZFMRo++K/An2AZbpySlTw8tXeOLYw9nWIEBsKeFPUC"
        "U9jAsIajghyuUlqyPYJdScLqYW0I8vDDE2G4lBVoDHyKkVmHu20Nxoaw33X61V5tqNF3hFsvoN65tLWuF4bHqBlDoMGLCHhC"
        "MoDycutle2KkReJahMKbciWMDYWS0V6USeP/eAGG1w5irjSF7cC/Q7zAI/VOrk/RY3j/d+uTtWrl3I8pwyGeaofDtUZ0Y1nv"
        "P2bzTURE9GsOuDjt4aqvHgvIeWeafpNemi0dNI4+OfnAmIcCdFhd2EtfHROgQFiaYstmAMh8XDkbMLj3CIuvTldy+qojedzR"
        "5J1IRaE3vLLwE9mCf1lr6s8c/VkwTogHF415W0RT2p/oMb3PNxQdCk5KHZR+NAEvHjkktRYxsjgbHjotZ5aao2qSO41kjmQH"
        "QzmrHaB5Wpxxkf0I4PJGrnXtGREmkCnod7VsX8y70dyXvMQKPOYnMKXrl/ExXUQQUxkw21Yuv6YnEs1MrZX3USk/JOZH5PwV"
        "lXRHA6VUNJuoytgsBedIge/AK0ETj7cN8ThGnxVGC98mIqv+jI02LnDENygRfPB9qERA6lxcok0sFdHczSLeDMCTvvs0ZJde"
        "TkYuXIWD/Z/juMjL08A+8vF94ZNk3bW7IOY7F59Fbsi34rVYcXX+5fC2134UTrH31t88K9Md4/APkfTmCy7R1poVe3F+puTH"
        "mMLwv+rdedt/Sya9D7lUitO9/EheTwkDUc29RiquGNUl5qpZcpA8PVF7BvWnFBH8p1guNSzKwPV7ClzZs4iUiP/Mej6V0gOm"
        "UjnN0jCI82kyBsY3zt+f9JLUOCWu05Qtvn8g2kcUwkOm9eHFbcLx09ocl0H/0asQpQCYjKgKJAXWDBCSVIzXByt5LyjNAyE4"
        "QQ/JQf/+QQxPX4thuIP7J+3kNBRgzJ2O7EEhT70XPBs5J8PQpib6T6P936217MfNiMQSy5qb24TE8T2ezKMvd+p9cFAF4tyx"
        "jcdiWW0wHsMRuZi1aGaiQUoL3fXQehyw/4LLRv6bXePlUtL6SmIEHRF0NenP5fbnZzNdbq3wPgNUsu41vToIzT7NHfZ61jqV"
        "6CAWm7HqbdwZXG75cIfUnKtBauAJpoGe0dcS+xFdGVq8lj0/qggjantzFeGeN447Qz491yNDuTj1kdPwBmlVH5VNhiKMguvN"
        "wLyjS1uwKHNBfMwYMcSr+Ldt5pnV+FEQTKvVmDH34qLSDcYLIG+t/vu/jIuO+C2X/Riejcn5yW1+r+E5fauBLOgqb5huaEcS"
        "lYuLVdZ2S003peiGY3BYdy3JEKmSLTJVjaQ3Z7izQI3dp7rHfKuMVaUDEmzyy/PvFW+3BaeHO7Zq4Y+p1wAAWrXs42IlpfKk"
        "YzlzSgKFUKA0jxubmj+ni7HqHyxWKGoBrupba2f/EMgbniKGwGLmk0wTC5rzNPzBZLQwlUeldHSyf1g29D1GcIfQlCYS2a8D"
        "r5+MoaaG0h2bR5TusZonfkUJfshqQuXfPm5kax83hA4V+0pJhWpiMm5mPnHIrFCpLmnrgdHfvbssX9j71dPzXHXHLu8e7toX"
        "pXPkF5ie+VlSldEKD0qVEiY59/w6jobRAoSuqsN6dujnEoJFifsmru2DjBGDv6v4hdSPKY1t3NQM0iWH8nzMq5Mcxod/Dd/F"
        "27eqACtVLGORxE7g5qM+b1Y8GinzuV1iBMsnV2q4y9tq+yOKbbSdN2Nn1MyiG0cyZQo9Qkl4n+kXHpYJV7tXOwgAS7vodl3M"
        "at1Iwh9pkZIljU7spllOEhPhZ0Tru7R3LP7cE9WoJc4BrIFZdjAmRN0YZ9QipjKRKQ9Og0zSmdKTW59gD6eDrld/pvTRJNvS"
        "2z1uhpN7Z9pxbPYClXPm5f86GSA6gyuWFncsIeVLJ2BLV7DrlZVESgTuANzg7FKa8TuZ+BvqrM/RdSxzyvYTi2ZziiRsiOEh"
        "fhuoEJrKrMyVO6pZsE82NKLwvoRpAz+F9Vy0RxMrY49akx6Qaaq0+9+S731g5d0n+OJvw2wJfu7A/cTp8kqWs17fJ4L50K6Z"
        "O7zDyQLhd1jbwyJ7dpzVKcaWdH6xe3J5MbezoBKIWTpD6+WCm5Sehuj3HHKmosTOAjwl4MlYuqbX9/y2DKTLrWm1M0Ign8tv"
        "8CZy6K00uAs71DyUGC5QbqSzNWRRlGdD8bs/9+ElkL6E3+XaEw2vpwuduu4/wCrBvYuMgY2xO6/7iGUgjNi+YZZ/wZXoURGI"
        "PqNBEfhU2j1WfLrWMh0nm9oHzTGqnTOa9aPuDDVfI0CiVFsU45f640Tk3NDtjOuuNEYeps04Rfg8R/gkPMFl6iZ9Ym2viRXx"
        "4wM/4OJjKESA73X6CE9DQyOhWQ1TDgYYYHwBdDCumTgZZOMGg+68ML1613VGvlU8uTiwKuhT5nasK+RiKbdG8u+nI28w8sbP"
        "V8DVXMCWfoBWLfzDa1AlASOeDhMFkOqKbP8NZ4jRqBnFGGNFGI7h/bfcZia/ZqkUHbJUWMMdO1iASLDwQYkuIdmghp9yNJHb"
        "AhsQBEPKVi6jPyErcKnhHslIGLuNKnBcs5QpstZhU/UOC3jGV9Cs3saADqNHghy+pEa2oEG3oZJJTcaDnoPJPtFPIYl/ZkaD"
        "bhfpRCo7IweOBFemP5hKyEoi5RFlZprwPUBPKvHtIUVIqrbn8yCYc0BVUUWAjCefPNkE089ouBR+auRuQ9EJV6VEuAzm+/Ka"
        "z4TYCjLmH7aKK26R2WjbNBaloplBBiJwEz1YCQuL7mD1pl2KJ5QP7xwetnbMInSaR0VkwGArDxsTpHF0Kl0Oyl5vjoHqh/W0"
        "pecrYAuPSoqrJdKTdyNJVPF9A+gjFkIUOQSQ78bNna1xYXgRk8M+KB/ejE709EJxuFIm66WVyeUP+ib2/P8PXpSZZ7TrTTvj"
        "oXw2FOhQ3nZVTByriLiP3mDiG7oS7iwZzIoTnKAQk8pyHhZNWxOEZtaAeO/Yp+dWxItBoMqxabIFcKV9bajloVzLF0QItUGy"
        "I1jrcBYmwkKctFy0GPP3A8UZ//SfAwGJs3kdCjKgW2ayBmFY232Kh01FccdmWFmBxcH4O87POkVvYHS7Aw4Cli686mBfsaQt"
        "vRXlGiJoTIZx0+yAgWXvNq9vYAmgAkN3NPawam7Teh5MKMoNiNkcf2t5qRcjh+LJZXmnBPK8rB8QVzjg3so8cQlJUq0BV0r1"
        "2GXRgOBxz/N9Rp/C2TvAor5IryhkgRzWFwgl8ycwyAjiH06IHbSlOJqMMJsv8U0jg/ZsDr3EeD34ddL3xttB9UD6mGrxwhqM"
        "dYbrsmL+YG3l+gBC5a2vjxr5yNJM4JWWixXRMQ8SwcdiNnpKPGRdKcvgB466SIXYrgw77Zs5DRWH1PJkDnpZQZA5I6x9JN0v"
        "jA6bjj/O0D0lDBXDu21qvFsIg4jpvzYfYjhVaIzuSUFqekEBxgAHiJrF8gCiFTs4gI9mrFph8g7mQ4Eue2OZkNA3GNlo3DyK"
        "xP+GO0Oa1L5F+j7mbuZcVDF4TFpbzcHNa/WdbgRQ6qKCLlmLZKwoKYm3Q+pCmQ0HkSp+RWQoia/INELfkKFFKN4oFZOmWMEa"
        "SMozRkp2ICGkqbg2sj6GjAwg6Y+G5KrK7kyV88rpDsMeSHXpaONfzcZnsxv7/ZHW9rxcmdOv0+/o/cKfh/0Gum4ORjHNgci4"
        "Xb1v2vXzMfTeGreP6K3+VdRtjTaD/SXJ53g8SsIjJWNT0aHEkqW5MIFUGjPzwsZ/nTRabpL2W/YZCnuDA5KuPckju1g6Oqc1"
        "0CfwTyod9Kd92iTLo1juHiVT69efK0iqEob7Eo7aHGkGzsKi4e8TzREGm1T3KtQ9uthBD0C99ypMhPgvUbXN9BecsjEPoJKn"
        "dm2X2Yv7/iG66VNuc4w6pZjg4ti5TVFtjx/ADKf3/O1DRPEQHcQmEYWms+RILNRU8X7yWEEXD3HLj3p6DZ2+20VgbnjoF46j"
        "xBXKVJgz1kKrGwC0iECp+Ads4P+IJS/IFCW5xkFt4g+d1cvzUx1bxyDm88P9sn1UhYaxyDmKoBfjetGl3l1MqSdNtMGFREUb"
        "Wt4qGc2kpe0vPPkXnvwLT/4RePIPxlstTPtm4iwVpKq0c5y9l7S5wrCOGelE0mKCt2YBxLTRyAPBSllb2fZdC/SZwkTex/yf"
        "6cASn5ameEQoIEqjiVaI8VS/xOeAe8ooj6asDArlpuCOFiSs5UyRSCQ0DlD7OKD8SpjRb+J1G5yzjIOvshGf6Dh8WbF3D0+W"
        "R5ei9EqM7EFht4EYHseFn1wcnewvPxaWqIkMNOiAvDfBCnLjUWb949acAY/PLi4Wj/bWhRtQmCG/9FXLzhTJJdMjrRaHT7/5"
        "eBdBHi3M8wDCxnQQREqr2Xg9B3Nwk9OVmFBrNJgMAVXYJOwUU1no7QSVQQjuAFHMcVgUYsfBhSQlwj8j6ehhq/RFcK36jRpG"
        "9JUHHc9Z8aGz8+vj1giE2uHAD0RMr+4BFr+oZNa2Pok9Kbz7AVpbM+pg8Y9DuAXZPbGaQ1xM9jfv9+w5iUn0NRkTec7k7Jb5"
        "l1aOVRYWpG3Qmsv5J7C5WIPW6BtmFGwJUb3Kdepbe7qp2keXmZ2T42rFtUWB5b1r2qvrEWc4jW+yTcmRhfrNWJSVXMOF5tCW"
        "3vH5gKA74NlQD0F6DFnKOesDduO0ZUEBGn7H+R9UPVnKVuyN4eivcdf6QqOF6U2mWD3a7T8S+htM6pxSmoqfCSei7nPBusxg"
        "Lm7MQ40nyUd4KsF0H6GUhmNwwlYikhRHX5U2EsotV8+KNLmjybj9nHwMFayRUetI48MphkVSQ643S2WjcRfxJyYhRHUjmS5d"
        "qvLWUO41VVgjXCnfJXwSJNqmCDTKvfK8TTpfa++6en5hX1yeo8qMvYV56xwLi5iw2wCwm+KmYiFP5R/QeQzCql4XGEUtZdBT"
        "qCi00MBQE+xkOyEr7kYDqCI8lOJO50ZUdR7vsTiSFjMFnwRuGvRzJbEiKF2vNTeQZlNbF8LYNnTPzAl8+b6RfcQUClir673l"
        "RVYJLxesCIeXnMxvpkOF12+4T4mC5YUcLeSIBew+9E6ldoO35jyDNzhT9AIO8coJof0Jfygez/oKjVJ8eSNfaq9ivv49JaDs"
        "PsHQl6DoNtgP/dp0HjWYJ+JRpcyNcM0U3JcHo54DoOvKS72K1/actN30iTSAJO3VIgLd2iogI7gEK/bK6kpxRUH8I3HOMfd0"
        "Agc0CnT2j1qBaFvnT8Wk4WGoKd3tYlzTYkJfLo/8U0JbNHCVrgNXXVtw6QkLhLIyvj/puSOvbolmzDs6TBAtUf+Z8sgl//1/"
        "/F/VSv7jWi6/Cb8GnnM91KXDXXKdUb2dHCWqleTPjd8+/p4S4duPRsZ0MVFk/XtZ2t1kLkUCZ4+lTd05C6bv+VVWKyS93mzM"
        "6PUYcASwEahE0SSKWtyZvkHiPjB0JDuPabwXwWYdO0NMBSx5EtHaIvLhWyHOxAIGhmydACkpYHtdgEAsqBGAiDuSQCISrwaa"
        "ZcplADSD2nAjeSEYch0WeBILQGZRN7U53ZjgZELS0Kt3qpwgn7YJBKYxJX/QPMtEGHOEhiO1SHOyA+UKTQhqVW4oZtD1O24j"
        "yIvOmDXACXTJhcgXJIntazqJqdhbfDo79S8h6R5eLByiEOPo9AMwgHhBaIZsyQlLmAx19wLLPhBwTQszkvTBQK8anVTqcmP8"
        "SY2vYETI5U7uFUZ/kEtdZh6RpDbmvIwUkOF7uIgoBdyMvJgB+UjFO2iKmS3eHbFDg647QgTtKCtcwMQCr9YKk9IFazBnEeMn"
        "ip8jBFZRtgfw12AeFWEy+7/BEVtUupmVA4GjsaE3C9YbD+evOYex0yJlzmCCOCZh71wcXpUSSp9iJtxf/oBC3QbZX5PiilOk"
        "Ius6Qkn9Ncwc9G8i57lj4cEZH4qCzLMiF+Kn6nXRiUGUNkooD74gvHhE9Q1iSYFxvVJaACvwEORVyujtfcNCz0+yN2tYIY19"
        "R0NPKOoXBkWvkp8SoiyH7Ih4HQ2xvItVWtEEMO8JhhLev/cf1NBqtmncjpTcD5P8Yl9BmZ7mlGVaUf2EcXqkbOY514eTzmPC"
        "04JFa2SMTLGd8ruyxCzy9/zyC3f/yy+WqDYlBQeBZ5O51XyKaUQE9/1oiXqzIMWrjDsmiSFZ5JdfFBogifKXX8zMOXE6F13I"
        "iVG8BDU6VdiTFu440wMKVWLBnojq9KP69vtGamEtTxKdTCntnYxUDygieozI005Jxm8x5dQN2SaqV066oToXrA0h5zMTv7l9"
        "2AQ3mkNBBZi+VoOQS+d/j/Qmo5+cMRYk77VGnGe2oMqTtyJBLK8bt0yBLifNUmQ5ZqmNoCYR0IKWPKIQV6RXGpLpZdU3Bjrn"
        "xzGJEvqD8GXqOXD1QAJ5PwoXM4pHhLIbeUNC3ZGP2NxlRqhNsIYwyBsYUE9QSco2IkI8bCQoM+hTw5j6wwDzzrksksALghZ8"
        "P4+wCeo0u/E8KhW/bJxEzxkBC6uxIhmYb3NC/AlqTYQ8i+5McSHf37QhsZui1f0w2CJy0GL0xIZRzL7GKVkB3bJmEnGd0EkG"
        "BXE0KcKf9ti1b5acJRQySYwUTmAOKW9M1WvCFg+QsgVi9KhYGCWQ35HtCU1Gx9RWLmp09gEZtEZOww30akhgJBjWXJH5qYUZ"
        "iRIRJYty5pF8rMgT+1N81dk4r55ZcClhUq4i0EVWleBogCVBFusM2SAiNNr0jd1FpOYYmkZWm8o8p2rNibAqKG79cTOOBTaU"
        "bdDBJ0QouDqbJNXurxPoiLWcQnEtX0nWCJ7Pwzn1yQi1FQKvSr2F+qjvTmNex9+OdzIZBMEFJzmhj8U9JWssUXPR6azn/5Rf"
        "BjUeZafYLHzA6m21SyUeIyAvNg2xZN86OdotVZTmBXYJeS7cq3BVEdyExYiARwjU67tc/Pf8elfOSkILQxheEq7uxtwUgVAi"
        "3F9jwGmYuTMO8kW3wkmfkiSihybVqMJQUy5gSUHBCS0Jikz0QTbSgCXi8dIizFCY5wXoAKuOdlRcthBf0pQASFMABptJxCVt"
        "stCxqDRRf0bfsZg+iOOHPuKlgPidn9efbDXjWyUwxaxKhAboM9IVlzpG5Dap5XMIooeG+H6ClgjZQxDXZEyFzR28jsTuyXV5"
        "v2LvlhLmPWDxRZ0myWhxLaJ71XPRVdjze/iZsK7FW4cS4fk9yOwfYXuxKp9FQoowLQcmn0BkCWvuUI4Y+263aXiHYoZ6vCfo"
        "BSmrgrlTGZz2Y7Sgl6zHpZI2a52J4p6YkZ5BVRR9wOmlxaX02yRBaCEfeoyNlqh6ThUucRbfW4iLu1kxGRdxxQqzsheYiCv+"
        "Fv5ppblM2iYLdIntWb5Gl06kKOEBCv6vFG3eN0KJDBIzID1+13S3Ct8dkznzPaVNQoMffEMZ5RYnulmRMlMGozkyZNXMALLF"
        "nDYJ9MEhCoHO3z9aWDsI/sXSiFb+R2sl2kmLv8kHfuMrSK04RJpmlI4mfDK945BfIThHN6hvsBViUga2E2IwHuoAaPgUO0PP"
        "Sq2ojRo1BN7nHsKRoqq91ABIwi9fpBZL0Vy/dQaCs6gnvvHvR6mwqKSGiQRnRMIufhTZQla7g9YqBycxdlqd+CN0n6IXo57b"
        "WyWMk11bwBLKsU0/csnKDvqyMDEOzTiMse6kb2l2ec34PsdBHD2e5FZn9HJrIYaeOwocHIMepigp45ZQOfXz66vAXiPLbRnM"
        "jkDPfaqcGkeq46uZmEVbpfZX6MWCuqAwcFAEmawSc0u1wm0cV/tY823bEqmbgPUJrsa8qq1ba2tz8DwihTppRQOkABhvHN4m"
        "7SontLu7Obs6wKxxMHgpYZj0Se3d7SvPR7rofbrm+EnMNafbrT4IPE15BK37UBAEj0YYwDL8AzAHXMh4QV3Jd3qH8CZUwJbP"
        "Ap6HmpHtxzBEqcIRJrMb+DhpxWuXrF0bpXFU5m6qCixERVXcFVlmR2IhEd8BvLUblGYrWD23P+ES87nE4pq5CPeUlQHNuHFT"
        "1zdINM5o0P2vbWt9zdwtHfT5i5gFvV9v+JZECSK8ixunNdmBmBg4KwIfOjRmQDFWCM5Z1yBoxX8/pYIK2PiYsuNZ+g1HDQVO"
        "k/osWFLfjyef5nEQhEOjBN6aGibj4iM11xJYDJUwFFW1Is9zhXJYCD7T9NNsYpgOBU9OMFcRZYrI1J/rXRZJsXildprkJ6Ud"
        "9YIawgqcQi6Msz0EWSnzrcr1b9V0Z/juB6abBSLSbMnHMMpFJdHFUmhIXoMpScEwprFSecHLGN2WWFu8NMawF/MxvljwbXBg"
        "tvax6Vaw+Nti5Nvagm817zuRviSqC9O7EC7ThhCq5EjSqUCjk3IiTrsWUb4E916vGCzGeE0PwiFdiJ5x2ozA6VtIpZJ7kl2j"
        "Z3ksNPILJ+5hTddAigHpjaUNex+KWOAGi7QHxnTiNBl6Z2GY448Xg6zehx353ln622Lk2/lg9xA+BnG9o0Z8VZMGH0T2Wqgk"
        "Qv7IWB1CnDVvWkBNWPcTZxdKLTL8CNGO7TUFJWezRjARGAcihoHZRgHRJXMeZB0luvAJ+8yjM04BhK1pRO0XtSYp3tw0uEZK"
        "wTqmDnEGgx9rQrSm7kgLDIUxWMaM5sJwpgyPhcDFV3nrkZhjMrRMalHmBHpaG5BN4081amSIh2BHjzFTY1HqITB1RBS+M80e"
        "DuUCjcOhSssh8nwiBVVzpnvyU4KlYmzxX0IafWFKMbG1hbkvaBGYokHjYSijhQBLBx27UEmf+marhzBULWXokDAmyzcGZg2D"
        "i4n6M8xnaAzAlTpEquBLnJOS7oTfuC+UiKoXbWEhNaTYMhDOG10RUSCNNUJlKPWTpH0kvwkSoxMx2R6izhpRHz7Fqc/g8Tgh"
        "TYTDE3lqqKgHZf2kectJSJ5uhgvTEpXKhYzddvx216tle43NWaXJReYuuINt96nhAcrVJR8uBjCgDvhD/d0ApRJqwiKZekVp"
        "XLbFRLMjofBZZYVPJvcQ72aDX81IiZY8titfqidfQNhIkMgBo94XcvmHFCf1h5kQ88DtyieqXVI2JAomvNcioYcBu8LMh9mp"
        "UKGq4E6QPyiLSGfA5bPEfnVgk0J7TvGdkY2V+uTOQFcnG1vx5aRato9LtIxkJtMZUPGtkddw0f8LR6JFBfQ4jgjM7tEFpqxB"
        "BRCX3W81JG04L3Xbgk6Pdzfju4g/j6CfxSdgjhI9C8E44IYToxDiCdUddJ/cOpaFikVN9Yk/HvRQV9ALgvQ4iyH+C1BDZ4V9"
        "BFX1yJLda8xRAXEPIVW/XamcXPNWBFKLlk89En/xdsr5mTPXXsdJlFRNa4FWWboheWjeb7hGoom3DmaTkMu6llUqai6tQJR/"
        "dtoeAC3FzD/icXb4nMaYIKavQ6fupt54VtWLLzLPvvBfJYRXrY0GHZeChSea1/YKVsssoLvBCvKGovo1/p3KWrZVQwKHz2Sw"
        "HlE19sbjoM1EQj9M6j22tlw6cDdWsRI0lbC+nbpZ1AX6uut6/8S9YHAAh5He/7Gguwzfe8PHjw+0TNUxr7TKi8VAn/tc4SGr"
        "iHkSe4pox/mjJH2CKDz36dO65sWfpTLhyQR8iagiN8uJGaak9p1dX3CCqdlz0+f1umnJ6JC0eDrXaveDduCr/DtOTAIS5eQB"
        "Fm/941ZVUgA/2fdDkQCnE78NIM0AB/1kMoDzhwPgn+gPjJPN/D2wyapLJK+IhCmyT/YpGRT+q7lpEPIFQNdhpu/HopEG9cHc"
        "6G5pz748uqheVIJIXOkN6VM9IsxT1EhTyEIqtju9OK9clS4IuKiUYhwt3wb8ReOeHI0oy96opN7DF+7wXXAGJxRFASukGGm+"
        "dJfnpxYGCKOOb0QMjQhpVVvrNQQbmdXHw82uym/0ofSFqEb6SmI/ppUFzR/iu6KMvyn9xKLdYpvpYNQIdUufRrtlWNKnFyAq"
        "FLoNFEe9iS8eDOmbLp1Z5UWMy81F6TqaE7bVv8Wh5n2L7+lDwjLGjaEy9k6j5/WXuDZB4wzu8ex7suJLVPy2N0awy0m1+dr0"
        "GUhCMW6qT/gw6LHv3yfOL09LFXv3+LBcvTwvVWh7sJXcHqAAXqMa6p8472BbrrANh3vIfAbBB0RxOXUCTTsJjIE7ynSdZ4zp"
        "HQyfg1g1uSz6OWMBuCniNVYNoYlY/7I+bhQW+qCO3Cx56iZHif/j3s7cOZmXtczWf/nhQ/rnTHa1sP3fqg8f/gYMlra42O44"
        "Qr5PcYna6si3doo5W0cudtGgIETag5UfiTizC8p0gO5aIEnXx1kd/+M3Sp+BnhD0qQrxUjaCKiWOC8pMYmwwSt8Uz0YcDUxJ"
        "tcZpCe8wLtcuXFjIswVD8cdubzjWA7u0O90fVDXTRMiIHgyh+k9yYjv5IlUILFw9YJuVjRiwSieutB+1REu878vkuiS+orYE"
        "mQi0+ZhDRAntPAFbXEtt53YGvSHqUj5YLiVGd2PvsTUAqpNmo89wxL42ijtUO9fqDmoAEdoVRkYvFsXOoNPQPhVuE4uZjIZi"
        "oXJcwjBBtHGiWsWpVquJAie4FGuqykVqIh20Rc0StZX5MZ2aTylP5auU0RzpH4CyT5/of3KrmOIJLFzxticvTk6OvhxeVM8r"
        "O2ljdsCEU2w8SlEpuJK+kdL8sIcYnCQcTOGvs7MORgqf7F7SSzPHEWdlwQh/XQjABJbQBQbdgoBY76ASufBzP+QOJDTP3lAW"
        "RZR+FT5WgALxfd2qj56H40ELgLL9HPu9dLQVKhHEvuWT6s7J0QmjXfkH+zSQjNDncJqZbF3q3SJIkW0kkvE1OZdcmOVlGKO7"
        "jbogpsxLNJzSyiRSZgGIZD6ftvKYbXgD/snn8//Q0MQEOa1x556+r2J9hsQDk36k3KgkN0tTToZRG/37zCefSjuQOjMxrg9X"
        "WVwczq2SIyzS+DEVVGnEfR7sRAgxxOwFLoMzNVSdvu/BQuQe+b5Y5Tn8Spp+7VWWGHXBPvGqTZWO+6zrdKib84Pql9JtwHVR"
        "G6PJ6WUx9BqVBNnhpJZQk0VrQpV18JMRsIZJnE5Kc1RBRGmOjJ8YDeM1Fe0BqkzjlRVxagpWYPwxygoz0RM6fPDsghD+X+mf"
        "iTdmfOKNw4EDZheR5dLGOHCnaEPZZUtsUlqMFllSZB2LljE7Jal06BF7NG/qYd8fQo1P9ZjoGCqEIos/Q5OUZlsD/i4Z0W3T"
        "beq6TbYzRFUphvps3Kl3vaQzaj1Gi5rEcMioatk5OgRBPJvN4tXLZIBWQheUHZfuz5Mksa+4mJgIf9vyn/0sziRKh+QbKpIi"
        "iiDRPcI0KTz7MIXFoWBeVQQHNU6knLnWMczhD1BpISC+eafb3/EfJma6Pb8oHdsXhzvWxwz8empdn1S+7B2dXFvHpfLl+feO"
        "8A77rHIyOMXeJHLI09BoOev/+b8xoBUIJEDmiUjpRQm7pM46kVet89j6sE/BFchywn31Zat11WodW+FrmzhS2WBDNdjABqcu"
        "yAF9TGVcQe9J0WhTNdqkXgJx6BpuzREKDKrDj6rtR2xbdsfIH1vnnKpatvoHtkJ+6RwbsSMQpc6Gf4Ue579aoiYNf/EJv9g7"
        "rBxf25USfoRxwOHsYdD4d7G755dFc2t1hxvKcXLSdzN8MWsY9psBAm8lcYc+iL1PBQHthpdInpKpNB4RwTWQk3j0kFSiKdNK"
        "qmMTnP+qsLmlErExHITViw47m5B2XwYdBMccmXlRCStowUPM5dHx40ZYyebIxfRRbAvMYGY/XNSzKNz97GLNi5gFHQpWECc8"
        "dLyRDCtAYJCCD7ardSchx5t1fFwZkCEahwIarqYBv2NnM4detP71uPVfsf1QiWNiqy3MN0nV12ZsNq2z4vp1EDB9v03lTwrI"
        "5lkkyGcGzQzmKpw5WVroDpebgDFR92pJvRIOL0iJfbK7nsuVv6BKcyAmgw4I/bHzusVvxC0+uKI0HAqaVpK4ZQBD4GQ/WI5X"
        "x4ovABD0p992sFxfzRMrix6g2BcKqRLuouSETPnRKQc6Blo9Y4qeWXeCtuYcEzBqYNN1nmFb489iAx/vTUj2oOpBq9akL8UR"
        "Kzn1hq5lHx3p3bHXuZ8K7dZye7kZt5fnWLLBYlT2QVfzWKelyrFdLpUvaA/QPub22WQ4cwNnd1Y6PSgdlyr2kTwpfv6IAUlt"
        "saBZeypgHQGJVTP+nP2s8FZqY9An37RhH+M27PDUDpLnM2AgvsAc+vj60Rt03XHM3hzhB8NJb2j1BpgLHsvSDBrVRg2fZTuD"
        "oAJ5dAcISETVA9g/UfPgg9UZBGn74zeQ9uQci4Zz7VwriVnmP4jUejPG3BSXDKEObvkIi6gKtwng7st28ai0C33Qg/Zg0EnN"
        "8CX8SFTitIwpvg6PCRcMxgE4190Z3y06l0+xgIw3T/MzCTnNWhzzQWlT5+FGmXeDFcCax5XsGfshddWrLyHQZaL3gjDzCsTs"
        "OZIpqFik5mq1sXRW2/L7ztBvxxBRMe8r3aFEQkjgWBKGDomuKMEy7JbpemjAhACiosjfSpNDzAhT9DHa5YPV9rAiyHMEMwhI"
        "IiPKquTm1BgheiDA5VSpJixURsB3+XX4Z2MD/yV9RJQ0JYGZehWYJxNUqg6FGId5LGn/18qBRW9zMrHFdD5ieSZJO7L6A4ET"
        "yZeJlAWRszuWTWiTlP0ObU/KmhW+JMnEBYVwDlpY1zaTEReKnQIRGaw2OaAk/FnZ+MxQu0YbxwHyw7t3x/ZhuYoiQAiCNX7+"
        "Hh48RAEuH26Vp1bho1wPN1uPxBIzRBqNNqhRFPiMRpvUKBbujHYfEw8RgPlHuNE/Eg9hb1gGK6PVpyAEU7bJiKruieARwdpl"
        "bGFBn4C6DowusDmpmHtc5MupCrsgrMlKypFVEOBUYlLXq5HGIw/2JxUDED8pLNsIkJUbBekKk2HC9R9INhAaBlnsJO4C7xGZ"
        "c5Bfe1acV8N1h2nF4F8ehjFuMkEh0Adud4jSRk1wWpEDJlDG6qAmKL+5zA1EbYhJlMjxFyMa4GK+8SAieW1HM3nsi0JPShWj"
        "qd0Dq4ZizTW0pdVjll6yUhMjBsLEDKgZ0y0sgPeF86/SRmKcNsk6cg4ZOb7POtSsofCh+f9xWtgZJlRNo4Nd+A49l72Em6sO"
        "cQ6Vy3Li4T4BWyes5WjGGvhZt//ojWB1NCBcvOqpfX4eGUl+Jhb0ys7+49XLSluWpvWoEshBkKYCjl0M3KdyUFxsk2zDJKCy"
        "Ry5WjqJKmRn4etDFykcwn1U8wlVybmJv8WthG0RkmKZSUvRxnUCvYdXc5oCALjBZJslaCoI+yr/uE/KXDRL4efuQf4VjbbBo"
        "h1VZOWDRpQwahgUbha8k89qrTE1J6KMSXGy9Ief+FaFUgPFWsBtkG7CcnkzpTEHCX9FIKiQ6t2HmRpPWRThpNvog4ja8yBy/"
        "U8WdqWJoeFJuf7DZtt8xYmGFKwUtDAu7OS1OfqSSx6nDoKWKvUbbNx6+z2X+JkOy/P/yi7pnv/xiJWnvas+xKt9Umg0QIu0c"
        "AQR8gxysD39rd/SXX7Lhs41s9CqzwKvvpG3RmpJ9m+ztbY9j8bmEHa+WUugSyAkOjqLZRexum2clsVHb6WI8SLfjyz0BBAeL"
        "dlGvT7VgXfOQ8GbIYzDuhLYq1ErLvYoPX17ufgWdiAtG51X1/XaVrOzkKLjNXnkUxbG9rnmyjGT54dApW0maRwqzX1hUk1QL"
        "LchaFZyqH1xZhagRsKpBbu2e84T5tWlcPZggstaZ8dBhx9IEFbCrlOzdWy32Ob+Wep39g8L02LnRMHzMSpWa4BFD6Q4KC4Nw"
        "xThGigS2f90Xch9FLDMZY4ID4NQAXLtPWmc4phV7oOh7fwgilBtK16y7OFQlnYhBACL/LzNHSg33o6ztO+BKDUD7h+jBw3RU"
        "VpBDdKj7iMRSplcSsrB9xfhI99wxXsweZDZRpGoBMAVgToAo4NVMhHYhsejq6S6YUoIixy9YVmRRsQviA0Kmjy35SfN0zpEb"
        "zBVmWTGsf/8f/yer3dGuTpWknT5wrlRNGllzdxbTFGfulab9sBiWitaLUmWIMG8rXANpK6D2IcPmUBQw0r+Za0r+DzEja550"
        "ymqsWYxr9I+QZH9NzP+YUuniOrbJZmKmAIgnyEabmPtqvCdvHmfUogjsbFmy58lIMARhe0UT0njLiTPdVkCIf6Up3m3741pa"
        "aOi2CXlEYyukNmEbb4TplfsQ7yMb7QM4rb6PbFp8J+SZqdoAEhoPAGLiOmI9x5xeQr6h0R4WzEL3D41+TNs4++PA/Tb6qeFI"
        "O6ePwNfWPP7IlVElibEvjLyXtnLAU30/mmwsrghx2MdmEDXryVQYoXQTS5HYgLKpfk2aZhBe/QLlQxcodvVy4cqKWPXwnovS"
        "AWH3ldfP2rBOzp14bF5XkckacSEOtfLeX8FP6+2ok4VGEABr+nH0IF8I26mJDmAgs8NaEpQdBtIBWbBp30sI8q8kBPm/CMFc"
        "QvCDNc/+bJif07r1+dXUxJvnKGzgQ83PZ2Fhw0U0aj6XZtwOJ8x9sqz968QbRXK20o4yUPgIFuIiIJxLGVn43r/3f7LGlBXv"
        "2fVX5ma/e29pNFKpFaMB5eiAjfn7ouuYn2g2ihVmIjKNk27ojtaMwsQU6VdhOaeNTS+fTxL3Gj/ZNk4mDZDkT3puFZbHF6ow"
        "s8tYcS2OhASaFZVEKRN4G1BG8JhMmEsj5hin828kKT9Yy3htsFeLcEFHiMWCtGaKt7di8KTKQD9jScV+XKQKmAtfAWyJ67II"
        "slgpi7RoFlf4xiC2ELwQtMLHIz0e3oRFkZ0tCU3rEWgKOfGEfHheDS16cgPqmXUtsntO0wfSXl28UMpC1EUlImhZw547ArOH"
        "MOWfiQTfAtKXxKavh3gE02Vx65+HV/HQGRAa6QiiGrnq+N8EuarBsPWfxfn6fjuO8V0vaK6XxPNyCgyUW9EbLU13gVUggUfZ"
        "d3O+66/kfNf/4nwXcL4zPA8jHiuvx5UzpUO4/6LU3Pzrr1d4+zbyIfxv4hS3r+BIYv0rdfdKsWnRBJN8F5LLEquZjpiz/DBf"
        "T7/aA6GbqEJz1LOyCyIXmZYj/zTH8XMWOkzg+0Q0H7VU0PiU93lEPtiUc4SmAttAjzi69udI58mEnIH2Fd0DZ9CA51SOHn/H"
        "HyK0NtoLdU6W02uKoj3XdNuE9uSeBOpnTDMe0j2HxKlhFOZmh4mosw8NI7PqmsMhYR/OUn8ooBC1BShm9q2kHIYGTd2lX9Bh"
        "mk/yNSJOxA7wGjJM7KUURNmS2UCsL+8wHnr268DrJ2leqbcgsmo8cTH+LDo7lE7QcdR2oxCKYyCK23M6boC4hTuOTLr13aR2"
        "45WkduMvUruA1Mb4uSe9BdLuXwLtf4RAGz4m9GfwKA2zdHozs7F/oyY7OtB38CjRWIdoqMPbA9N8OBBFbZbi85Y5/D9PiyFm"
        "HiXirzphVdTnm/UX8QEob8qLi5gW7Yy+Z8nc2+tY7o3IsmeF0STbgMktDKV5PSxTSP1k1DL58bcUlZXPYRwN3yyo/CL+GGtA"
        "qdQkLD9Hw2wUCV+aZm++kmZv/kWz59JsBKQqsk+B4+xy14pIqI/hUyoWXVxi3oo3oRrU/zfbbv+ApRER/561ucO22wPo775u"
        "betvujZWZL2BpVokhf1GJPh9i2Dc+QaLEEj4TxCDqm4fuCsQPkdAd38NOI405aKtcpidgDGFWo9RBtKTK1MCIwqd6au4Ps4K"
        "IRxkd9qO19cyHyVrUdtvk9LOuA2q4zzLwJH5F6eJdYFx73oySJFDVuEzOTgHb8lwP3hx/4g3uOXVM/XBCOOZKIyQ+hKhhNB/"
        "y208UC+aLzPOdghTaIqVsL+gT4TBonrPpIZKs8MhF+165igG8nbOWudO06UaO5whZ0j+193nH9k7lzgVao7poRtubzjAVZsu"
        "tEL70XLHzng8EgggIaKhtHRsi3z75wgaIouXdLgrEVhENZS1OTb74AS1BBnc4SoQYoI09B8Jd4rFhszqwzBNdNkddAwGyaws"
        "v9CkP6fCrG6ExQoKIGOo7oZUBzS8OI0jnceeL7b60zWdY++naxSXymvmkiI4SdvFP8CG/s2yYKytGnZelBSES1Z3Y402sate"
        "PrHLUubxmePECjKvs+6buBq/DW6ASP5GbfUrSD5Oi23y4YuWx4smcCXCcZwZP7huBuSYULOkMmEhzISVDTPAZ2E/88FL8mix"
        "JINPfdFNWghPy5rGIz1HIChO9CWY0QyXOiysF6xdJmQmefMxWTNlWPQHqHdIcWZhjmBoTDJIJEU/sfSSYnCwMR1S91kznKtC"
        "FYrxXX1KZcPQto7QxjSWynGHZjcf0ADI+NPYWuUmAX/LIzS6XO4EyR80tDjuJnJWsCHnyEhYjhXLcUhuI0lWPpWekpklkXfP"
        "GytqqDFh4eKfrKPGE0DOhS671r+MaZIVxjpY+bOrHck8ykGskBg2OQuT66PJGcSe0xug8NhhlsPj4nD2MCNVQUTSxoX4xIf2"
        "XOD9EimLqZ3oDoCXlHzJ1CoqcwAwkim007AFnqud0Sh9HM2BLYUZ98dw5JSezOeTd0RveOtkvQ2OxRLRediFkbWUa8NwYGBW"
        "Z5kigU5xbFMsYDPnP/F8b0waVvjYzMFNITyaxqXPuZji1C0fC+FMTaRl0dJ9pHUoTQd46fVql4+vVLt8/EvtssBUomdl8Se1"
        "DOVUMzXBIvcltjzZ2zs6sXctTKIVzuGSimw0Z+iwqZkWWS/i8KPNRS4h7A1lJ1LeqcjzaPNoooXFYjss8Q0O9NsOdaZbMdZ4"
        "mtT4fGnLnETMpz9Yxk5mWXWr32S0pJJmM0yFYvqSl5GC2vgkKQYU4QAxEN3YpI8Zpl1MlsyFq3wVGWr21gzy7KQ5eHeqolUB"
        "hav8IqlsjCJlvvZlWaXzMkYUHXcupQOZY+yY5Tg+85QXOQag1lzQl9mGepGAEk4pTPzZHsUnaVL8yG7CQEy93sCK7+gwuYhI"
        "EypSoE7XfRQP6iEsYCVNikWMFFdeFstH2auPcwhVZOXuamqKVcZWWb+dFjH1jYHLmamREZPsxn9+QP1TwJJdq3DD3gRYuKvX"
        "QckSBG/m2uK9c+YpTWFYczLh/ZxvHA7nKpuHpB0JukP0K2IlUKi7KDNPQEsCIDJceBFkCpFVvihCOzseDLKvUnK/hY36LVDr"
        "q+JxZhnFuY69xHLxAMlKQR2DytrThMkyWCqZDqDt9YGllUUZv8Nei91KSW3+DZgHdGETDFUSBCBLLmfswOZEj2e034xzponm"
        "sytYJkLO/MsK5bejCveYLOM/GRT+ITBHFm/ep+R3mhw5I9lylqyPocMiUc0Z9qu+1wvZo97U/o5pQWKjNP9REAUEqAXJgQ3P"
        "afXhSL06IABKGZeWiVaoeKfvUmqS73ej+8dSsqFKJPgquZDZLml9fe9jPLqWBY6fiOBsOLNwnVSMAE4YSZZEV4kZxZ+lq2/4"
        "M7MOydxvI/WIyPknKcrwpIzy8v8bSr31dhcLEbYjbtJx+q8Z0rHCl6LYfJRLmcEIyA9lDdOZH67PGpHSS875cGPGhwgd3UFr"
        "zpebM77E6Ps5n32c8ZkonTHzu3/MWmGIBoW/+zTjO6qaQtbPmZ9uzfjUTJcf+rJLn7bjPl2Sp2ccQdV3UZ6YCuStmWPnDNyL"
        "GbghnOVDiRKiZGqCydgS7/2CyJQzo1BYOrYKWHQhMRqShJ5l8/69/1CwiExMRiqLYbyWRFywWjwPZlQ/g1FrcWuryjp14Up2"
        "iNCild+iYkrMcvQ0oeZ6qpg5cZkluXOW5Br18qLSX3wVm9Q3QwCZJiX1KSAxUllLBEjEzvVVcJKetdzljiUVu4lz6xNGL9d0"
        "5Kk0Zur4jIwPc1QfjUEVv3er8ssZUrIo4D7pWx+RrV23kpp2K4XDDbH6nTcObGnCPpSYc8HHMRecYEVyAlRvDvjWKIswA9ME"
        "+WsDfBOv80EG5KRsJYMctzB1+McZ9fSk0qnZ2QJkGsVgssx6nOztJVJzVt2ftWqDkYks3WRzZq5fZ8GW3oTgi5HbxPR8qYRa"
        "njmrmbuh1q735mDsMPaWSn2nDkJnvpc3lyF1myc3xLDxMjV3HCf/iVwKhmjCpGJ5Irs3ADsWz4gWlLdao8Fk6L/epPPplSad"
        "T6806TCwAI/s1T2ni0nF1rY+oc6lXbD2xDIOMfNt9jfv9+xN1T66zOycHFcrro2JdJyxu3cdKdFHle9RNeOTFRdbZQEncFQ6"
        "wcSPmL5k5EytJgq6cL8erVWr2XWgFWEhP/G/N//9DWx2c/rNjDZ8SgCa/I+5e+o6LH8J37wWEioV/4CCSIQthiMPFXfQe5Ic"
        "NYMajkFprIHBYJVPvhzalFyVTIX20VHmsJw5KZcsUekQYQhwBOXB5hruMb34z4Cnes7Yq5O6swkYtoCghWkB//1//i9EFT79"
        "4sO1wp+ByzY9DWpZ4J/Chk2/yxMLC84iLzmWVe5ta/Nqj5Lq1WY+bq6w1gIuyve6jyRu47UUL41Sf/IGm+7pH7g0oujsdGdm"
        "X1SooIo3nQT6nxKhHmfPF5Frf9JLW12nhprkALuq3PSmw86kR5cuk4hWbRPTabbkMDjH4skNLBPI+d+tjU/w9wi1YQsyi5qb"
        "iKw4XhoYOjtCO2Iyn4rDeUaf+ubwytTGxW8GA7WWLC0M1TUHU5DPUUDpF+I/HRpfqjjgtxcGlPiYOiDw43z2qahXvchGPkvb"
        "O89reaH+ZZaOnKZVYdMi+QVw9OAfMrmFQXk09lK5F2YnJdRLADTeIhpSVKRZHDSxcJup+ECT/uEKBNqvGfKADC+MiDU3YBfJ"
        "15wqVXugciETLPkQ1ze9eE2fVAWiRlUg4vrjN6/pkCgbF0zAchFxndKL1/RJ1RrabncYB8ffHrpCPT58l8ECu/gOEJJs/R9y"
        "O+dznOH0w6/iOUOpKl+l3zWT/bxKwxuXv+BVit7Y6MlX6Xyj3oCvUuHGyJ3vllEbvxFIhK1Xi8xjIMP5E5gSSwkSwqWQEK4L"
        "W3t2s4k/grmHwx49W6S0euO+q/tHJ0X7qHoFYm+penJ6oRUV5ZqziHoyGSx+Qb+QMpAfDfjn1K1lKLVBWn4mNLr0Vi/GlMmg"
        "UjBD2WOCP81vA+DU2iGnOqICnXK+e0f2vpoutHjm6jgZMUvHr3uemLBQWdEfRumm32EvL9pAhGQFBC7BO2673gjT36BTFZav"
        "TcITinTD8hdaWYhwPQfoDh2wB5iQ1u0Nxi6bO1PksyGqVjS7Tsu3eughhxqvGjracda6ydgaNLHfXvYdJWu/OKicXO4fVHdO"
        "jo/t8i6vdEzCtxgQcwqr4vC/B+VFBqOGO6ryiH6o/vCROzbn4gyHriPTGWjlIETom8y4DaTEdcY+x66N26iFDT75RXzzC8Co"
        "T+og6B7oRqWEksVuqYJbIMpcsMOYBBLr6ZdfRKGKAfQ0mmLV+sAlW7jIQ1eoSkEFT9Y6Rf2ldENkIV4siG+pL/eSDo9MzeyH"
        "2JN5LCf9LqKSsfDzRn/tQZNtz23OoTZuj6gmiQKM5LhjrVJZjRSChk+gMcGU87CDI1dCBxwk7E8NJNaeGcxHrvmDDtI8nFY0"
        "AmfQyXIkByqVsdZViqYuvokFiNjIt1DRZgEEVcoWh5jxHiTQe1GjB/5c00Qcz/qn1XX7OsAQBHDe9cd7L8ClmCAPnmb9YdcD"
        "4WYboDCXul97ID9GcyFyJdCIVs/aU0ffAOwNFxnFRcaHlP8r0rm5C3K9WQTrfiPphHxDrA/bVs6kOE782K/rt4ldW7n4HZzZ"
        "Ce0qfhdjhaOp5pdQZy1ck8KV37dV4bERoBZ/K8BSDoZaAVdVakGlFcveQCG4d2eop/m3xSU7xb9GSU3+HrS2VbHyQIfTcNkU"
        "A2hgO1EedDwnSKymKZOcbjcDBAYvPklXAp9mtZ7codfFMQK9Uy7Fiqd8itRO6ylUOm2kApXTZkpTOH1MCSbp537EIJH4xzb7"
        "x3zaVqyQvVpMZRW+KZAqT1a1ZJQpnCfJjSzaJSfAk7FTkyG745LzobASsRc2exZYJIJYwluAkvPH9CkkRErlYUntrCV1rZYh"
        "6FkkeeFxw78sNRG6jFu+QX9IJSdCXwYxdChtudlWNmZ2KyFKklvL4v9tBoUdV8R5pgRkZZ1GoyrxNqaEowEAd/Xhob9Nygzh"
        "H7NNElJixpcIwuozBayK2s34SvFTcgxp1j04Ob9IWyhKbSe0elSJmf0wNya74cpG/DnC5HBEBglEq7O7EHwcpsDdhssX9LZm"
        "dIVFRZNrcCXzeQ4V4Eqis2c2mDExaea2jNq9szsKuEqzu1g1CQ8RDrBOEqX5myx+g9DFBX7mzF+xrssOKorU6P4ReJz3hdOT"
        "ysWDJf2trNxWPpv7+AkAFHawkPv0aX3OLDSmedl5GB4NXgOYFZqSNMBbyYFfKNzAf5lsNjtnaJ1Dn3uORvcL+os7yNj+Qokg"
        "Y/qLygfL7lDdgYGwnlOApFViIIv3SB5W0GTOTgWCBXOpcGMAHbrV8WjiJuZNRIvUIGN8moN50RofqfM8c/RQEdpXTqGPtARP"
        "jzAtboPq7EeZlYAwM/L55+cHs+ehC15xk5DIpOMNLZGDk9Iqz8FuQtoDMXvg1V1/+z7hTMYkbDrdqfNM49ECyFVF4mtqM7NP"
        "KRDOmaJ9vnN4CPuAwhNHmMjukCMZZgnJY6d+MiJjAW+RJW4uV0BPF6ET8MaYc8MfdF1VghOfwOrQCd5NOln6I3hHs4TH9FPV"
        "y8tyQk4uY+cIPTJG1ztZsntTSR8niz/g+QAfD9IWRs07Wfg3AgfCU8jJ8i/pwFnIycpf05by34Gn6vdIX6pmj2zFiSGkpyzM"
        "in+LfKi7WkAz/c+0FaopCu9DT1SstBOTcYOk+oh0LuoqKmrgjLlKIhbQ+1GLDjYCIH/gq+lTiLYoqBoUWqOoXW9M8n1AscgN"
        "haMz9IiOH0TaF1ltMYliH8UxGXyUFngUVHG7Dyq4PZDcFZRSI6mVCq1LvQ2bMTntc0Gzn+D9QZwjHtLvZCCh6M2CFusTHBYF"
        "LYh3HMkrGE3VnlOQiwB78VQEAga9MDsq3vIfaCjAYtsFFcCAhiRkUeWk8XetD2Zc5Uv6Q+nYC4FanbT5xNWKp+IvrSeEU/ES"
        "f9XeiIRUBc15N9C2iMfiL3hOrq/iKf2u9UQ8s3yHv2N7QTAKergA7sPUOC35p75/ZO4oBBYOOofgGf0e2DEKmumCe/n9XWxK"
        "BkRADI1kZpDF2CdeWKw2bKUhUdPsQ0oHZAkSwk1GPIrkfNCsrLHeHAmZddjJjih6VBhHkZUzfYBjp2IYogLLVFU9iDVRxU5r"
        "OjTu3RKVh7VtnsakmKYAh7iaxtvQfGmTWWjZqDknZeCSG03O1N+3yVGF5DLbKbQCdJ868JEce85QhOSW6Jra3atPH5bPQSm+"
        "kFp+1UXoPEnVP188ny2MxzgnJmIFdEM0jxfE4/paXjiXZJEwF5HCRNxCtZuv+eDktoUuZJt1IdukC9kOdCFxc9vc1vUj29Id"
        "J6oMic/5ktfzvcBlI28Isk4W3sW7PuDpUn3bVCTPS07vLOJQMatD+fH6mq7bWvsjLD6Se6l5fWek8goXTPHZSspIf2szu5HN"
        "f8ql0rBq3/248cYz+nJSLX7cwMoCrNZurl0dV1qlon1ma/+V7C+2XbSN/3br5VaJfiteiMY7LfvYth9t/viSnk3x88bJ1Vlx"
        "fbj5/HV0ONn9R2X/4vbyy6eTsr25VfM6B1NpJrql7uSYdulpWOtfbaghT4tHR27/w+rq6gianW081+HHr61K6+tXe8+2N6bF"
        "qX1ybN/au1/tyyL+fXZ2cnzZ+gJ/H9DfLfi72MG/7d2rTZjm5cnxgRwdRoBl7tzg884JTH9v92uxhcvaOWvh39ivjf1Ag5PB"
        "pQ39rD6urn6cTvFv7b19Bt8XS4cHnl3csbG/7uTyEvvbgd46Z2cwbgk3tX1YlKPv2xt26azlHtH6uF+c32l7dfUTzqu1sbpz"
        "9Oh+nZ6drw93ysXyRgu2CtZ7VoJxizuXtB73GHfqAudRmtqtThHXcXiB57APa8H2dknM+/nSVms35z/l9Z9+3YJ2O61ju+Qe"
        "30ADx24VKxuVDjQdlGxcH+zxRgXO7XBwZHcPvu7i1mjjwLzPeF6lQ3j6a/HsS3GjBQAC70slOTrNv7J5DlN0d/l85XpOjss0"
        "ro3nC5AF5weD/xr8fcrtYcyP4fU9XdkbJ8ewz7vtnfJOeeNxp/jottQ65eh4Xni+Z58PuvD8cmMKUy1q+/FptLr6Qfy9q+Zh"
        "H+P6TnYuNs/OWu2TQ3v6ebdrH8I5TUvTi8mhfQnwsWsXzzfOitMBzLtl71wU4bZsnMFpnMjRj/GEXuxdhs8B9vv5tAv7Ct/B"
        "quDvQxwHdr+D5zkBwC4deUWE/7O9lr17fGAXa+0d276yiz7MkedZ3IF5nIl54ryC/bPt8m43gPmdMu6zsW9T/vtYgwf8roT3"
        "ZmcX1le0B3Lf93Cc0pf6yfER9PWleAZ/N/8B++Vr8FSE/b3ehPbi3NS5t766l6Xp4XpX3Kuzwcn+E7Ur8XwVfIt+2ic3PG4J"
        "4MN5pHM531kfGuuD9errsPl+nMl1qrXj853gOf1d8rY+nv5DnLdt+1+miAIQuU1bh+eMh452VuHidm67W2vu3lb7br/ybO9/"
        "fqnntl4a+3vPDbvo1dfLzbvrzY69X/Fu8k+Px2fUfuBcyNFL9t3+52Zt/9Mzt2kPj1vF6d3N52EtX2k2bo5t+L5923vq2gfw"
        "rNd4sfc3c7X9p2Zjv/vVWT+2I//tnBVXp+LXqfnqs32winhZw3VXoa87dvOTvUMYeC2u32PuJ6ZfxtijuP72iFQcikfa6EG/"
        "hPRPzsyPhzRfmsxuaDLU7wGRiEHcPFsB8THnqUbfwcGK09ubz+PGQXd6d5EzzvKkf+XX8pt9oBntem9tC8+pcdBu3l5XOvWv"
        "wyK2ubspvxzub/UODyqDu/Pi88luKX+yU+zX9re82+tpi79ptb7s3z3X8muto3U5ehH+Pn508nt+7aC8Wbs5HvI4uTX3ptg9"
        "vdbgaHcI5701uZvyXEPvmjd57e8de3DX//xYO7cf6wefH2+ft0a3109+fb07rj93lCPG4f7dY90r5uHd8G5/b8253prEjN+t"
        "9c4+Nq6fHmu9ul2H/msXOQXTJ92t5m2//HKzXl6rrdvaGqNrO9op9mpq7YetRm/Pd64rbYDhx1orcgZ+7aVkjntT2azvX9IZ"
        "OPudJ/Ns5JzFHftq7pfsV3EXdP8Ow+tS49bXK+16/6xVy9+2jm/Ka4cHn9dqu62n8td2s967empcX7009ra6jd7VpLFTHNbW"
        "P3dr13vTw512Hn76MPZX53qzV3vuaHOXo19u1fevnmG/OzfrVy+wDuBtzuQc9Hv/sbK/9VjvQd/705b85nC/Oznczw1v1z8/"
        "1vNXX2EPOvVne3D81Z4cfS1Nj3ft6fFOx9wzwB9q7YBHTnoAH/mpHBPOeM+r7V9+PD63tw4Jx9Rbjf1297DUPTs7L15e7xQ7"
        "tfzW820P9nyn2L29Lg8OD4rdeq/7eIfwtn/Vu7258gH2pl/OjD2HOW/26y9y9BAc3zA+O+lUHmEPvTuA08ODxrNzU+nWnwkH"
        "Asx8Ht9dnxnrqeHZ720BzJZH9Zfw3TBw48dKaO13O9iu/HJ3c9xq5Nuwhkt1Rxv5vZfD0ubVBTBMNfge9u0F1nAAlAlw9NUL"
        "7PmwflCB89nYOrvcKh2/lJ4uOn7r/KpYPNyr3B5dlx9rN0X/7obaQL94fnJ0cY4HV+M67Fn9K8JTqwXjeIcH5XXYT7gLLcAB"
        "dzCnXPsu3/16enE5Ke9sIE6B7z53765zU4C3McHH9SbA/17nsLR3fnFzC9/bzw3oD2hDu3Z9uXWL8JWveHJ0Gtcudu7gntR6"
        "lZfTM7t4nN97vNvb6tz2i7najf3xEOnPemXjBvq9Ozj0D3VatlNsAy5o0X3PX01gH9u4d3wfus9wRsCbll7kuDTerhx90DJw"
        "p2d3a7Dftd7W2uE+4oHGJP77Gd+tX63V890O4Nudy9xx6/r5ynd3pvhuCKKHWpc69/j1tT5fP20c7m8+4toOD+7acBZwv54e"
        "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"
        "uQyorTDxL7Pfv9fqrE2sn+Fdhe0owD+hm6IeWfvQac1VTQPORMnlKTqKn7QiyvNSFH81+qjROSq5B49VRRfR8rQe89nvr9pH"
        "VPnGB+oGcPaB+naUWC+0jUF8rTgXHOfZwodXzKF4F+cwqbrX0kf94xtsJJ/C4NkLwtBZ1DIb3/Uov/visU0ynA3QTjhLs0kY"
        "hO/TgM/8r3zfK+Bz54ua2OI7V3xuhW7fVGmZfirfy+Hat6A+BG+uh6Np6IST8NWbEF0y71C+iPqQ63OL2lnzza2/xma+u1O0"
        "W/rr/tk+9LDhLKng6rX4vtU/5712Wzf1zabguTrv4ntb/8VpeaaT/mad+jYTaQnV+ejvcSV/jVGPRa/F3v7vOPF9rn+Ok8Zy"
        "/3F23yz693qj31n0qM6l+t2tv2CKc7eJf8SqBgg86r/j5u/dlH5a/u5Ng9fYzFnXtf297vo7W6Gec/T3/HTu/XAfV/GhvqGV"
        "F+0ZnbZoVz3XYx79PWb9Da7ox7r++IZW/hfM14bPKZyckf+s6CLOAW847Q98//jm1tPg77kzz0XOy/Dxj3n//LYWWQb/65uK"
        "Zu7/H99W/Oc3FYvvnAn9vSDxFw6KNYSNlP3NUyoxKVMn/2PPi7/aKMdYpUOGM2P+V788hwoNPEqa997N3P7ZJs/1v23++J7k"
        "f/fBzzYq9Ftpw8w9q9Djzz5+0IwovrWFukh8U8lR9gn6ozV4qDFqX0bjGXWG2gYU6jsdi43ON8G512bduUb8x7eaOPcG9QvV"
        "70nJd/YNon6v8i0X0im/+Pwb7pu/B8L6N/3dC3dA+l8TtskXjw16xvyZZXnljNbdX3yj/vr+Nosf/7zfju//4/36/3i/9vf3"
        "cszXaf/Hd3PE9+b+ekF9df/nN7W++N7//n6NqpMOWw0ayxfXwrvPRY7jS/EdmMoZ7MX3YIA7rJ+j68EXpEtAP9L7mGDpt459"
        "FTXjXKstijMCfnxjRn0vh+Yvg8yT8/B1Ng3PjjrfqMw1WuRStZ+X56T/5N/ld/MG/+CtPK9Z9+kfsiLjWoTO4D4S7d/4R31j"
        "uvpNpXaL7/lyUvnu9Y93zTu5mEivVb42xlvq+hX/G+BjzUIKZ5bj89iW6PI3rqsfYeWG8+oXndr8Idbf+nvYf7/LP7toL8EH"
        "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"
        "Z7KDM+ZTkVRtfttONmAi+o7jEDut5pPqrtxLyTuKsmU06w3JVxVoj9uw8qjumYTTfCBW26z7lgjaxJ9bNn83rVWHZQZ+K2nW"
        "W9btuONrqUIaNdPoW8qYPtuyRTl+3qyH9M6dfm+yyFRvy+8zfQ9Uvh2lexpQGxo7VvW21Jtvs/at+CclM7TutjxvKBaL1eNy"
        "74Ft10/0fVPffbrDn+T2ujqdO607xQqYjeO8fKDeHxxU3KrZOWY/q9yPbr2Qux943Am9qphZjYTejAt7RDZtguzmDDlnuyz6"
        "CJf9MsLexqnHG34LIdZVh03CCuw/5Z3fBpv1oX21YWfXKs7JWSrdd/Pe0yqSP8HJhMspcvpufFXjK2X4q5v5BjPrS9mfxexb"
        "n3H1dyGCf/T7QY1nYv4c75UlQlONF+ezJvlY6SGmZyrXiSJ6O+aeOb3S6Th7j35L5RqXvBf50nvYI1j93BvwXdeC77K0TG/A"
        "m1fw33KPtj2z15/Bhso6CUvKTC7un9K6ERt+n2wERcw2ghG5UxeTDdHI/eZiRHs9l0X6nbcpbdAWZ604ndyJpDzh9ykdOWFV"
        "fg5FGNOWSmGvTOUL52ETZ0raHRkHhpa9tav01tl0mZbeWL1Snc25+j7M7esh9w2d1YHMr2PtE05mNx3RtzNJZvwWa8UKnGvj"
        "2v6ket36JPvZCQV8oLKXBfbLsZLrk5ykKRnfsteyr1wlXoyP9HvT8mS7dxc3dxc53FBaj2Ld+WlMNpZMegvozf58MyMBm+wi"
        "gw+PfMt0Ke2kz2nu5OekSmkabB95C8mH7Hs+TZ/uFhl8lFOiu0Uzzr2TepQXso8we67TJuQjbJlLWzUkB2jPK+RPp+SyT9RC"
        "zO8IQupXeb7Fypfv25XfmbXEgYvuxoLt2a/ynCLnkdoDPLdDjpkIqdONxzddACRK76r0KDTPT1QH0eTKWlYwtqunebY/B3Kd"
        "2UUOA8f7cXCTk+g1mmdyXHCLcnKd3m2C21jyT7M0ZluDGjG2UcM+CXPGjvuUXahN/pk3A207eg1pfXhC25f2EpveuC+yvaBh"
        "1+T6MNygwAEH/vHl/ZXom/+gr0tsLi/4mvfSqx6HCwW6oG93oL4jyUOKHJ4kvTJ9q/uv2yVNe9Xc97dR6L1Rg7y6p+zkKoY9"
        "Jh8eVqmRb3tycPdcvwG3TXxuiX4wv/KV4L3LZyQrprsXsoltRYVIBO/ss7JPcUIkz/Q4b/4V+NsMRNBoZG88rNhui9z7PysG"
        "VxmLYJCjc+X3RyPbf6y40RfBqZG9BbJibyCCSu7bH4pOuxHhuzkSYSuHt8YinLP+osD5BxOaX+mTP2orDqdyWyGb3kc92jMR"
        "bui7wFevcWcpwloj02tYcbwSnW/K91bgZ879NZl89Dc/9H0vMduRFoIfbY+0xYton6nurxvqs+hGtpO576L9o21R2ZPyEX3X"
        "FV7xRefayGwnrajaFJ1y7vtVMikJp9V6S/ejn3srZFqlbn7/NMZBV91TvNNFUCiS3phk2FaVZIuCPG+kjJP7TpPejsylmn1a"
        "e4XGyugl9GY8ODLeuBq9toAPioJna93FnWyys9/7Ue9KdEr+KHibpFcivxnWqsXfhbT3Rrooz+dv3zUmNtlWq3u5gh/FqX0L"
        "3mleU3tCciB8O7xne0JoLmpyzTs5fr6ift9JftyjtvIcD81P+8mHpUk+BmmcA2tgqftIkx0Zh3KJ2ZUK6av3ZIIb9vtSfo6W"
        "dF3BdSAb58KG9NN8NxH2D4iNK/erpf49Pcj9aZn5tQj7hZP9mua+K2dZizuV8agT3QFyHewLpTP6YXLqrUkGbCSlx61Oj1W/"
        "qn9LdpT0+lHO30WDTJLl70mq/DYp+aTEXlr2kxbzxuViS/n14jHoCn4DaZQn106hkfldsxYHclSNuy9rcZQyPrse/OJ1sfi0"
        "yL/v5qR7vrOhOpedaPrSVe88lWm0MVV+9j5P7xzEsRzlx7y8iIzehuqg5kR5Iefa9lrL3mmVl13yQdXP5OLyUvIWItmyz+nd"
        "Khcz0Rj36FIj7I2VgGp9tIyueo/z6F+L7EXoW9xDfrdTvNnkz2+4S+b+O3sUXYVKtz0nmxXt5+KYNoSx4/c8SzK/oveOaQLe"
        "hi23vJjT7tN5YE5p0zUHnPZTHhXGvkVpzyrtSlwjn9+WN1R5h2ROfl8SvHH6lHussWeHpleVZiNuhs+BDMItpzli3OcbM6I3"
        "utZElTduNI1Ni3RvpT6n3Ytb6jvEST7Sfhrz1OzS+zvrqNJsGiG9caJVYPPdzae4J36H3oLaY36H9ZnOa+aiQPIQh02Djvqz"
        "ILemrc93SwVOexGFyGedm7lgW9ivdOGZg/EqS+t8GY2esV1Rmo4qrySKhr/g8Zi01VvJRd+cByty8KrSbBqycHfGbcpK/1K2"
        "Ntk7p30xVLZRj7fFh23+Gza+u01ByxIP7HOjdONsgiOGVX6n/8XpM/2HKsvQfo2o7zLZpWAGefuc5W9M8vH5cmv85tV6eZRr"
        "cN/1j/xGOym2c+WyLyDj5reVDXDOvo70H0pfcmKXoo/ylC4le3c9EXlM1eVx53xj/0+G2J65PHUf+yivdFamFnvRZv+rNBdE"
        "BF2llEMbZqbTtTZSnmzzHFBn1CYSoh16OOM2I1O0x7nvpSXa2r+etSFrA/dC5pBiqPrgxGbujRv735vZLH/hHvZoS1njwvlt"
        "aO84OsRbd+gtuDzDycIqJh+CfXqjLQUNqteGfAhux5TPI41HvPWE0rg+7Q+vXfIhOKL3/GJNoZDaG/IhuH2hNLQOsddZxxbx"
        "2GtK6wy4vB756JwUKO2nKq9GPgQPlHZFXsOtY0w+BC/U/z6/1X3tp7ZcW5M9lZWNz3yj7q0XBbZVqVD6nXU45PxVsl8G9lVh"
        "HY7UbmPtZXrC1ybxqRH7NuD73faa/Oxvel5mE2Qd2A9iw/QyneRri/zsd8nfgdLZt9cV8uWVUhrFFx30/Xs39dtdL/Pl8Upa"
        "JbNXo/IWpIhof9iSE9u1KS3r6KzDTW7f/pbSqHPrNUgdTx7lVN5RpeHg3N11l104v8bm4cy/b/pkTvQaQ5Zp6/tl6+hKmcLx"
        "Ml9cluSdRejT95gtQo6Umbob9I4Rj28iz/ZhlY1VPX6WnfSFdRoqvzzihctknaryy9OnPrJO4Kwe97X/eKe2DqWGG6zVfS37"
        "QRCNBrGLxFt4Fxq3rvUVSvmUflvynDhJPv0tzX3XPLt20t9nI7LrSe7bHtuQJnL5nL3Efoly38HBToMP/R2l9pX9SBzVd1/y"
        "TVHum9ReUo4jm2tu49G05wGdvzOqd8eYu21S/Ygjdptein0W+2iPvA+YCebscMtptiylZHvwqsoqnlnR/rXnvhd5Prg8XsaU"
        "12m2Dv6t8rG0QpWnMV32f+2r7YvCxjz/pDwTs86P6z/p0/v/lvVJuok5tW1AIpD1ybqJKvl8CPjcfj2xn1fiU0WxT3PjS8fC"
        "ljJ5jdIuBpz2RvuGSUH6srTk7zVmIaGp0kZy39iRE3LDLdKe9FlU+wXpmmhCGq9n3i+SLRu/0V7zRbL4bu2Tbmwb5aw6P0km"
        "97vkt6AxIE7j9ZLwvjHrJ/9x/jxsibZddUYstzk9+GMMYZdT/I21f0Sfl6uQSadH+tc5kpNhI2l/UlyTyiaz5Wh/kp/1/cSE"
        "jPf5wTqmNWwGXo8G6ZgoVqzSMbU/x/SWuOkbSLMnHdMIehud9tOw++awkEvLcU3qubSfRkx+EUXv19l5LfKpEw4eZ+aW37QI"
        "n/fR48SIdhSz+nF2Haf6JtTwv9aIR/I6TGX9Z9xm1vO3tyn5SWz7WRwS67igcS7n0owoTtMyn6ZGsUtKuTQJ+Uc0aG5w7BKU"
        "/jqOKE5TZUsBqNmnzi6gOE1TH+fsccNxmtbgj18nkROYPW+L8nZjubduHT9CeXvyqTw08dbldWo4iTkMuJy8jrq924ipsb3l"
        "yvs06FZsxYF0f/bxK69z9HFQjH7Nq6io7mW6bEAxEbQ2T9bnTPb/yY+ebE6sT36TfqF6uldeM/tIsvamYIfO4OnF+M5+QazP"
        "UK5xHd/F+myzvs1EXJbXD3rLPqf+fMyho036trkfPelppahHa/ytq9Nu2KfzKZeW1vjG9/V8H9DY8z2RiivwuqWxjw87ZTZK"
        "aeZ0H/lJaQRFJbY+x3LsDbtH46DfRfrKdNN1OHLxfMK+SYYF9oX+Sf5ShFH3rso+Q8lrcl08bBcf359SXluTPRjHHrEKF1N0"
        "Tnb2ttkqfJPecsT5T1aDfLyJ0oS6d3Cn/Ua0NlwXsVnbV7I9ynxb0RhPnYF6d8LxIJ3zRpiRtyfPdZTGOXM8LL5zfvj1mNF+"
        "4JDviMcbsjLtB3Fhn7OnVX4vzwXSPe/8FL5ElrQvtG64Vx2WU34vsccbi4tBfrKdXHkr2jf7Ju4/hxWKdzA09vCJcYnITza0"
        "Rlwe9YmY7YxeJGXCOeydqqlci+PDHn4qL4noGDv2l3HZsp/rI/E5x7VO80q+0WfRXvshSUXX2FuU5sr+ZWZnA9xF6heofUGV"
        "fcW8JU5kLqk8azzgutbEwNiYTdjWz1Jax+Yavv2H9VSu47h/QHnfBzExNuyT5tGPNfIyKr7qVMZgL9un9/mZz+XMqU8Nt1Ck"
        "+o3m/M7mXGR6jgNpzPZMN/CUfw7S14fJqykF+pzdyqvJPhpJOad8+bQT8mm5Y/k2LDJf2DJW2nffBzuqDkkeebUoLvWIbBpM"
        "iwpuJwXzJpvAPEGmh0uNpEf56O/uV5djG7+WV+2Yyrk67HLgXfKFbhN7mDxoRRg38zGVeE18rU0RJk3IKF/EyX4iFrD1tXFE"
        "WMx9b10pGtF3g/ge62vniXY3971vivammfkMtr7IYZN7G7ANeKGZ971vfdblHsjOGVUdP//R3nWksTUWdH/8+k17V5d8B6l3"
        "eu2TQT7RT5T/o52C/IuJhJ2xN+yBsscm3LPkPhztzs1Mn2Adqvkz7pvKefAybZKb5qxUtUmGbX+caI9c5NLWeG9kh3pKbuqQ"
        "3PROPkYectNHhfZGuwn57PBCe6OWffQZR7cNkmNuDH/s6ZMJ+Rr5FNNQRPsQYyembbL3L9Kce7zv+CB7/6VH/q8N9ql0NMhl"
        "aXIng6Pc3IjJ15EVvViigygnTY6jQ3OmRveh7N+E7+WsWtuV+6caS/7uNETwQXi3yPRRSwTlZuaPyqqRsqpr3agLkn923Dnr"
        "+Vbpyi2jpL/he78n9+iXZnaHb1X6ptg0mtk7XKsypIAM9rrG8Vojo9Zrkq8Wjo0pOFqh2A3o7nlwYv9Pws/pN+UidwX5TCoS"
        "ZttdRwgh57OVj4W9IT9Pth1zILuVkb+L6Y7J5tI0qh0RXMiG8B+3e1OX/VTLfb/IteTTN+sOrK0p11AHvpysrSX7O3cmI86I"
        "bedt661tQ66tQZPDD/N32CCdCPtVOiqb9qtgmWFaULZXe6q7MWEbZ7GqEzZI2U8DxT5g26KCulc0quTDKfro5/a68T/6zf4O"
        "vjiw0zqv7xamHAPlx94l36XClPn1ypR3k2wAhEnGDvaFfTIE0SrN2ekIsxH9pG1QbMpPmqva5mTLPlIPL3k9kJJ32l9DxWun"
        "XL+LR4avXpQeemX2z0C2qILiEPbMOPMZJiwKpCnOk+kvXVX2fuBynubfv7P/6WeahJwCP/nwe/LD57Lf1J8ynPJzFwSN/LvB"
        "j+3sP/0W/khnuP3if+VpuFPnP8tTfWdMzWH6LDM+6p6yPwA5fa6zfNt/9M+j7x/+AJhvkSRv/5nn375Y3/P0D+x7qN6UFoa5"
        "tttbspURkeRVev4NsaeHFTlnAvahwHWWfErUa9P3w26+kia9DtHbrGMfVo20F/MbBvVeTXLevR59P/xxV1dJb95V33mfzNVb"
        "0lvm6F6tpJdQvsqWbfhWSAx7x/4too4sY3ArZH7lanKt9kaUlue1/JbrWRzq85wvyYGSAzhvi+92MeezvppeRhy8muyETC8W"
        "SW9DZfA9hbAp3mvmq4K/ZT/s0U/yW/bDkdrlhQv6bsg6ntdZLG5BDnd7aVd/6zgjibLfevzur41egejY57n8lv1SzH03zbS3"
        "x7sF+d0zejHpprj/5fdH1GM7eu5/+X1PeiX0q7BbttGrwI9Z7veB0avm6SSX+WbmvstGzyW++1HPgIpUsW3YR4gYFtxNsaDt"
        "ph7z9+EXQvnqMKbnUY63eZrHjRHbsbLc93hLa7h3h+8JhpTeFrOBSDZ+C7Yis6HsOt9e63cDxXQseZFI+5E/J67kRdhHh8m+"
        "ybPSZxOREE9S53hca5Pv/hw7Dm2i7ZDffLsvz8ewk/uW52A4y30P5Vmxpe+xU6HvkStCLovtEuz+uCnCGn3PFD7J+aNOOA8T"
        "8U4STqP5Avd9UPm1x2yoDfotGvu0l/vI8r/2jx/vhrHeH/vPSfxOVz4tc/tqQ/VzY0s+oAvk596evTrGyv0n2jxAHEfTnlX5"
        "yYjyJe0HyjX5Uhgb9oCqfG5M3iHHSU6redfvbsf0lrTHviKU7LOTfJ6xeQkgT0zWxG+Ijyq1aZD01Ds88q8uCkX2z3kifxBO"
        "NJwmtt/qkcaejRqHU4p/1aN4Dii9PuZHSSnFwTIoJsRmx+9mv+nNfJdiQTQXnHae2IE5OMi0ZpnT7BNhG9sNpSmqNG8Ue2LO"
        "r3237DPyPbHH5ojSGGXi1Z1DIBrGzsPNiPxtUGIfJDbZCG859kSR064ishEOqDxTpR1LmXx3ojTKd8W0QTru8we9D62u1Bt3"
        "OzVjij1hdVWaigiNzYXe6CU7Lqejb8ATv035PNq3Meya2U8o7Z3THm25s2yXHLdiyOX1KG7FvEf2pqs1v8sxHM8cBzf2/MQ6"
        "tznFyVtTGva6KKYTsoQRu2KSza2cvk7d7bwe1fP3g5/8ev9dtdW9z3GRx9hnCdJ9XnPYI09jSo63nt7zULp8FHKOlwH9Yqlk"
        "/Hr3x7Essrd2D9/Dij6wx/m3gEeup2vt7P8xD5T+I69HnTN75Y8rjeW0x7Lyo62Fq4qBw/oX8RKwew7PHblKr80xgbJ1nflb"
        "3vurn/2Sb/vjPu2wWPG9I/o5XP3qZ4U9ymif1RutbxVzuMehORvW9W4G/Ps94n/j+wf/u7qn/G+q7WmLPN8/2R9hlndVvQNV"
        "cbkE+V8RXiex3X9urj8ftD/ejxrjLs27Ju4JOf6O5ZWU7bbyizw+j3Pjns0JNS7ZfJmY45yOesDps3erjvIdvb2uOX40t3kS"
        "UD3E7rzm/st8KMQB7WSOkUz+8XroFugbt0Lch232R2HukmmP4zIdKf6aSLvDU88hQbZD5VBAOckr8aW3z3eDszjpfdB3OFHf"
        "H0mPHzeEZ/V9T3s+2fSGZI8t/LmTqDslWDpNNvz78BErS/Eq/nyX9BZ0N9o4K7wkZYYN+24Zd2Ov1+AgrkUuw5b8vN/T344R"
        "9Vr57yjpja9ZXD75naTYbcJepH8nu5y7/nblTiPUHOiuLH6M3nREhw1jLyWKk3QYyLOX/eI8vqXMmXvHZR9G5kN+4/lhH8aW"
        "CK95/zaP3yf24z1YYcj5TKU8Vwpz3/LM/pf/blA4ux3dn7LPC+dwVbHO+my7P0zE1v9Q+wfp6luLkJUa53d6G5rzPMDyX7dE"
        "YR/YUILnb7fUt+2XAyV5mfD32LPfooL+ngeNE/kJUv47u6VEGNE8apyN3G8b+ds4yr8h7ZYOdu5NqBuzYbbToTwPH/xopNY0"
        "OsNxqtdyj+K/GbHfvt7ZOMGIU/UmfZUm/O81LdK/ZMOVUH7G0plwl9L8NaJuP+gNOYYc7TsCtgddyStPyG9Hq8rzqyd55WlP"
        "f/clrzynb45JKHwy3hencMPrqlJVa+/A8e9c5h2M2YTK/RnTr8POobM3zI177l2kEfVvqT3/p97mzwXpMGRhNv/rSZ6vuuWy"
        "SsHwj/1lQ3EK3Z16u569AQ3dvt6XlI+VRzr1LkT79lH7SSaXDlW6l1w6uYdwvMip2l9/xjQMvyol3vdXJyF2HDPvhz2dlP+7"
        "Y3a2J4LOI57BsZSzs7JTeguUsK49Z4N34XoM2K+BPafyzRX93YvHfdcuNNQbERXPpxdtyNdmJeOhe1HBk3MbcVl7USWwqym+"
        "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"
        "HN8Msxq09mFhvq7cc39fc3/fDDdej8pxZSQPyCxd6yPK/T3+Kd85dWiNZolx6ZnV+6LhXcJUcB0eeqJc+n7u7yT394barvSR"
        "g7rMw6d2vC8aq/fxMN7ME/E+KovVXPYHlc11LDmbSQOvNn713Y/0e9Jb9YtBKvMpDtrdgTOIB3U/Jh3Ltl5YOvXVxI1v9Lbz"
        "uR7jfXgflUk/5xdoHOaucxsPi/w7xj2H/xwn/z4v1pX+q6HqEEa/6rCel8P3OfXVPiqG+bbKfOdbhU+G1c3P8qGvu49Ixjf+"
        "zpfSsc6r1y//R/22s11UbBu/yqW+Oc3udr5P8Bva/ke/z9za9VFmNV9nGmsev9LqGERPY5r99nt8DtOew/r78MN41AUe5H7M"
        "F1nuLV9e/ren9SPLu34Hal6UftRFt12W6z23nX/7n9o+dTc31fbxf5fbG99/9UuZdLBb0vsV52m+Pk+/4zbwRz+lpOOh9b8Y"
        "hY++in6tCdJjT2n9lgf3UK7FX2tuWF2Nd9ftjz7M/UZtwRsxtGlw4fukkepLnr8/x1DOL747KoXpr36mO7/9z/bKduwW9997"
        "Jf2elb64P/q48jfdQrbv954y2w9OM6demA7Drx9llqrFmXt9X7jbj2k5+L0PP9JBR03pWRfel9S/2ntZDK8nuUcdx6XzPVTr"
        "52d+shzZr/dJb176c28vhbfpiHTg9Ut4nxtqLKCjfp+VhdyTBnRvaWTj9PiN76Moz4W7Osq1/bjr4bFeTYbOejqoF2f7heyj"
        "+H1cFnKPFreAdMvuYCXbmfJdAt3zRPquVY4V7uNmsgw5F+WeVk9JFzgdyfY87ub4Xq00kHNQvPM9QGlwl/18mA4XB5nvVtLd"
        "lpEozkvX7YRods5lUpL8djk+zHeDFfLN7oLlOTLZVd8XGHfnNB1GefoP+nfhDt5lu+mc3ch6Z2P+PW+E7+Nd/Xum9raS/N9h"
        "OZJ7rTu5jEr13WQfbheSd1T1yR31JOsrxuArzNmYucpeJc3k5ibHgmO6E9G1lPCXZnqQFr9/Yibvi6i4CPMKIa5BAq/iqL+I"
        "JV0oXGR8dYNYsGb+nZQxf8/0FebpmPGfLfLPp5jnr2aWpZl+Zkxv83bKlAOnprK1pesvK5Ormrc00wycqA2qHhe2j8jzdRxU"
        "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"
        "13bI"
    ),
    "net.py": (
        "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"
        "1QQdYdOyF9nEhlTWtQmnjTwaTAud8P4fjDCj9A=="
    ),
    "Misc/odu_untag_pc.ps1": (
        "eNqtWmt708gV/u5fcR7hEgkixQlLuzg1S64LBUIah+UDyxPG0tjWWtZ4JTnGD6S/ve+ZGd1Mkm27zYfEkWbOnMt7ruMHpKLl"
        "1TItxORqEQaLfJd8mqtrScU0zun8aCunk2Iqs1QWlMTpjAqFV5LeHb8nldp/9P6JjDoPyJ2KLFqJTPpqPE6UiDxaiGK6TSKN"
        "aCTCGYmJiNOg8wCLP0zXfU0gLxTeGJrJmnKZXcuc3hycUZjEMi1yPNcLzTkUKZWRK4tpL9h99uzZNmj9wqv5H4/ZiRO9/NX5"
        "AVk+COKIxQLkooDogM5eHWGJKJhkXu+mmZSLHPQSMBynEz64PodW0zicMqmxyiBlBF5Ga33U0fn7viGIt/zgX3tP/Sc9ejuK"
        "ix0m6OQLieWhWDhgAJwdvTXShpkUBcQVVOqOxiIvfNYbn4MXRguGfD5VK6a3XNCjUvGPjDI8eiTGhcweYUsmr2VWPGaR1+Q6"
        "I7VMQ+l4OHpojKbAfQZm+9oURLsBDYcvm/Zlk4lsDmKRLEQ4BfcrUeBvZjgxNI20pZbxWVPDz1zNDdMaSGAIvEiR5aVKscSd"
        "L3PQkXwMU5/GidRc5LBgQiuVzXJP09sLoATspsN3ly/pQoqkkDNjtkWmFhA1ZhWC40zmhcgKzZWIxAL60BSeBOA+LrRGj18e"
        "ndNjLSTYCqdiFCdxsd6nTCUGOQyPa5EsQVSjNh4T7xVxkmt9lRzILwuVWx3ksigYMgL/rhQoT+K8yNaA1BqSRPm+EcGgSjJO"
        "UlWAlkzVcjIlV1AixwWcLwP5yS9AYBxZTWiQ8hnjTMxl7vWtkh+dZ7HKwDqvvhQTPOrRgMqn9NCoKIpzMUpktE1P8HakACyZ"
        "6ieWTn1e9cOn6c146GrH0oK/z8VEAm6JvAZqIzpXK5kNpzJJKqaCX78LKps/D0zMIDeSY7FMCu/urf5BWMSADNtVwTce0GJZ"
        "NByWzfPHu4GJYpnzwew/WrhwmWUMUGPmbQIMUogGm0xhos5CQNVuh+l+/EUkcQRxh7JwHU3f2SbHcsQfDXnH+2TWw+wg8alr"
        "Dx9QuWnjtYEnv9989S5a8uPdZ3vB7l9/DBB/Nle8luvbNr5Rk9seD8GgbL6I0+JT9wMcYihDPH/W63idTvcky1RmuD7P5FhC"
        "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"
    ),
}
EMBED_VERSION = "5b712c41b9fc"
# END EMBEDDED


CACHE_ROOT = os.path.join(
    os.environ.get("LOCALAPPDATA")
    or os.environ.get("XDG_CACHE_HOME")
    or tempfile.gettempdir(),
    "NokiaODU",
)


def prepare_scripts() -> None:
    """Materialise the embedded tools when running as a single file/exe."""
    global ORIG, NETMOD
    if not EMBEDDED:
        return
    dest = os.path.join(CACHE_ROOT, "scripts-" + (EMBED_VERSION or "dev"))
    os.makedirs(dest, exist_ok=True)
    for name, blob in EMBEDDED.items():
        path = os.path.join(dest, name)
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        data = zlib.decompress(base64.b64decode(blob.encode("ascii")))
        try:
            with open(path, "rb") as fh:
                if fh.read() == data:
                    continue
        except OSError:
            pass
        with open(path, "wb") as fh:
            fh.write(data)
    ORIG = os.path.join(dest, "core.py")
    NETMOD = os.path.join(dest, "net.py")


prepare_scripts()

# The username / broker the original toolkit ships with (oktopus defaults).
DEFAULT_ENDPOINT = "oktopusController"
DEFAULT_MQTT_USER = "os::D8EFCD-ANKODACF00139536"
DEFAULT_MQTT_PASS = "any"

NET_CMDS = {
    "net", "doctor", "nic", "offload", "vlan", "route", "web", "guard",
    "wan", "bench", "persist", "superadmin", "fix", "snapshot", "menu",
}
CORE_CMDS = {
    "status", "apply", "revert", "load", "rescue", "deploy", "upload", "full",
    "speed", "signal", "radio", "bootlog", "mqtt", "verify", "purge", "ports",
    "fwstatus", "fwswitch", "factory-reset", "untag", "retag", "bounce",
    "tk", "toolkit-cli", "exec",
}

# ---------------------------------------------------------------------------
# colour / console
# ---------------------------------------------------------------------------
_ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")

PALETTE = {
    "brand":  "#22d3ee",
    "accent": "#e879f9",
    "green":  "#34d399",
    "amber":  "#fbbf24",
    "red":    "#fb7185",
    "blue":   "#60a5fa",
    "violet": "#a78bfa",
    "teal":   "#2dd4bf",
    "slate":  "#9fb0c7",
    "white":  "#f8fafc",
    "dim":    "#6b7c93",
    # friendly aliases (the step tables use plain ANSI names)
    "yellow":  "#fbbf24",
    "cyan":    "#22d3ee",
    "magenta": "#e879f9",
    "grey":    "#9fb0c7",
    "gray":    "#9fb0c7",
}

COLOR = True
ASCII = False


def _hex_rgb(h: str) -> tuple[int, int, int]:
    h = PALETTE.get(h, h)
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    try:
        return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    except (ValueError, IndexError):
        # never crash the UI over an unknown colour name
        r, g, b = _hex_rgb(PALETTE["slate"])
        return r, g, b


def init_console(color_mode: str = "auto", ascii_mode: bool = False) -> None:
    global COLOR, ASCII
    ASCII = bool(ascii_mode)
    if os.environ.get("NO_COLOR"):
        COLOR = False
    elif color_mode == "never":
        COLOR = False
    elif color_mode == "always":
        COLOR = True
    else:
        COLOR = bool(getattr(sys.stdout, "isatty", lambda: False)())
    if os.name == "nt":
        # Turn on virtual-terminal processing so ANSI works in conhost too.
        try:
            import ctypes

            k = ctypes.windll.kernel32
            h = k.GetStdHandle(-11)
            mode = ctypes.c_uint32()
            if k.GetConsoleMode(h, ctypes.byref(mode)):
                k.SetConsoleMode(h, mode.value | 0x0004)
        except Exception:
            pass
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def style(text: str, color: str | None = None, bold: bool = False,
          dim: bool = False) -> str:
    if not COLOR:
        return text
    codes = []
    if color:
        r, g, b = _hex_rgb(color)
        codes.append("38;2;%d;%d;%d" % (r, g, b))
    if bold:
        codes.append("1")
    if dim:
        codes.append("2")
    if not codes:
        return text
    return "\x1b[" + ";".join(codes) + "m" + text + "\x1b[0m"


def gradient(text: str, a: str = "brand", b: str = "accent") -> str:
    if not COLOR:
        return text
    r1, g1, b1 = _hex_rgb(a)
    r2, g2, b2 = _hex_rgb(b)
    n = max(1, len(text) - 1)
    out = []
    for i, ch in enumerate(text):
        t = i / n
        r = round(r1 + (r2 - r1) * t)
        g = round(g1 + (g2 - g1) * t)
        bl = round(b1 + (b2 - b1) * t)
        out.append("\x1b[38;2;%d;%d;%dm%s" % (r, g, bl, ch))
    return "".join(out) + "\x1b[0m"


def vlen(s: str) -> int:
    return len(_ANSI_RE.sub("", s))


W = 74          # outer panel width
INNER = W - 4   # text width inside "│ " ... " │"

BOX = {
    False: dict(tl="╭", tr="╮", bl="╰", br="╯", h="─", v="│"),
    True:  dict(tl="+", tr="+", bl="+", br="+", h="-", v="|"),
}


def panel(title: str = "", subtitle: str = "", rows: list[str] | None = None) -> None:
    b = BOX[ASCII]
    print(style(b["tl"] + b["h"] * (W - 2) + b["tr"], "slate", dim=True))
    if title:
        head = style(title, "brand", bold=True)
        if subtitle:
            head += "  " + style(subtitle, "dim")
        print(style(b["v"], "slate", dim=True) + " " + head
              + " " * max(0, INNER - vlen(head)) + " "
              + style(b["v"], "slate", dim=True))
        print(style(b["v"] + b["h"] * (W - 2) + b["v"], "slate", dim=True))
    for row in rows or []:
        print(style(b["v"], "slate", dim=True) + " " + row
              + " " * max(0, INNER - vlen(row)) + " "
              + style(b["v"], "slate", dim=True))
    print(style(b["bl"] + b["h"] * (W - 2) + b["br"], "slate", dim=True))


def two_col(key: str, label: str, hint: str = "", color: str = "brand") -> str:
    left = style("[" + key.rjust(2) + "]", color, bold=True) + " " \
        + style(label, "white")
    if not hint:
        return left
    pad = INNER - vlen(left) - vlen(hint)
    if pad < 1:
        pad = 1
    return left + " " * pad + style(hint, "dim")


def group_row(label: str) -> str:
    mark = "-- " if ASCII else "── "
    line = mark + label + " "
    line += ("-" if ASCII else "─") * max(0, INNER - vlen(line))
    return style(line, "slate", dim=True)


# ---------------------------------------------------------------------------
# banner / headers
# ---------------------------------------------------------------------------
ART = [
    "███╗   ██╗ ██████╗ ██╗  ██╗██╗ █████╗ ",
    "████╗  ██║██╔═══██╗██║ ██╔╝██║██╔══██╗",
    "██╔██╗ ██║██║   ██║█████╔╝ ██║███████║",
    "██║╚██╗██║██║   ██║██╔═██╗ ██║██╔══██║",
    "██║ ╚████║╚██████╔╝██║  ██╗██║██║  ██║",
    "╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚═╝╚═╝  ╚═╝",
]


def banner() -> None:
    print()
    if ASCII or not COLOR:
        print("  " + style("NOKIA ODU  ::  GUIDED FLOW", "brand", bold=True))
    else:
        for line in ART:
            print("  " + gradient(line, "brand", "accent"))
    print("  " + style("AOD311NK  ·  root & network flow  ·  single-file toolkit",
                       "dim"))
    b = BOX[ASCII]
    if ASCII or not COLOR:
        row = "TOOL BY  -  Soodsanchit1 (GitHub)  |  bossbaby0107 (Discord)"
    else:
        row = (style("TOOL BY", "brand", bold=True)
               + "  " + style("\u2014", "dim") + "  "
               + style("Soodsanchit1", "brand", bold=True)
               + " " + style("(GitHub)", "dim")
               + "  " + style("\u00b7", "dim") + "  "
               + style("bossbaby0107", "accent", bold=True)
               + " " + style("(Discord)", "dim"))
    print("  " + style(b["tl"] + b["h"] * (W - 2) + b["tr"], "slate", dim=True))
    print("  " + style(b["v"], "slate", dim=True) + " " + row
          + " " * max(0, INNER - vlen(row)) + " "
          + style(b["v"], "slate", dim=True))
    print("  " + style(b["bl"] + b["h"] * (W - 2) + b["br"], "slate", dim=True))
    print()


def step_header(code: str, title: str, subtitle: str = "") -> None:
    print()
    print("  " + gradient(code + "  " + title, "brand", "accent"))
    if subtitle:
        print("  " + style(subtitle, "dim"))
    print("  " + style("─" * (W - 4), "slate", dim=True))


# ---------------------------------------------------------------------------
# config
# ---------------------------------------------------------------------------
class Cfg:
    def __init__(self, host: str, key: str, web_pass: str, port: int,
                 broker: str, endpoint: str, mqtt_user: str, mqtt_pass: str,
                 transport: str, yes: bool, dry: bool, color: str,
                 ascii_mode: bool):
        self.host = host
        self.key = key
        self.web_pass = web_pass or os.environ.get("ODU_PASS", "") or ""
        self.port = port
        self.broker = broker
        self.endpoint = endpoint
        self.mqtt_user = mqtt_user
        self.mqtt_pass = mqtt_pass
        self.transport = transport
        self.yes = yes
        self.dry = dry
        self.color = color
        self.ascii = ascii_mode


CONFIG_PATH = os.path.join(WORKDIR, "nokiaodu.json")


def load_config() -> dict:
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save_config(cfg: Cfg) -> bool:
    try:
        with open(CONFIG_PATH, "w", encoding="utf-8") as fh:
            json.dump({"host": cfg.host, "key": cfg.key}, fh, indent=2)
            fh.write("\n")
        return True
    except OSError as exc:
        bad("could not save %s: %s" % (CONFIG_PATH, exc))
        return False


def clean_host(value: str) -> str:
    v = (value or "").strip()
    for prefix in ("https://", "http://"):
        if v.lower().startswith(prefix):
            v = v[len(prefix):]
    v = v.split("/", 1)[0].strip()
    return v


def set_host(cfg: Cfg) -> None:
    step_header("CONNECTION", "Set the ODU address",
                "IP or hostname the tool should talk to")
    panel("current", None, [
        two_col("ODU", cfg.host, "https + SSH target", "cyan"),
        two_col("PC", ip_towards(cfg.host) or "not reachable", "", "slate"),
        two_col("key", "present" if os.path.isfile(cfg.key) else "missing",
                cfg.key, "green" if os.path.isfile(cfg.key) else "red"),
        two_col("cfg", CONFIG_PATH, "", "dim"),
    ])
    new = clean_host(ask("ODU IP or hostname", cfg.host))
    if not new:
        info("cancelled")
        return
    if not re.match(r"^[A-Za-z0-9_.:-]+$", new):
        bad("that does not look like an IP address or hostname")
        return
    cfg.host = new
    _PROBE_CACHE["data"] = None
    ok("ODU address is now " + cfg.host)
    if confirm("remember this address for the next launch?", True, cfg):
        if save_config(cfg):
            ok("saved to " + CONFIG_PATH)
    p = probe(cfg)
    if p["443"] or p["22"]:
        ok("the ODU answers at the new address")
    else:
        info("no answer yet on :443 / :22 - check the cable or the address")


# ---------------------------------------------------------------------------
# prompts
# ---------------------------------------------------------------------------
def ask_raw(prompt: str) -> str:
    sym = "?" if ASCII else "❯"
    try:
        return input("  " + style(prompt + " " + sym + " ", "brand", bold=True)).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        raise SystemExit(0)


def ask(prompt: str, default: str = "") -> str:
    d = " [" + default + "]" if default else ""
    try:
        v = input("  " + style(prompt + d + ": ", "brand", bold=True)).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        raise SystemExit(0)
    return v or default


def ask_secret(prompt: str) -> str:
    try:
        return getpass.getpass("  " + prompt + ": ")
    except (EOFError, KeyboardInterrupt):
        print()
        return ""


def confirm(prompt: str, default: bool = False, cfg: Cfg | None = None,
            forceable: bool = True) -> bool:
    """Ask yes/no. --yes only skips *routine* prompts (forceable=True)."""
    if cfg is not None and cfg.yes and forceable:
        return True
    suffix = " [Y/n]" if default else " [y/N]"
    try:
        v = input("  " + style(prompt + suffix + " ", "amber", bold=True)).strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return False
    if not v:
        return default
    return v in ("y", "yes")


def pause(cfg: Cfg) -> None:
    if cfg.dry or not getattr(sys.stdin, "isatty", lambda: False)():
        return
    try:
        input("  " + style("Press Enter to continue...", "dim"))
    except (EOFError, KeyboardInterrupt):
        print()


def ok(msg: str) -> None:
    print("  " + style(("[ok] " if ASCII else "✓ ") + msg, "green", bold=True))


def bad(msg: str) -> None:
    print("  " + style(("[x] " if ASCII else "✗ ") + msg, "red", bold=True))


def info(msg: str) -> None:
    print("  " + style(("[i] " if ASCII else "• ") + msg, "slate", dim=True))


# ---------------------------------------------------------------------------
# networking helpers
# ---------------------------------------------------------------------------
def ip_towards(host: str) -> str:
    """Best-effort: which local address would be used to reach `host`."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect((host, 443))
            return s.getsockname()[0]
        finally:
            s.close()
    except Exception:
        return ""


def port_up(host: str, port: int, timeout: float = 0.6) -> bool:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        try:
            return s.connect_ex((host, port)) == 0
        finally:
            s.close()
    except Exception:
        return False


_PROBE_CACHE = {"t": 0.0, "data": None}


def probe(cfg: Cfg) -> dict:
    import time
    now = time.time()
    if _PROBE_CACHE["data"] is not None and now - _PROBE_CACHE["t"] < 8:
        return _PROBE_CACHE["data"]
    data = {
        "443": port_up(cfg.host, 443),
        "22": port_up(cfg.host, 22),
        "2227": port_up(cfg.host, 2227),
        "pc": ip_towards(cfg.host),
        "key": os.path.isfile(cfg.key),
    }
    _PROBE_CACHE.update(t=now, data=data)
    return data


def dot(up: bool, label: str) -> str:
    glyph = "●" if up else "○"
    color = "green" if up else "red"
    return style(glyph + " " + label, color)


def status_line(cfg: Cfg) -> None:
    p = probe(cfg)
    bits = [
        style("ODU ", "dim") + style(cfg.host, "white", bold=True),
        dot(p["443"], ":443"),
        dot(p["22"], ":22"),
        dot(p["2227"], ":2227"),
    ]
    if p["pc"]:
        bits.append(style("PC ", "dim") + style(p["pc"], "white"))
    bits.append(style("key ", "dim")
                + (style("✓", "green") if p["key"] else style("✗", "red")))
    print("  " + style("  ·  ", "dim").join(bits))
    print()


def ensure_web_pass(cfg: Cfg, required: bool = True) -> bool:
    if cfg.web_pass:
        return True
    info("a web UI password is needed (the toolkit also tries stock defaults)")
    p = ask_secret("ODU web UI password (blank = try defaults)")
    if p:
        cfg.web_pass = p
    if required and not cfg.web_pass:
        info("continuing without a password; the toolkit will try candidates")
    return bool(cfg.web_pass)


# ---------------------------------------------------------------------------
# command runners
# ---------------------------------------------------------------------------
SECRET_FLAGS = {"--web-pass", "--mqtt-password", "--superadmin-pass",
                "--admin-pass", "--password"}


def redact(cmd: list[str]) -> list[str]:
    out = []
    hide = False
    for tok in cmd:
        if hide:
            out.append("***")
            hide = False
            continue
        out.append(tok)
        if tok in SECRET_FLAGS:
            hide = True
    return out


def script_command(script: str, args: list[str]) -> list[str]:
    """Run a companion script either directly or through the frozen exe."""
    if FROZEN:
        return [sys.executable, "--run-script", os.path.basename(script)] + list(args)
    return [sys.executable, script] + list(args)


def run_script(cfg: Cfg, script: str, args: list[str]) -> int:
    if not os.path.isfile(script):
        bad("missing script: " + script)
        return 2
    cmd = script_command(script, args)
    shown = " ".join(redact(cmd))
    if cfg.dry:
        print("  " + style("[dry-run] ", "amber", bold=True)
              + style(shown, "slate"))
        return 0
    print("  " + style("$ ", "dim") + style(shown, "slate", dim=True))
    env = os.environ.copy()
    if cfg.web_pass:
        env["ODU_PASS"] = cfg.web_pass
    # Let NokiaNet re-enter the frozen exe instead of trying to run a .py as if
    # it were an interpreter.
    if FROZEN:
        env["NOKIAODU_RUNNER"] = sys.executable
        env["NOKIAODU_SCRIPTS"] = os.path.dirname(ORIG)
    else:
        env.pop("NOKIAODU_RUNNER", None)
    try:
        rc = subprocess.call(cmd, cwd=WORKDIR, env=env)
    except KeyboardInterrupt:
        print()
        return 130
    if rc == 0:
        ok("completed")
    else:
        bad("finished with exit code %s" % rc)
    return rc


def core_run(cfg: Cfg, args: list[str]) -> int:
    a = list(args)
    if "--key" not in a:
        a = ["--key", cfg.key] + a
    return run_script(cfg, ORIG, a)


def net_run(cfg: Cfg, args: list[str]) -> int:
    return run_script(cfg, NETMOD, args)


def net_cmd(cfg: Cfg, args: list[str]) -> int:
    g = ["--host", cfg.host]
    if cfg.key:
        g += ["--key", cfg.key]
    if cfg.port:
        g += ["--port", str(cfg.port)]
    return net_run(cfg, g + list(args))


def tk_args(cfg: Cfg, extra: list[str]) -> list[str]:
    a = ["tk", "--host", cfg.host]
    if cfg.key:
        a += ["--key", cfg.key]
    if cfg.web_pass:
        a += ["--web-pass", cfg.web_pass]
    return a + list(extra)


def run_tk(cfg: Cfg, extra: list[str]) -> int:
    return core_run(cfg, tk_args(cfg, extra))


def ssh_run(cfg: Cfg, script: str, timeout: int = 120):
    """Run a shell script as root on the ODU over the installed key."""
    if not os.path.isfile(cfg.key):
        return 1, "no SSH key at " + cfg.key
    ports = [cfg.port] if cfg.port else [22, 2227]
    last = ""
    for port in ports:
        cmd = [
            "ssh", "-i", cfg.key, "-p", str(port),
            "-o", "StrictHostKeyChecking=no",
            "-o", "UserKnownHostsFile=/dev/null",
            "-o", "BatchMode=yes",
            "-o", "ConnectTimeout=8",
            "root@" + cfg.host, "sh -s",
        ]
        if cfg.dry:
            print("  " + style("[dry-run] ", "amber", bold=True)
                  + style("ssh -p %d root@%s sh -s <<script" % (port, cfg.host),
                          "slate"))
            return 0, ""
        try:
            p = subprocess.run(cmd, input=script, text=True, capture_output=True,
                               timeout=timeout)
        except subprocess.TimeoutExpired:
            last = "timeout"
            continue
        except Exception as exc:  # noqa: BLE001
            last = str(exc)
            continue
        if p.returncode == 0:
            return 0, (p.stdout or "") + (p.stderr or "")
        last = (p.stdout or "") + (p.stderr or "")
    return 1, last


# ---------------------------------------------------------------------------
# step 1 - TR-369 / Oktopus
# ---------------------------------------------------------------------------
def tr369_configure(cfg: Cfg, custom: bool) -> None:
    pc = ip_towards(cfg.host) or "192.168.0.222"
    broker = ask("MQTT broker host", pc) if custom else (cfg.broker or pc)
    port = ask("MQTT broker port", "1883") if custom else "1883"
    endpoint = (ask("USP controller endpoint", cfg.endpoint or DEFAULT_ENDPOINT)
                if custom else (cfg.endpoint or DEFAULT_ENDPOINT))
    user = (ask("MQTT username", cfg.mqtt_user or DEFAULT_MQTT_USER)
            if custom else (cfg.mqtt_user or DEFAULT_MQTT_USER))
    pw = (ask_secret("MQTT password") or DEFAULT_MQTT_PASS
          if custom else (cfg.mqtt_pass or DEFAULT_MQTT_PASS))
    transport = (ask("Transport (TCP/IP or TLS)", cfg.transport or "TCP/IP")
                 if custom else (cfg.transport or "TCP/IP"))
    ensure_web_pass(cfg, required=True)
    print()
    info("broker   : %s:%s" % (broker, port))
    info("endpoint : %s" % endpoint)
    info("username : %s" % user)
    info("transport: %s" % transport)
    if not confirm("write this TR-369 configuration to the ODU?", True, cfg):
        info("cancelled")
        return
    extra = [
        "--oneclick",
        "--no-ssh",
        "--mqtt-broker", broker,
        "--mqtt-port", str(port),
        "--endpoint", endpoint,
        "--transport", transport,
        "--mqtt-user", user,
        "--mqtt-password", pw,
        "--yes",
    ]
    if confirm("reboot afterwards to apply the transport change?", False, cfg,
               forceable=False):
        extra.append("--reboot")
    run_tk(cfg, extra)


def step1(cfg: Cfg) -> None:
    rows = [
        (None, two_col("1", "Configure TR-369 / Oktopus (defaults)",
                       "broker = this PC:1883", "green")),
        (None, two_col("2", "Configure TR-369 (custom broker / creds)",
                       "advanced", "cyan")),
        (None, two_col("3", "Show current TR-369 / MQTT state",
                       "read-only", "blue")),
        (None, two_col("0", "Back", "main menu", "red")),
    ]
    while True:
        step_header("STEP 1", "TR-369 / Oktopus (MQTT)",
                    "USP controller + MQTT broker over the web UI")
        panel("what this does", "built-in TR-369 module",
              [r[1] for r in rows])
        ch = ask_raw("select")
        if ch in ("", "0", "b", "back", "q"):
            return
        if ch == "1":
            tr369_configure(cfg, custom=False)
            pause(cfg)
        elif ch == "2":
            tr369_configure(cfg, custom=True)
            pause(cfg)
        elif ch == "3":
            ensure_web_pass(cfg, required=False)
            core_run(cfg, ["mqtt", "--host", cfg.host])
            pause(cfg)
        else:
            bad("no such option: " + ch)


# ---------------------------------------------------------------------------
# step 2 - inject SSH key
# ---------------------------------------------------------------------------
def inject_key(cfg: Cfg, mode: str) -> None:
    if mode == "bootstrap":
        ensure_web_pass(cfg, required=True)
        if not confirm("bootstrap root SSH through the web UI?", True, cfg):
            return
        run_tk(cfg, ["--bootstrap", "--yes"])
    elif mode == "fresh":
        if not confirm("rotate the SSH key and reinstall persistent root?", False,
                        cfg, forceable=False):
            return
        run_tk(cfg, ["--install", "--fresh-key", "--yes"])
    else:
        ensure_web_pass(cfg, required=False)
        run_tk(cfg, ["--install", "--yes"])
    if not cfg.dry and confirm("verify SSH access now?", True, cfg):
        run_tk(cfg, ["--check"])


def step2(cfg: Cfg) -> None:
    while True:
        step_header("STEP 2", "Inject SSH key",
                    "install the public key and persistent root SSH")
        panel("choose the situation",
              "built-in SSH key tools",
              [
                  two_col("1", "Bootstrap via web injection",
                          "fresh device, no SSH yet", "amber"),
                  two_col("2", "Install / repair persistent root",
                          "SSH may still be down", "blue"),
                  two_col("3", "Rotate SSH key", "fresh keypair", "violet"),
                  two_col("4", "Fresh ODU over VLAN 1999",
                          "can't reach it at all", "cyan"),
                  two_col("0", "Back", "main menu", "red"),
              ])
        ch = ask_raw("select")
        if ch in ("", "0", "b", "back", "q"):
            return
        if ch == "1":
            inject_key(cfg, "bootstrap")
            pause(cfg)
        elif ch == "2":
            inject_key(cfg, "install")
            pause(cfg)
        elif ch == "3":
            inject_key(cfg, "fresh")
            pause(cfg)
        elif ch == "4":
            fresh_odu_guide(cfg)
            pause(cfg)
        else:
            bad("no such option: " + ch)


# ---------------------------------------------------------------------------
# step 3 - SSH access
# ---------------------------------------------------------------------------
def change_password(cfg: Cfg) -> None:
    who = ask("change which account? (root / AOD311NK / both)", "both")
    if who.lower() not in ("root", "aod311nk", "both"):
        bad("choose root, AOD311NK or both")
        return
    args = ["--change-password", "--yes"]
    if who.lower() != "both":
        args += ["--user", "root" if who.lower() == "root" else "AOD311NK"]
    ensure_web_pass(cfg, required=False)
    run_tk(cfg, args)


def step3(cfg: Cfg) -> None:
    while True:
        step_header("STEP 3", "SSH access",
                    "verify, rescue or re-key the root login")
        panel("options", "built-in root tools",
              [
                  two_col("1", "Verify root SSH access", "key auth", "green"),
                  two_col("2", "Port probe", "22 / 23 / 443 / 2227", "cyan"),
                  two_col("3", "Rescue sshd on :2227", "out-of-band", "amber"),
                  two_col("4", "Change account passwords", "root / AOD311NK", "violet"),
                  two_col("0", "Back", "main menu", "red"),
              ])
        ch = ask_raw("select")
        if ch in ("", "0", "b", "back", "q"):
            return
        if ch == "1":
            run_tk(cfg, ["--check"])
            pause(cfg)
        elif ch == "2":
            core_run(cfg, ["ports", "--host", cfg.host])
            pause(cfg)
        elif ch == "3":
            core_run(cfg, ["rescue", "--host", cfg.host])
            pause(cfg)
        elif ch == "4":
            change_password(cfg)
            pause(cfg)
        else:
            bad("no such option: " + ch)


# ---------------------------------------------------------------------------
# step 4 - permanent root
# ---------------------------------------------------------------------------
def purge(cfg: Cfg) -> None:
    print()
    bad("This removes ALL persistent toolkit changes from the device:")
    info("/systemrw/offload, /configs/permanent, the Aic boot hook,")
    info("the /etc/shadow bind, injected SSH keys and superadmin logins.")
    info("Only the vendor's stock login will remain (password may be unknown).")
    print()
    try:
        ans = input("  " + style("Type 'yes' to wipe the device: ", "red", bold=True)).strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return
    if ans != "yes":
        info("cancelled")
        return
    core_run(cfg, ["purge", "--yes", "--host", cfg.host])


def step4(cfg: Cfg) -> None:
    while True:
        step_header("STEP 4", "Permanent root",
                    "supervisor + aic detector + shadow bind")
        panel("options", "built-in root tools",
              [
                  two_col("1", "Permanent root fix / install payload",
                          "recommended", "blue"),
                  two_col("2", "Recover after reset", "re-apply payload", "green"),
                  two_col("3", "Show persistent layout", "read-only", "cyan"),
                  two_col("4", "Full remove / uninstall", "DANGER", "red"),
                  two_col("0", "Back", "main menu", "red"),
              ])
        ch = ask_raw("select")
        if ch in ("", "0", "b", "back", "q"):
            return
        if ch == "1":
            if confirm("install the persistent root payload?", True, cfg):
                run_tk(cfg, ["--install", "--yes"])
            pause(cfg)
        elif ch == "2":
            if confirm("re-apply the persistent payload after a reset?", True, cfg):
                run_tk(cfg, ["--recover", "--yes"])
            pause(cfg)
        elif ch == "3":
            run_tk(cfg, ["--layout"])
            pause(cfg)
        elif ch == "4":
            purge(cfg)
            pause(cfg)
        else:
            bad("no such option: " + ch)


# ---------------------------------------------------------------------------
# step 5 - superadmin web logins
# ---------------------------------------------------------------------------
REMOVE_SUPERADMIN = r"""
X=/configs/permanent/x
[ -f "$X" ] && sed -i '/webaccount_keep/d' "$X"
[ -f "$X" ] && sed -i '/account_reset_once/d' "$X"
rm -f /configs/permanent/webaccount_keep.sh \
      /configs/permanent/account_reset_once \
      /configs/permanent/account_default
cfgcli --save-flash-now -s \
  InternetGatewayDevice.X_Authentication.WebAccount.Enable false >/dev/null 2>&1
cfgcli --save-flash-now -s \
  InternetGatewayDevice.X_Authentication.Account.UserName admin >/dev/null 2>&1
rm -f /tmp/login_err
echo removed
"""


def superadmin_setup(cfg: Cfg, persist: bool) -> None:
    print()
    info("the carrier login is separate from the normal 'admin' account")
    user = ask("superadmin username", "superadmin")
    pw = ask_secret("superadmin password (required)")
    if not pw:
        bad("a superadmin password is required")
        return
    admin_pw = ask_secret("new 'admin' password (blank = keep current)")
    if not confirm("create the admin + superadmin web logins (%s)?"
                   % ("PERMANENT" if persist else "EPHEMERAL"), True, cfg):
        return
    rest = ["--superadmin-pass", pw, "--superadmin-user", user]
    if admin_pw:
        rest += ["--admin-pass", admin_pw]
    if persist:
        rest.append("--persist")
    ensure_web_pass(cfg, required=False)
    net_cmd(cfg, ["superadmin"] + rest)


def superadmin_remove(cfg: Cfg) -> None:
    print()
    bad("This disables the WebAccount superadmin and leaves the normal 'admin'")
    info("login in place with its current password.")
    if not confirm("remove the superadmin login?", False, cfg, forceable=False):
        return
    rc, text = ssh_run(cfg, REMOVE_SUPERADMIN)
    print()
    print("  " + style((text or "").strip() or "(no output)", "slate", dim=True))
    if rc == 0:
        ok("superadmin login removed")
    else:
        bad("remove failed (see output above)")


def step5(cfg: Cfg) -> None:
    while True:
        step_header("STEP 5", "Superadmin web login",
                    "carrier WebAccount (is_ctc_admin=1) + normal admin")
        panel("options", "superadmin  ->  built-in toolkit",
              [
                  two_col("1", "Setup admin + superadmin  PERMANENT",
                          "survives reboot", "blue"),
                  two_col("2", "Setup admin + superadmin  EPHEMERAL",
                          "vanishes on reboot", "green"),
                  two_col("3", "Verify both logins", "read-only", "cyan"),
                  two_col("4", "Remove superadmin login", "disable WebAccount", "red"),
                  two_col("0", "Back", "main menu", "red"),
              ])
        ch = ask_raw("select")
        if ch in ("", "0", "b", "back", "q"):
            return
        if ch == "1":
            superadmin_setup(cfg, persist=True)
            pause(cfg)
        elif ch == "2":
            superadmin_setup(cfg, persist=False)
            pause(cfg)
        elif ch == "3":
            net_cmd(cfg, ["superadmin", "show"])
            pause(cfg)
        elif ch == "4":
            superadmin_remove(cfg)
            pause(cfg)
        else:
            bad("no such option: " + ch)


# ---------------------------------------------------------------------------
# step 6 - network scripts (NokiaNet)
# ---------------------------------------------------------------------------
def ask_sub(cfg: Cfg, group: str, options: list[str], default: str) -> str:
    opts = list(options) + ["back"]
    a = ask("%s (%s)" % (group, "/".join(opts)), default).lower()
    if a in ("", "0", "b", "back", "q"):
        return ""
    if a not in options:
        bad("choose one of: " + ", ".join(options))
        return ""
    return a


def apply_ports(cfg: Cfg, mode: str, wording: str) -> None:
    if not confirm("apply the fast path and make %s?" % wording, True, cfg):
        return
    net_cmd(cfg, ["offload", mode, "--yes"])
    after_fastpath(cfg, mode)


def stable_mode(cfg: Cfg) -> None:
    """Keep the untagged switch path, but stop loading the pump module.

    On some units aod_dbpump.ko causes PS_HOLD hard resets; the 0x7AA / 0x2E
    fix and the bridge do not need it.
    """
    step_header("STABLE MODE", "Switch + bridge, no pump",
                "stops the reset loop without losing the untagged door")
    panel("what changes", "reversible", [
        two_col("1", "0x7AA stays 0x0", "both ports untagged", "green"),
        two_col("2", "0x2E stays 0x4c90", "egress keep", "green"),
        two_col("3", "aod_dbpump.ko -> .disabled", "no reload on boot", "amber"),
        two_col("4", "rmmod aod_dbpump", "runtime unload", "amber"),
        "",
        two_col("i", "undo", "rename back + offload both", "dim"),
    ])
    if not confirm("disable the pump and keep the switch fast path?", True, cfg):
        return
    if cfg.dry:
        return
    script = (
        "A=/systemrw/offload; "
        "[ -f $A/aod_dbpump.ko ] && mv -f $A/aod_dbpump.ko $A/aod_dbpump.ko.disabled; "
        "rmmod aod_dbpump; "
        "/usr/sbin/switch reg w 1962 0; "
        "/usr/sbin/switch reg w 46 19600; "
        "/usr/sbin/switch reg r 1962; "
        "/usr/sbin/switch reg r 46")
    rc, out = ssh_run(cfg, script, timeout=60)
    text = (out or "").lower()
    if rc == 0 and "0x0" in text and "0x4c90" in text:
        ok("stable mode on: pump off, 0x7AA=0x0, 0x2E=0x4c90")
    elif rc == 0:
        warn("pump disabled, but the register read-back looks different:")
        info((out or "").strip().replace("\n", " | ")[:200])
    else:
        bad("could not reach the ODU over SSH: " + (out or "").strip()[:160])


# ---------------------------------------------------------------------------
# fresh-ODU door handling: stock = VLAN 1999 tagged, fast path = VLAN 0
# ---------------------------------------------------------------------------
def pc_iface(cfg: Cfg) -> str:
    ip = ip_towards(cfg.host)
    if not ip:
        return ""
    try:
        out = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "(Get-NetIPAddress -IPAddress '%s' -ErrorAction SilentlyContinue)"
             ".InterfaceAlias" % ip],
            capture_output=True, text=True, timeout=20).stdout.strip()
        return out
    except (OSError, subprocess.SubprocessError):
        return ""


def pc_vlan_state(cfg: Cfg) -> dict:
    name = pc_iface(cfg)
    if not name:
        return {}
    ps = (
        "Get-NetAdapterAdvancedProperty -Name '%s' -ErrorAction SilentlyContinue "
        "| Where-Object {$_.RegistryKeyword -in 'RegVlanid','*PriorityVlanTag'} "
        "| ForEach-Object { \"$($_.RegistryKeyword)=$($_.RegistryValue)\" }"
        % name)
    try:
        out = subprocess.run(["powershell", "-NoProfile", "-Command", ps],
                             capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return {}
    st = {}
    for line in (out or "").splitlines():
        k, _, v = line.partition("=")
        st[k.strip()] = v.strip().strip("{}")
    st["_iface"] = name
    return st


def set_pc_vlan(cfg: Cfg, vlan: int, priority: int = 3) -> bool:
    """Elevated NIC VLAN change (UAC). Restarts the adapter (~15 s drop)."""
    name = pc_vlan_state(cfg).get("_iface") or pc_iface(cfg)
    if not name:
        bad("could not find the PC adapter that reaches the ODU")
        return False
    script = (
        "$ErrorActionPreference='Stop'\r\n"
        "$n=%r\r\n"
        "Set-NetAdapterAdvancedProperty -Name $n -RegistryKeyword RegVlanid "
        "-RegistryValue %d\r\n"
        "Set-NetAdapterAdvancedProperty -Name $n -RegistryKeyword "
        "'*PriorityVlanTag' -RegistryValue %d\r\n"
        "Restart-NetAdapter -Name $n -Confirm:$false\r\n" % (name, vlan, priority))
    fd, path = tempfile.mkstemp(prefix="nokiaodu_vlan_", suffix=".ps1")
    os.close(fd)
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(script)
        warn("UAC will ask to restart the '%s' adapter - LAN drops ~15 s" % name)
        rc = subprocess.call([
            "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command",
            "Start-Process powershell -Verb RunAs -Wait -ArgumentList "
            "'-NoProfile','-ExecutionPolicy','Bypass','-File','%s'" % path])
        return rc == 0
    finally:
        try:
            os.remove(path)
        except OSError:
            pass


def _tagged_state(cfg: Cfg) -> bool:
    return pc_vlan_state(cfg).get("RegVlanid") == "1999"


def set_pc_tagged(cfg: Cfg) -> None:
    """Put the saved VLAN 1999 back, or set it directly when none is saved."""
    if _tagged_state(cfg):
        ok("the PC is already on VLAN 1999 (tagged)")
        return
    info("restoring the saved VLAN 1999 state via the NIC helper")
    rc = core_run(cfg, ["retag", "--yes", "--host", cfg.host])
    if rc == 0 and _tagged_state(cfg):
        ok("PC NIC is now VLAN 1999 tagged")
        return
    warn("helper did not restore the tag; setting 1999 directly (UAC)")
    if set_pc_vlan(cfg, 1999, 3):
        ok("PC NIC set to VLAN 1999 (priority 3)")
    else:
        bad("could not set VLAN 1999 - do it manually in the adapter properties")


def set_pc_untagged(cfg: Cfg) -> None:
    """Fast path is live: move the PC from 1999 tagged to VLAN 0."""
    if not _tagged_state(cfg):
        ok("the PC is already untagged (VLAN 0)")
        return
    warn("the ODU now accepts untagged frames; the PC must be VLAN 0 too")
    if confirm("switch this PC to VLAN 0 now? (NIC restarts, LAN drops ~15 s)",
               True, cfg):
        net_cmd(cfg, ["vlan", "clear", "--yes"])
        _PROBE_CACHE["data"] = None


def after_fastpath(cfg: Cfg, mode: str) -> None:
    if mode != "both":
        info("single-port mode keeps the other port stock; use VLAN 1999 on it")
        return
    if _tagged_state(cfg):
        print()
        warn("fast path is on: both ODU ports accept VLAN 0 (untagged)")
        warn("this PC is still tagged VLAN 1999, so it cannot use the new path")
        set_pc_untagged(cfg)
    else:
        ok("PC is already VLAN 0 - the untagged fast path should work now")


def fresh_odu_guide(cfg: Cfg) -> None:
    """Stock ODU: LAN ports are tagged-only until the fast path is applied."""
    banner()
    status_line(cfg)
    step_header("FRESH ODU", "VLAN 1999 -> VLAN 0",
                "stock switch = tagged door; fast path = untagged door")
    st = pc_vlan_state(cfg)
    iface = st.get("_iface") or "not detected"
    vlan = st.get("RegVlanid", "?")
    panel("door conditions", "read this before touching a fresh ODU", [
        two_col("1", "Stock ODU: both LAN ports tagged-only", "0x7AA=0x14", "amber"),
        two_col("2", "PC must be VLAN 1999 tagged to reach it", "Ethernet", "cyan"),
        two_col("3", "After fast path, both ports accept VLAN 0", "0x7AA=0x0", "green"),
        two_col("4", "Then the PC must be untagged (VLAN 0)", "recommended", "green"),
        "",
        two_col("i", "PC adapter", iface, "slate"),
        two_col("i", "PC VLAN now", vlan, "cyan"),
        two_col("i", "Order", "bootstrap -> root -> offload both -> untag", "dim"),
    ])
    if _tagged_state(cfg):
        ok("this PC is tagged VLAN 1999 - correct for a stock ODU")
        p = probe(cfg)
        if p["443"] or p["22"]:
            ok("the ODU answers on the tagged door - continue with step 2")
        else:
            warn("still no answer - wait for the reset/reboot to finish")
        if confirm("switch this PC back to VLAN 0 later after offload both?",
                   True, cfg):
            info("use step 6 -> option 3, then the tool will offer the untag")
        return

    panel("choose", "current PC VLAN is %s" % vlan, [
        two_col("1", "Set this PC to VLAN 1999 now", "UAC + ~15 s drop", "teal"),
        two_col("2", "I will use the WiFi/router path", "keep untagged", "blue"),
        two_col("0", "Back", "", "red"),
    ])
    ch = ask_raw("select")
    if ch == "1":
        set_pc_tagged(cfg)
        _PROBE_CACHE["data"] = None
        p = probe(cfg)
        if p["443"] or p["22"]:
            ok("ODU reachable on the tagged door - run step 2 next")
        else:
            info("no answer yet; if the ODU just reset, wait 2-5 minutes")
    elif ch == "2":
        info("keep the PC untagged and use the router/WiFi path to reach the ODU")
        info("after 'offload both', Ethernet can be switched to VLAN 0")
    else:
        info("cancelled")


def step6(cfg: Cfg) -> None:
    while True:
        p = probe(cfg)
        if not p["22"] and not p["2227"]:
            banner()
            status_line(cfg)
            step_header("STEP 6", "Network scripts (NokiaNet)",
                        "needs root SSH - run steps 1-4 first")
            panel("not reachable", "network module", [
                two_col("!", "The ODU does not answer on :22 or :2227", "", "red"),
                two_col("i", "PC VLAN now",
                        pc_vlan_state(cfg).get("RegVlanid", "?"), "cyan"),
                two_col("i", "A fresh / stock ODU needs VLAN 1999 tagged", "",
                        "amber"),
                two_col("f", "Open the fresh-ODU VLAN 1999 guide", "", "violet"),
                two_col("0", "Back", "", "red"),
            ])
            if ask_raw("Enter to go back, f for the VLAN guide").lower()[:1] == "f":
                fresh_odu_guide(cfg)
            return
        step_header("STEP 6", "Network scripts (NokiaNet)",
                    "health -> LAN ports -> persistence -> test/deploy")
        panel("options", "network commands",
              [
                  two_col("1", "Network snapshot", "offload + doors + radio", "cyan"),
                  two_col("2", "Doctor", "problems + exact fix", "green"),
                  group_row("LAN speed / ports"),
                  two_col("3", "Fast path: BOTH ports untagged",
                          "recommended", "teal"),
                  two_col("4", "Fast path: LAN1 only", "LAN2 stays stock", "teal"),
                  two_col("5", "Fast path: LAN2 only", "LAN1 stays stock", "teal"),
                  two_col("6", "Port / kernel state", "read-only", "cyan"),
                  two_col("7", "Revert offload", "stock switch state", "amber"),
                  two_col("8", "NIC offloads", "show / on / off / persist", "blue"),
                  two_col("9", "VLAN 1999", "show / clear / restore", "violet"),
                  two_col("10", "Route to ODU", "show / fix", "cyan"),
                  group_row("persistence / modem"),
                  two_col("11", "Persistence",
                          "status / install / remove / offload", "blue"),
                  two_col("12", "Boot guard", "status / reset / off", "amber"),
                  two_col("13", "Web UI fix", "status / fix", "teal"),
                  two_col("14", "Cellular WAN", "status / sim / retry / log", "green"),
                  group_row("test / deploy"),
                  two_col("15", "Bench throughput", "pc / odu / both", "violet"),
                  two_col("16", "Load pump module", "kernel-checked", "teal"),
                  two_col("17", "Full deploy", "scripts + ko + apply", "green"),
                  two_col("18", "Stable mode (no pump)", "stops reset loops", "red"),
                  two_col("0", "Back", "main menu", "red"),
              ])
        ch = ask_raw("select")
        if ch in ("", "0", "b", "back", "q"):
            return
        if ch == "1":
            net_cmd(cfg, ["net"])
        elif ch == "2":
            net_cmd(cfg, ["doctor"])
        elif ch == "3":
            apply_ports(cfg, "both", "BOTH LAN ports untagged")
        elif ch == "4":
            apply_ports(cfg, "lan1", "ONLY LAN1 untagged (LAN2 stays stock)")
        elif ch == "5":
            apply_ports(cfg, "lan2", "ONLY LAN2 untagged (LAN1 stays stock)")
        elif ch == "6":
            net_cmd(cfg, ["offload", "show"])
        elif ch == "7":
            if confirm("revert to the stock switch state?", False, cfg,
                       forceable=False):
                core_run(cfg, ["revert", "--yes", "--host", cfg.host])
        elif ch == "8":
            a = ask_sub(cfg, "NIC action", ["show", "on", "off", "persist"], "show")
            if a:
                net_cmd(cfg, ["nic", a])
        elif ch == "9":
            a = ask_sub(cfg, "VLAN action", ["show", "clear", "restore"], "show")
            if a:
                net_cmd(cfg, ["vlan", a])
        elif ch == "10":
            a = ask_sub(cfg, "Route action", ["show", "fix"], "show")
            if a:
                net_cmd(cfg, ["route", a])
        elif ch == "11":
            a = ask_sub(cfg, "Persist action",
                        ["status", "install", "remove", "offload"], "status")
            if a:
                net_cmd(cfg, ["persist", a])
        elif ch == "12":
            a = ask_sub(cfg, "Guard action", ["status", "reset", "off"], "status")
            if a:
                net_cmd(cfg, ["guard", a])
        elif ch == "13":
            a = ask_sub(cfg, "Web action", ["status", "fix"], "status")
            if a:
                net_cmd(cfg, ["web", a])
        elif ch == "14":
            a = ask_sub(cfg, "WAN action", ["status", "sim", "retry", "log"], "status")
            if a:
                net_cmd(cfg, ["wan", a])
        elif ch == "15":
            a = ask_sub(cfg, "Bench target", ["pc", "odu", "both"], "both")
            if a:
                net_cmd(cfg, ["bench", a])
        elif ch == "16":
            if confirm("load the aod_dbpump.ko module (kernel-checked)?", True, cfg):
                core_run(cfg, ["load", "--host", cfg.host])
        elif ch == "17":
            if confirm("deploy scripts + pump module and apply the offload?",
                       True, cfg):
                core_run(cfg, ["full", "--host", cfg.host])
        elif ch == "18":
            stable_mode(cfg)
        else:
            bad("no such option: " + ch)
            continue
        pause(cfg)


# ---------------------------------------------------------------------------
# step 7 - other tools
# ---------------------------------------------------------------------------
def run_shell(cfg: Cfg) -> None:
    cmd = ask("shell command to run on the ODU", "uname -a")
    if cmd:
        core_run(cfg, ["--host", cfg.host, "exec", cmd])


def factory_reset(cfg: Cfg) -> None:
    print()
    bad("FACTORY RESET wipes the device configuration and persistent data.")
    info("It needs the web UI password and reboots the ODU.")
    if not confirm("continue to factory reset?", False, cfg, forceable=False):
        return
    ensure_web_pass(cfg, required=True)
    core_run(cfg, ["factory-reset", "--host", cfg.host])


def step7(cfg: Cfg) -> None:
    while True:
        step_header("STEP 7", "Other tools",
                    "read-only checks, modem, firmware and a remote shell")
        panel("options", "built-in tools",
              [
                  two_col("1", "Device status", "read-only health", "cyan"),
                  two_col("2", "Signal / modem state", "radio", "teal"),
                  two_col("3", "Radio / plan ceiling", "speed triage", "amber"),
                  two_col("4", "Speed test", "LAN + direct", "teal"),
                  two_col("5", "Boot log", "reset reasons", "blue"),
                  two_col("6", "MQTT / TR-369 state", "read-only", "magenta"),
                  two_col("7", "Port probe", "22 / 23 / 443 / 2227", "yellow"),
                  two_col("8", "Firmware state", "read-only", "cyan"),
                  two_col("9", "Switch firmware", "reboots (DANGER)", "red"),
                  two_col("10", "Run a shell command on the ODU", "exec", "violet"),
                  two_col("11", "Embedded root / web toolkit menu", "advanced", "blue"),
                  two_col("0", "Back", "main menu", "red"),
              ])
        ch = ask_raw("select")
        if ch in ("", "0", "b", "back", "q"):
            return
        if ch == "1":
            core_run(cfg, ["status", "--host", cfg.host])
        elif ch == "2":
            core_run(cfg, ["signal", "--host", cfg.host])
        elif ch == "3":
            core_run(cfg, ["radio", "--host", cfg.host])
        elif ch == "4":
            core_run(cfg, ["speed", "--host", cfg.host])
        elif ch == "5":
            core_run(cfg, ["bootlog", "--host", cfg.host])
        elif ch == "6":
            ensure_web_pass(cfg, required=False)
            core_run(cfg, ["mqtt", "--host", cfg.host])
        elif ch == "7":
            core_run(cfg, ["ports", "--host", cfg.host])
        elif ch == "8":
            core_run(cfg, ["fwstatus", "--host", cfg.host])
        elif ch == "9":
            print()
            bad("Switching firmware reboots the ODU onto the other slot.")
            if confirm("really switch firmware?", False, cfg, forceable=False):
                core_run(cfg, ["fwswitch", "--host", cfg.host])
        elif ch == "10":
            run_shell(cfg)
        elif ch == "11":
            core_run(cfg, tk_args(cfg, []))
        else:
            bad("no such option: " + ch)
            continue
        pause(cfg)


# ---------------------------------------------------------------------------
# guided flow + main menu
# ---------------------------------------------------------------------------
def guided_flow(cfg: Cfg) -> None:
    banner()
    status_line(cfg)
    step_header("GUIDED FLOW", "steps 1 → 5",
                "each step asks before it runs; skip anything you do not need")
    steps = [
        ("1  TR-369 / Oktopus (MQTT)", lambda: tr369_configure(cfg, False)),
        ("2  Inject SSH key (install / repair)", lambda: inject_key(cfg, "install")),
        ("3  Verify SSH access", lambda: run_tk(cfg, ["--check"])),
        ("4  Permanent root payload", lambda: run_tk(cfg, ["--install", "--yes"])),
        ("5  Superadmin web login (permanent)",
         lambda: superadmin_setup(cfg, persist=True)),
    ]
    for title, fn in steps:
        print()
        if confirm("run %s ?" % title, True, cfg):
            fn()
        else:
            info("skipped: " + title)
        pause(cfg)
    print()
    ok("guided flow finished")


# ---------------------------------------------------------------------------
# pre-fix switch snapshot - "back to stock" puts back what was there before
# ---------------------------------------------------------------------------
PREFIX_PATH = os.path.join(WORKDIR, "odu_prefix_regs.json")
# fallbacks only: the real values are read from /systemrw/offload/orig-regs
PREFIX_FALLBACK = {"7aa": "0x14", "2e": "0x4c80"}


def load_prefix_regs() -> dict:
    try:
        with open(PREFIX_PATH, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, dict) and data.get("7aa"):
            return data
    except (OSError, ValueError):
        pass
    return {}


def save_prefix_regs(regs: dict) -> None:
    try:
        with open(PREFIX_PATH, "w", encoding="utf-8") as fh:
            json.dump(regs, fh, indent=2)
            fh.write("\n")
    except OSError as exc:
        info("could not save %s: %s" % (PREFIX_PATH, exc))


def _hexnum(text: str) -> str:
    m = re.search(r"0x[0-9a-fA-F]+", text or "")
    return ("0x%x" % int(m.group(0), 16)) if m else ""


def capture_prefix_regs(cfg: Cfg) -> dict:
    """Copy the pre-fix 0x7AA / 0x2E values to the PC before they are lost.

    The root engine records them in /systemrw/offload/orig-regs the first time
    the fast path is applied. Purge deletes that folder, so the snapshot has to
    be taken while SSH is still up.
    """
    saved = load_prefix_regs()
    rc, out = ssh_run(cfg, (
        "cat /systemrw/offload/orig-regs 2>/dev/null; echo; "
        "/usr/sbin/switch reg r 1962 2>/dev/null | tail -1; "
        "/usr/sbin/switch reg r 46 2>/dev/null | tail -1"), timeout=30)
    lines = [l.strip() for l in (out or "").splitlines() if l.strip()]
    regs = dict(PREFIX_FALLBACK)
    regs["source"] = "fallback"
    if rc == 0 and lines:
        first = lines[0].split()
        if len(first) >= 2 and first[0].lower().startswith("0x"):
            regs = {"7aa": "0x%x" % int(first[0], 16),
                    "2e": "0x%x" % int(first[1], 16), "source": "orig-regs"}
        else:
            vals = [v for v in (_hexnum(l) for l in lines) if v]
            if len(vals) >= 2:
                regs = {"7aa": vals[0], "2e": vals[1], "source": "live"}
    elif saved:
        regs = dict(saved)
    regs["captured"] = time.strftime("%Y-%m-%d %H:%M:%S")
    save_prefix_regs(regs)
    return regs


def restore_prefix_regs(cfg: Cfg, regs: dict) -> bool:
    """Write the saved pre-fix values back and verify the read-back."""
    want7 = int(regs.get("7aa", PREFIX_FALLBACK["7aa"]), 16)
    want2e = int(regs.get("2e", PREFIX_FALLBACK["2e"]), 16)
    if cfg.dry:
        print("  " + style("[dry-run] ", "amber", bold=True)
              + style("switch reg w 1962 %d ; switch reg w 46 %d"
                      % (want7, want2e), "slate"))
        return True
    rc, out = ssh_run(cfg, (
        "/usr/sbin/switch reg w 1962 %d >/dev/null 2>&1; "
        "/usr/sbin/switch reg w 46 %d >/dev/null 2>&1; sleep 1; "
        "/usr/sbin/switch reg r 1962 2>/dev/null | tail -1; "
        "/usr/sbin/switch reg r 46 2>/dev/null | tail -1"
        % (want7, want2e)), timeout=40)
    got = [v for v in (_hexnum(l) for l in (out or "").splitlines()) if v]
    if rc == 0 and len(got) >= 2:
        if int(got[0], 16) == want7 and int(got[1], 16) == want2e:
            ok("switch restored to the pre-fix state: 0x7AA=%s  0x2E=%s"
               % (got[0], got[1]))
            return True
        warn("read-back is 0x7AA=%s 0x2E=%s (wanted 0x%x 0x%x)"
             % (got[0], got[1], want7, want2e))
        return False
    warn("could not write the switch registers over SSH")
    return False


def stock_reset(cfg: Cfg) -> None:
    """One-go wipe: pre-fix switch values, purge, then a deep factory reset."""
    step_header("RESET", "Convert the ODU back to stock",
                "pre-fix switch values -> purge -> deep factory reset")
    regs = capture_prefix_regs(cfg)
    panel("this is irreversible", "type STOCK to continue", [
        two_col("1", "switch back to its pre-fix values",
                "0x7AA=%s   0x2E=%s" % (regs["7aa"], regs["2e"]), "amber"),
        two_col("2", "purge every toolkit change",
                "files, hooks, keys, logins", "red"),
        two_col("3", "put this PC back on VLAN 1999", "the stock tagged door", "cyan"),
        two_col("4", "deep factory reset + reboot", "erases the configuration", "red"),
        "",
        two_col("i", "snapshot source", regs.get("source", "?"), "dim"),
        two_col("i", "snapshot file", PREFIX_PATH, "dim"),
        two_col("i", "a backup stays here", "odu_full_backup_*.tar.gz", "amber"),
    ])
    if cfg.dry:
        for line in ("switch reg w 1962 %d" % int(regs["7aa"], 16),
                     "switch reg w 46 %d" % int(regs["2e"], 16),
                     "purge --yes",
                     "PC NIC -> VLAN 1999 (tagged)",
                     "factory-reset --yes"):
            print("  " + style("[dry-run] ", "amber", bold=True)
                  + style(line, "slate"))
        return
    ensure_web_pass(cfg, required=True)
    try:
        ans = input("  " + style("Type STOCK to wipe the device: ", "red",
                                 bold=True)).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return
    if ans.lower() != "stock":
        info("cancelled")
        return

    print()
    info("stage 1/4: restoring the switch values from before the fix")
    if not restore_prefix_regs(cfg, regs):
        warn("continuing; purge still tries to revert the switch state")

    print()
    info("stage 2/4: removing every persistent toolkit change (purge)")
    rc = core_run(cfg, ["purge", "--yes", "--host", cfg.host])
    _PROBE_CACHE["data"] = None
    if rc != 0:
        warn("purge finished with errors - review the output above")
        if not confirm("continue to the deep factory reset anyway?", False, cfg,
                       forceable=False):
            info("stopped after purge")
            return

    print()
    info("stage 3/4: this PC goes back to VLAN 1999 (stock tagged door)")
    set_pc_tagged(cfg)
    _PROBE_CACHE["data"] = None
    for _ in range(12):
        if port_up(cfg.host, 443):
            break
        time.sleep(3)

    print()
    bad("stage 4/4: DEEP factory reset reboots the ODU and erases its config.")
    info("the web UI must be reachable (tagged door or router/WiFi path).")
    if not confirm("run the deep factory reset now?", False, cfg,
                   forceable=False):
        info("stopped after purge; run: factory-reset when ready")
        return
    core_run(cfg, ["factory-reset", "--host", cfg.host, "--yes"])
    info("after the reboot it is a fresh ODU: PC on VLAN 1999, stock login")
    info("start again at step 2; after the fast path the tool offers VLAN 0")


def help_panel() -> None:
    banner()
    panel("HELP / ABOUT", "NokiaODU " + VERSION, [
        two_col("1-7", "the guided flow, in order", "", "brand"),
        two_col("8", "restore the ODU to stock", "pre-fix regs + reset", "red"),
        two_col("A", "set the ODU IP / hostname", "saved to nokiaodu.json", "cyan"),
        two_col("F", "fresh ODU door", "VLAN 1999 -> VLAN 0", "violet"),
        two_col("S", "device snapshot (NokiaNet net)", "", "cyan"),
        two_col("G", "run steps 1-5 as a wizard", "", "green"),
        two_col("H", "this help", "", "magenta"),
        "",
        style("Steps 1-5", "blue", bold=True) + "  run the built-in root module",
        style("Steps 6-7", "teal", bold=True) + "  run the built-in network module",
        "",
        style("Kernel-aware fast path", "teal", bold=True),
        "  step 6 reads uname -r and the module vermagic before touching the switch.",
        "  matching kernel -> pump + switch/bridge; mismatch -> register/bridge only.",
        "  the pump is the only kernel-dependent part; the 0x7AA/0x2E fix is not.",
        "",
        style("Unstable / rebooting ODU", "red", bold=True),
        "  hard resets with no rmnet_data0 usually mean the pump module on this unit.",
        "  mv /systemrw/offload/aod_dbpump.ko to .disabled, rmmod aod_dbpump:",
        "  switch + bridge stay fixed and the boot watcher stops re-loading it.",
        "",
        style("Port modes (0x7AA)", "teal", bold=True),
        "  BOTH = 0x0   LAN1 only = 0x10   LAN2 only = 0x04   stock = 0x14",
        "  single-port mode is runtime-only; boot persistence restores BOTH.",
        "",
        style("Examples", "amber", bold=True),
        "  python NokiaODU.py",
        "  python NokiaODU.py 6",
        "  python NokiaODU.py --host 192.168.0.1 --web-pass '...' 2",
        "  python NokiaODU.py --dry-run 1     # show the command, do not run",
        "  python NokiaODU.py doctor          # passthrough to NokiaNet",
        "",
        style("Safety", "red", bold=True),
        "  no firmware flash, no mtd2/mtd33, never sets the WAN 'VLAN id'.",
        "  purge / factory-reset / fwswitch always ask; reset needs STOCK.",
        "  config: " + CONFIG_PATH,
        "",
        style("Disclaimer", "red", bold=True),
        "  ISP-owned / rented ODU: modifying it may breach your service",
        "  agreement, warranty, or local law. You are solely liable for any",
        "  damage, service disruption, account action, or legal consequence.",
        "  Use only on hardware you own or are explicitly authorized to modify.",
        "  No warranty. Use at your own risk.",
        "",
        style("Credits", "green", bold=True),
        "  Sanchit Sood",
        "  GitHub:  Soodsanchit1 (https://github.com/Soodsanchit1)",
        "  Discord: bossbaby0107",
    ])


def main_menu(cfg: Cfg) -> None:
    while True:
        banner()
        status_line(cfg)
        panel("MAIN FLOW", "1 → 7  ·  NokiaODU then NokiaNet",
              [
                  two_col("1", "Configure TR-369 / Oktopus (MQTT)", "web UI", "green"),
                  two_col("2", "Inject SSH key", "bootstrap / install", "yellow"),
                  two_col("3", "SSH access", "verify / rescue", "cyan"),
                  two_col("4", "Permanent root", "install / recover", "blue"),
                  two_col("5", "Superadmin web login", "WebAccount", "magenta"),
                  two_col("6", "Network scripts (NokiaNet)", "fast path / VLAN", "teal"),
                  two_col("7", "Other tools", "status / modem / fw", "slate"),
                  style(("-" if ASCII else "─") * INNER, "dim"),
                  two_col("8", "Restore ODU to stock", "pre-fix regs + reset", "red"),
                  two_col("A", "Set ODU IP / host", cfg.host, "cyan"),
                  two_col("F", "Fresh ODU door", "VLAN 1999 -> VLAN 0", "violet"),
                  two_col("S", "Device snapshot", "NokiaNet net", "cyan"),
                  two_col("G", "Guided full flow (1 → 5)", "wizard", "green"),
                  two_col("H", "Help / about", "", "magenta"),
                  two_col("Q", "Quit", "", "red"),
              ])
        ch = ask_raw("select")
        if not ch:
            continue
        if ch in ("q", "0", "quit", "exit"):
            print("  " + style("bye.", "dim"))
            return
        if ch == "1":
            step1(cfg)
        elif ch == "2":
            step2(cfg)
        elif ch == "3":
            step3(cfg)
        elif ch == "4":
            step4(cfg)
        elif ch == "5":
            step5(cfg)
        elif ch == "6":
            step6(cfg)
        elif ch == "7":
            step7(cfg)
        elif ch == "8":
            stock_reset(cfg)
            pause(cfg)
        elif ch in ("a", "host", "ip"):
            set_host(cfg)
            pause(cfg)
        elif ch in ("f", "fresh", "vlan", "vlan1999"):
            fresh_odu_guide(cfg)
            pause(cfg)
        elif ch in ("s", "snapshot"):
            net_cmd(cfg, ["net"])
            pause(cfg)
        elif ch in ("g", "guided"):
            guided_flow(cfg)
        elif ch in ("h", "help", "?"):
            help_panel()
            pause(cfg)
        else:
            bad("no such option: " + ch)


# ---------------------------------------------------------------------------
# passthrough + entry point
# ---------------------------------------------------------------------------
def passthrough(cfg: Cfg, target: str, rest: list[str]) -> int:
    if target in NET_CMDS:
        return net_cmd(cfg, [target] + rest)
    if target in CORE_CMDS:
        if target in ("tk", "toolkit-cli"):
            return core_run(cfg, tk_args(cfg, rest))
        if target == "exec":
            return core_run(cfg, ["--host", cfg.host, "exec"] + rest)
        return core_run(cfg, [target, "--host", cfg.host] + rest)
    bad("unknown command: " + target)
    info("try one of: " + ", ".join(sorted(NET_CMDS | CORE_CMDS)))
    return 2


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="NokiaODU.py",
        description="Colourful guided flow for the Nokia AOD311NK "
                    "(single file).",
        epilog="With no target it opens the menu. A target like 1-7 opens that "
               "step; a NokiaODU/NokiaNet command is forwarded unchanged.",
    )
    ap.add_argument("--host", default=None, help="ODU address (default: saved or 192.168.0.1)")
    ap.add_argument("--key", default=None, help="SSH private key (default: oduroot_key)")
    ap.add_argument("--set-host", metavar="IP", default=None,
                    help="save the ODU address and exit")
    ap.add_argument("--port", type=int, default=0,
                    help="SSH port (0 = try 22 then 2227)")
    ap.add_argument("--web-pass", default=None, help="ODU web UI password")
    ap.add_argument("--broker", default=None, help="TR-369 MQTT broker host")
    ap.add_argument("--endpoint", default=None, help="USP endpoint id")
    ap.add_argument("--mqtt-user", default=None, help="MQTT username")
    ap.add_argument("--mqtt-password", default=None, help="MQTT password")
    ap.add_argument("--transport", default="TCP/IP", choices=["TCP/IP", "TLS"])
    ap.add_argument("--yes", "-y", action="store_true",
                    help="skip normal confirmations")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the underlying command, do not run it")
    ap.add_argument("--ascii", action="store_true", help="ASCII borders only")
    ap.add_argument("--no-color", action="store_true", help="disable colour")
    ap.add_argument("--no-elevate", action="store_true",
                    help="do not relaunch as administrator")
    ap.add_argument("--color", choices=["auto", "always", "never"], default="auto")
    ap.add_argument("--version", action="version", version="NokiaODU " + VERSION)
    ap.add_argument("target", nargs="?", default=None,
                    help="step (1-7), menu, or a NokiaODU/NokiaNet command")
    ap.add_argument("rest", nargs=argparse.REMAINDER,
                    help="arguments forwarded to the underlying command")
    return ap


def run_embedded(name: str, args: list[str]) -> int:
    """Execute one of the embedded companion scripts (frozen exe path)."""
    prepare_scripts()
    name = os.path.basename(name)
    if name in ("core.py", "core"):
        path = ORIG
    elif name in ("net.py", "NokiaNet"):
        path = NETMOD
    else:
        bad("unknown embedded script: " + name)
        return 2
    if not os.path.isfile(path):
        bad("embedded script missing: " + path)
        return 2
    if getattr(sys, "frozen", False):
        # Companions (NokiaNet -> NokiaODU) must be able to re-enter this exe.
        os.environ.setdefault("NOKIAODU_RUNNER", sys.executable)
        os.environ.setdefault("NOKIAODU_SCRIPTS", os.path.dirname(ORIG))
    sys.argv = [path] + list(args)
    import runpy

    try:
        runpy.run_path(path, run_name="__main__")
    except SystemExit as exc:
        code = exc.code
        if isinstance(code, int):
            return code
        return 0 if code is None else 1
    return 0


# ---------------------------------------------------------------------------
# administrator relaunch - NIC / VLAN changes then need no second UAC prompt
# ---------------------------------------------------------------------------
def is_admin() -> bool:
    if os.name != "nt":
        return True
    try:
        import ctypes
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return True


def ensure_admin(argv: list[str]) -> None:
    """Relaunch this tool elevated (one UAC prompt) when it is not admin."""
    if os.name != "nt" or os.environ.get("NOKIAODU_ELEVATED") == "1":
        return
    if is_admin():
        return
    try:
        import ctypes
    except Exception:
        return
    if FROZEN:
        exe, base = sys.executable, [sys.executable]
    else:
        exe, base = sys.executable, [sys.executable, os.path.abspath(__file__)]
    params = subprocess.list2cmdline(base + list(argv))
    os.environ["NOKIAODU_ELEVATED"] = "1"
    print("  " + style("asking Windows for administrator rights "
                       "(one UAC prompt) ...", "amber"))
    try:
        rc = int(ctypes.windll.shell32.ShellExecuteW(
            None, "runas", exe, params, WORKDIR, 1))
    except Exception as exc:  # noqa: BLE001
        info("could not self-elevate: %s" % exc)
        return
    if rc > 32:
        raise SystemExit(0)
    print("  " + style("elevation refused - continuing without admin", "amber"))


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv[:1] == ["--run-script"] and len(argv) >= 2:
        return run_embedded(argv[1], argv[2:])
    a = build_parser().parse_args(argv)
    color = "never" if a.no_color else a.color
    init_console(color, a.ascii)
    wants_pc = a.target is None or a.target.lower() in (
        "menu", "ui", "1", "2", "3", "4", "5", "6", "7", "8", "stock",
        "reset", "wipe", "a", "host", "set-host", "ip", "g", "guided",
        "f", "fresh", "vlan", "nic", "route", "untag", "retag")
    if not getattr(a, "no_elevate", False) and wants_pc:
        ensure_admin(argv)
    saved = load_config()
    key = a.key or saved.get("key") or DEFAULT_KEY
    if not os.path.isfile(key) and os.path.isfile(DEFAULT_KEY):
        key = DEFAULT_KEY
    cfg = Cfg(host=a.host or saved.get("host") or DEFAULT_HOST,
              key=key,
              web_pass=a.web_pass or "", port=a.port,
              broker=a.broker, endpoint=a.endpoint,
              mqtt_user=a.mqtt_user, mqtt_pass=a.mqtt_password,
              transport=a.transport, yes=a.yes, dry=a.dry_run,
              color=color, ascii_mode=a.ascii)

    if a.set_host:
        new = clean_host(a.set_host)
        if not new or not re.match(r"^[A-Za-z0-9_.:-]+$", new):
            bad("invalid address: " + a.set_host)
            return 2
        cfg.host = new
        save_config(cfg)
        ok("ODU address saved: " + cfg.host)
        info("config: " + CONFIG_PATH)
        return 0

    if not a.target:
        try:
            main_menu(cfg)
        except KeyboardInterrupt:
            print()
        return 0

    t = a.target.lower()
    if t in ("menu", "ui"):
        try:
            main_menu(cfg)
        except KeyboardInterrupt:
            print()
        return 0
    if t in ("1", "2", "3", "4", "5", "6", "7"):
        step = {"1": step1, "2": step2, "3": step3, "4": step4,
                "5": step5, "6": step6, "7": step7}[t]
        banner()
        status_line(cfg)
        try:
            step(cfg)
        except KeyboardInterrupt:
            print()
        return 0
    if t in ("s", "snapshot"):
        return net_cmd(cfg, ["net"])
    if t in ("8", "stock", "reset", "wipe"):
        banner()
        status_line(cfg)
        try:
            stock_reset(cfg)
        except KeyboardInterrupt:
            print()
        return 0
    if t in ("a", "host", "set-host", "ip"):
        banner()
        status_line(cfg)
        try:
            set_host(cfg)
        except KeyboardInterrupt:
            print()
        return 0
    if t in ("f", "fresh", "vlan1999"):
        banner()
        status_line(cfg)
        try:
            fresh_odu_guide(cfg)
        except KeyboardInterrupt:
            print()
        return 0
    if t in ("g", "guided"):
        guided_flow(cfg)
        return 0
    if t in ("h", "help", "?"):
        help_panel()
        return 0
    return passthrough(cfg, a.target, a.rest)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print()
        sys.exit(130)
