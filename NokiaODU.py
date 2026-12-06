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

Credits: Sanchit Sood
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
        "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"
        "OvWvwyK2ubspvxzub/UODyqDu/Pi88luKX+yU+zX9re82+tpi79ptb7s3z3X8muto3U5ehH+Pn508nt+7aC8Wbs5HvI4uTX3"
        "ptg9vdbgaHcI5701uZvyXEPvmjd57e8de3DX//xYO7cf6wefH2+ft0a3109+fb07rj93lCPG4f7dY90r5uHd8G5/b8253prE"
        "jN+t9c4+Nq6fHmu9ul2H/msXOQXTJ92t5m2//HKzXl6rrdvaGqNrO9op9mpq7YetRm/Pd64rbYDhx1orcgZ+7aVkjntT2azv"
        "X9IZOPudJ/Ns5JzFHftq7pfsV3EXdP8Ow+tS49bXK+16/6xVy9+2jm/Ka4cHn9dqu62n8td2s967empcX7009ra6jd7VpLFT"
        "HNbWP3dr13vTw512Hn76MPZX53qzV3vuaHOXo19u1fevnmG/OzfrVy+wDuBtzuQc9Hv/sbK/9VjvQd/705b85nC/Oznczw1v"
        "1z8/1vNXX2EPOvVne3D81Z4cfS1Nj3ft6fFOx9wzwB9q7YBHTnoAH/mpHBPOeM+r7V9+PD63tw4Jx9Rbjf1297DUPTs7L15e"
        "7xQ7tfzW820P9nyn2L29Lg8OD4rdeq/7eIfwtn/Vu7258gH2pl/OjD2HOW/26y9y9BAc3zA+O+lUHmEPvTuA08ODxrNzU+nW"
        "nwkHAsx8Ht9dnxnrqeHZ720BzJZH9Zfw3TBw48dKaO13O9iu/HJ3c9xq5Nuwhkt1Rxv5vZfD0ubVBTBMNfge9u0F1nAAlAlw"
        "9NUL7PmwflCB89nYOrvcKh2/lJ4uOn7r/KpYPNyr3B5dlx9rN0X/7obaQL94fnJ0cY4HV+M67Fn9K8JTqwXjeIcH5XXYT7gL"
        "LcABdzCnXPsu3/16enE5Ke9sIE6B7z53765zU4C3McHH9SbA/17nsLR3fnFzC9/bzw3oD2hDu3Z9uXWL8JWveHJ0Gtcudu7g"
        "ntR6lZfTM7t4nN97vNvb6tz2i7najf3xEOnPemXjBvq9Ozj0D3VatlNsAy5o0X3PX01gH9u4d3wfus9wRsCbll7kuDTerhx9"
        "0DJwp2d3a7Dftd7W2uE+4oHGJP77Gd+tX63V890O4Nudy9xx6/r5ynd3pvhuCKKHWpc69/j1tT5fP20c7m8+4toOD+7acBZw"
        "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"
        "gVV8mf3jh9dn8FCljy9Zvpq4CdlSJO/MtYlR/LzW8ReOL97LeFwOXfk7dkx/pJdn4HnFdb5ZKF1b8ezsi8aGvO8D5P4b6zXq"
        "Geu1HC9dEo+bnFSem3pGst28v/zB68DTltDBlV8V63cIP3WOOPqpqxgxYu7hETkX2kdJeFn+tF3RFvKEDiqOGx9pb7qv7zyu"
        "kHRCxJE5R9bkVW51Xjj0/4x5s/t81nlvNbLnYft+qVxY2NXPX8w75uFn1Ij5L+GzyLV8rLiO8VPFbAmna6FwZPK3dD+G1ylZ"
        "UIcO/Zc/veNw7L5YS7quw47GfZ1bkJK9iTMq4FvFb+6L7PEb2wXHybP6rfwPgKP/duXcy/sFL8VvxMy5j7nKtYCNvW6c2ddH"
        "8/zQuXAX6Lurg8rFCMPhNAjDcWjbYlL3/OJ34Hi94ne8CL8hu8x+V/rZJYZPj8fJehbPo8jBoN9pPOfx0Lg95OekZF9+Mg9Y"
        "mJgoveOhJhi5gqSz1M/mHvxK2l/JbTyV/rrNcUj0wLkLN5JzZ85rg0+OY0TqXkxj2vy8t99w/Shob1CMS+U7Mh8MGkOOFyl4"
        "zr8j/Zf9HfRuWSPGeOf1LHwTZn3dEHzz+w1zB84E4olOfcW2woR4q6qtUPHnki5IJtxXbOt6yLErfBtsh5IdQjzU2DLIySQ+"
        "tgQ9/vCHFWuq3tf7n2Ru3HCOxmem8jBBD2p8zn/8bMgRnw/Bx3isEdmJZCvcSj6v7i0PkaGJ8qwBzGWyZfptKLumeEfH1hC3"
        "KHRujgMjx1jLQ+Qc5pHOPy3oZMU4MHN/5zWZF2uacU410che5y4W9FO09UQ09/WzrVf4uO6kh/yjjQ3Jq+eijZvi4cvvMgbN"
        "eAVtXhEX+s/4U93nDzpXa4Qc3x+0yLydc5MOJc2zfCCehZzeEr7MKdVrXbxX5AsV10VubVrFI1+r54yLuBxn5Rp56/8ceynf"
        "/8c8NO7UHkWeun5P5a52f94D3iEf5rxfdryP2GcIX+mkwCvTiHpe1kmp+JryMYFGCX9sS9J7ima1X/9ftMBrXqWbjpnvD1r7"
        "Lw1U9Lq/6aZs4weNFXlHyD9dNYa6Tornl7E913H2Sl8oc2iAD/P7UH9/431k4jLbYl8h/l/4hdk+cBm32KvIa/2OVZ5LVqkJ"
        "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"
        "dUpdU8j6U/1T89TTarGBrEIuPM5cq1yX5x6QfQIfLe1r+u2ausAG4QH2xxfr64eayqMJ+b4+pwywpPez3AfsJKvU1iBvxPge"
        "NoV/nHWLMrdwWdzTtSHFvlqybFG/Va3fBLVoNE/vXmnvwb4P3Zc5F2jhHbVeluE8OVMrOH9uqPvleVbI71K18dsG6WfFubcF"
        "nVSuEXNefqK2n3BSf3Ned+wLVTmdRX24OQdan12AHNViP6RxowVaKv20BRzHl1RenKnJxrlZ7pb9m/Dv4kxC+I51/qg+P9Av"
        "cIPcB9KLhzjDvLDnUGvaLPJQUWOrnhv5Xujhpb+LxrIsah07k2uEtUQuLmQhrQfbomTrxgeyMRZlvKvMv4UurfxVLI9Qs69k"
        "4+da5yKVeRfQk/SZNWQHqP2odZqO2YfA50PlHE3Kup/F9lyhJfWMzy7EeS+o9SNbBnmP881XNM/FisbLdbcmxww5SvClkn7+"
        "4xwv9gPU1FmMS+V30+ev6HwS7T8Zck4L564Jc65hcdZbVrmHM3i/dU3GpfTboAYIdUSE7/mwOCPqvC583UfkpaG2j2X0izr/"
        "BjZpcR5h5Xy/BOdHo++h8bPEfNYO74/Cx30oz3BjP29d66Js4y85D5l9BOr+HrWYDtmAkJ80VmcSwFaYpYEIncn7jGwIPqOA"
        "7w/Hs1DKUFR8WkXNUQfngQuuxS/nrmryub9ZxGetVGv1Vcx5mMNfps+/wHls3A7id7p2Vvu0iCcX51GxLw1nRZJeyTnxXOOI"
        "M/7ouqyHhZ9Bx5Y5//rHOQGu9pvrvxt3A//eQ/tXkXtEe03Zhzq/XfmH+Nw3yTY868cdWSNdY881GJ0yv07ZF8UZRJOTrqnn"
        "GkHus6hRK58VeU3mvFBtWzegx8Hnq+oj+JwE5WdlfIAnIT6Fc6eMf55kK/tdkNut82UKn95GX6t6O+xdTQ9kww4fm1x+0T7d"
        "x0+x4cX6OZ//UZwjZM6/moO2l8gP/yznfgZ9Qkf6pr3a5JrwhcpbRM2cPlONzxyiMSDv8KZtE+UncTjfscjvVGeO6bxH6NvF"
        "mV76HLNndZaasWEbrHPxeabgdao2Ua/jnmMOrskPM/XwXMvPOYOcfwjb5lPXsJ21vxu1Xg2WuR2SK8wTWO4+lhU+DztpXZ6B"
        "8hw/LZWcVr8fKxfnZm5h0/3nne2n4Ly85aNaW8mx0noZfybdCjy5+aZrQMDzyriM4osVeLyDM+N0HSdquidVO/m8VLUVnMOh"
        "zot1yrMGgLeG0+CzEMFzle+5Ih8IvnKWV3HOIMFgDmxn0ztbto3rJje9uC50B61bcS4r1+5EfLaEMOc0at7JOXIx6q8yfXYq"
        "x0uNz0rJ4iJm4maVOt7PDOc78tmU4evNnPfFfkWniGHmK9gLT/Kdz3RU15XzEZCXC51F5SuomEfpryP++gH7jfGvddXoUPo3"
        "Y/dWXyp//bv+TXNT+Q4Vf+p39Tya8pw3tsE4R1Kf7YVzMO5lLXBLne124PMxy5oYnCFIc9nosxiWHLcY3lS9SKB+61rvGHKp"
        "QbxUn5+G81BUbnS2j0PjjzhzzZ/iS+9l7oHKn+czHdQcbsJlOE3jZf6czt3ek/5a1OPo/Nic+afim+Dxw8K3pOoa5psiFsv+"
        "7tKOe1b3GognFr+HxdmUZ/bnu5MHzUfZiZoH89lYQpq8J/AzXFfOFCr4D3wd31zbdgy/hBpLo+R12H8ZYkfvKxWvhC1z5RqD"
        "hPdWQ79zVPfR9xB+g/LMF4fPKeU9RuuH+JnOrQ0x7oI/V8ZWPe9C1blXZVtx/uBGtcN8WuFM25lFXY7+SzT6iBKpfFbEb2HP"
        "LFBnMa8Tb/WgW2MvPSk8hXn1zAfTxpPkPGwDV1ybv8wr1BkrDeg76GOZanwSbx0IFde7Fb6zshaW+ieZs19hfYwtU1nbSg2e"
        "oZN/3ONzzOYkPwqew/EHZ69sLcW7ovIsnz2+gaPOdhwei31cqYPebVRMV+3vH9fG1wYeomxBsxfK+EnFr6d5SjW2ou81lM6r"
        "cnWK3hOc/4OzbMo8NFqLZXF2KMm5TWebKx/S8r2o36yebYXvrlDbDcVfi/qEn+9r+XZXdR3D8vw65Jk4Jk7HfiPmzap+HrWP"
        "8FU1hnyuOPvq7qiBhO9uqc+F5DqVJ5Y/6nc5Fs6T2Li3HdHaDmu1dj2yTUr//IrzS9hO33FNnM4TYb8A1+gUZ3WoOIk+o/dA"
        "etqx4jvaLtWZquyLXs1DfUZ0Gbei8dY5TuNm90oetb4PG2Jz4pwXfe4n+25xPgpi3uV5UQUfgS8YuiXy/NhOVH6eCeeolXUy"
        "r5+cy4DaChP/Mvv9e63O2sT6Gd5V2I4C/BO6KeqRtQ+d1lzVNOBMlFyeoqP4SSuiPC9F8Vejjxqdo5J78FhVdBEtT+sxn/3+"
        "qn1ElW98oG4AZx+ob0eJ9ULbGMTXinPBcZ4tfHjFHIp3cQ6TqnstfdQ/vsFG8ikMnr0gDJ1FLbPxXY/yuy8e2yTD2QDthLM0"
        "m4RB+D4N+Mz/yve9Aj53vqiJLb5zxedW6PZNlZbpp/K9HK59C+pD8OZ6OJqGTjgJX70J0SXzDuWLqA+5PreonTXf3PprbOa7"
        "O0W7pb/un+1DDxvOkgquXovvW/1z3mu3dVPfbAqeq/Muvrf1X5yWZzrpb9apbzORllCdj/4eV/LXGPVY9Frs7f+OE9/n+uc4"
        "aSz3H2f3zaJ/rzf6nUWP6lyq3936C6Y4d5v4R6xqgMCj/jtu/t5N6afl7940eI3NnHVd29/rrr+zFeo5R3/PT+feD/dxFR/q"
        "G1p50Z7RaYt21XM95tHfY9bf4Ip+rOuPb2jlf8F8bficwskZ+c+KLuIc8IbT/sD3j29uPQ3+njvzXOS8DB//mPfPb2uRZfC/"
        "vqlo5v7/8W3Ff35TsfjOmdDfCxJ/4aBYQ9hI2d88pRKTMnXyP/a8+KuNcoxVOmQ4M+Z/9ctzqNDAo6R5793M7Z9t8lz/2+aP"
        "70n+dx/8bKNCv5U2zNyzCj3+7OMHzYjiW1uoi8Q3lRxln6A/WoOHGqP2ZTSeUWeobUChvtOx2Oh8E5x7bdada8R/fKuJc29Q"
        "v1D9npR8Z98g6vcq33IhnfKLz7/hvvl7IKx/09+9cAek/zVhm3zx2KBnzJ9ZllfOaN39xTfqr+9vs/jxz/vt+P4/3q//j/dr"
        "f38vx3yd9n98N0d8b+6vF9RX939+U+uL7/3v79eoOumw1aCxfHEtvPtc5Di+FN+BqZzBXnwPBrjD+jm6HnxBugT0I72PCZZ+"
        "69hXUTPOtdqiOCPgxzdm1PdyaP4yyDw5D19n0/DsqPONylyjRS5V+3l5TvpP/l1+N2/wD97K85p1n/4hKzKuRegM7iPR/o1/"
        "1Demq99Uarf4ni8nle9e/3jXvJOLifRa5WtjvKWuX/G/AT7WLKRwZjk+j22JLn/juvoRVm44r37Rqc0fYv2tv4f997v8s4v2"
        "EnwwF++M+WusXf4Kqi+Df467k0uMgD/T7Uu/Bdixz+Mrz+YV/5xLjd8Vei7BP99R/yTqW97/ox3+5pPNH31tC2nLY/7316wq"
        "c+RvgE8KPPj/xEOr+k7wT1xJ/gacwuOAup++8zffOuoDcaZ3advH/J/w/A3cRdFHp/KxXMLjP3FtA1CvA72j+vP/gZui9xJH"
        "PE6X37VE233/Z/sOf8s2/j/H0PXVd3P/DzqtYn6H//V0v/b03/12E/7g7v/d7/+Pd7zquqsx0pv+qVtz/70Gqr3D/7nOVqS+"
        "Ifz3O2JiS89vzqQ/GNkyXre3tqH5cAI0dr8EPRsl1z/WPV5OJ4OWO2stMWjpSw/LKdUXoR0aeru9b/atHN+6jsbCTmdYXS9R"
        "71lyIEXe7MvZqT/KMYp0SHQ3ojZfrMfVGYlrZe6n/zzD+9cf96ifoZXnffUsH6I/jFPOElDS0MntvvUo+mr+gN0Je6z6a9X1"
        "OP12Xtlx0p7z/byJ9/v0fGrndrudXPuMixykTKSeP3s293Ft4p5Dc6RxFTAhzZtwkgNf8yo8Vt+5KXyoMX4R3yp9lUIm/2Ou"
        "NGb5A299Mxd5CkWQzrwbkY282vhdto/n+MDmYNQBa5C1GdbVygPTRoXm39o+jTtV+KS++23/OrAeCeb0TnMq27Ro3waMv20X"
        "9PCI8c6OaYHmOk7wziAELnlclr9Q/TKOsE6Zzetk1l2tlxVV1xNtHvGeoR0rCcU0Bl7PDtOXolHgtZfURIEbxot1pT7LdevL"
        "Kt7nhPfKfrdq/6AT9Nes4ovvU9/fxLS478p8cr3OTtHfwP9JJxjjYGdjjE/8u4yIsUhx/kNnw0kgGHftaIaxVfp6YvqqvDuy"
        "uF16NzX7Vk5/7NuXfgKa5LEcXVq7ovexTH+DvY7uTVnQPfVbwLWGokITzUS28y4G/Prjvrr3q5/Yuo/g6E4F1u+39It+Q+YH"
        "fjuo7HcpCWYiJl3Xl7uFv01/jJEI1qJ+LEevs1Xje20rVzD02+749o3+lXayjKx62g9Bn3ZAeOouBsCJHTmibQOuY+VO6FT2"
        "+5QIvpgz488+eEliC4KbQC+Y7poS31mUqYiyWndZwQ8+0ajfHYU0bn5/Zv3AYYK1mfnBf/owOi2P8cczTMi3s/Z24NB937ld"
        "oSJY/2MN2gWPlT/5j/NjH6v96xb3it5NW+p55798yhJV+g2Yz1mTCHRWrBGBnVLQJu33Pj/PbanmkW+xj4f8Ti3V9PvLqup1"
        "bafJgkloAaUkoxSylMvDUmIpKZiyFJMfD6WrjPmuT5oF/3CkWNpKG2ERqjUz0jkz/mUVvR9nCj5SfToLBo9t4jZ834pS9bHc"
        "A8Yyulm4+m+fp6bSO2u8bq7s+JYVsazP8L7s1OjPgdWkq59UaH7qiMT3jui732UFeJt0u9YGN9pfDNtNrLY4HgH7JwHs1BNb"
        "4f3BzzaPwz6JbmC9+0YvlL2u5Yrjs9ErxXQvtrknfZthKpi3z6SUWKQDmP56geWJdIM1eOWxTo9il3g9wAof2on9Ibq5tR2g"
        "sRBrLXupRcKy954TUCce8Dt5j17/WEMxTnwgavopTom0TATc75g++y1SYrq9Rh6bOeXCs0VyuUgCjVmJnUlB28hKroQn+cdm"
        "7bNrzQjOwTg13M33fJGcLmj3fGM4V2S0HscE+B0YzSoBfEzj7va2OWAD9GLfhZeI5GMLeEUTs4E4EPzFRr9j1W/NWhFcDji7"
        "hbfsR+KdabwTy+B8NhaH3LK+fO6X+xuWUiYm+F/cb4v7reVek8adQ5tr41vPYhaKM813H3mAhGkgh1eL1ro3b4Pn1BjuSfRS"
        "kZx3I3r+NgcrmL2LD4I7xs+GHkY+LVO3ZyIj+9Tg69nvE54/BoDX4z6IK8Gfkwp8Yj0I/gw4l/eF/ZL0Cc8fn4BTdDn7FJ+E"
        "pz/ps1nXMal8wn5viG7/YbgNtTFqMq23/K4tJn8ikXwfK+3ciWBkZ0Nj+B1V2hqgrRhtWfuTaeN3gjZ+xyK5BqPEtPGb2/gk"
        "/N+aL2jDrDszlrhNbW2eqK3+rGzLyommJw9q63vYM+PxhyL3pftKbaU2tSW3jBPpt5uEkxnG0ltC/badZHyiNexBMK/nDBuJ"
        "G/EQc5pW94/Ad0UYPm07YtAbPq4Gpx1/EIn8bI+I5ndMe/5B3PK2ldXoBYstA2ml7S7BRVusNTaZsPvJICW4xlAUtON/izvg"
        "xB/AVW0Z2RbtIcEvZlcDPxKDJsFn6FfDPxPLb1tHjFc4uE+Cpj0luHfAdYd4yR77w4HIPzoVuF+iQf2e/T+G5o0V2WpvCP7U"
        "JvjBp8XWrj9sEfwF8N20ycYIUVzbuqSA34E1Sztubwnujn7bXR7v1B91RX4ZA26QoN9JTzwT3GcAuDv3a7faB4Irem8Az91X"
        "HncgiFLyywnwao9PloSptvXV/GPW1zm1Pwn+tdLvwh8Rnk7s5tD9JqRKt60tK9QKzh207wTnwpgw/jq1vksxJnydElYcXdDH"
        "5ChegeeA4NvvjGeX8Cf8XrKH4tfCfOx1PiCF9eM3K3yYh5jcia5s65RDKM1X4A2diOjJ751nbGjB1LPLSOggIvgP9Nt3Ic+m"
        "lrgntnXxAd9g+G7Q7hP8E+Cd8Kxk0SCX4tIE3OrAcEOSfdRvdIJkZTiP5CDB2XvSETrPDJeSKSZLO241pvd2qt+5qPm2tWu9"
        "0iCnCj4muvJ7E/Bw78bwBzGk+Z5ngDsquKWoE9wBriMrVnDXNin1vTX67W8Z7iiGKc1TAq48u4/l30Y8EfzpCtfTpg/68Jrt"
        "N4LPHjWz/4/5sEXwKeCvbYbbEj3a1gfG215yv0TBW4L7BJymiwvRI+HJBZyiCyPfv4gubetzgHFncDvIvk10SXjGuLtdoNb+"
        "FCNan8sB8M05z7chngnP3ynGq2RO/9Q+EpwkrkObhenpW4xovid/TPP5reB+iZfErLu1a/6ifllnkaO4fSH40QP7bPOhePiI"
        "1vdsA96es8z5En8IT1n3F1jYCngad9tkSPRaU5LNw+0ccK9iRHg6J4DzFFyDdoBtJYPfFQu6tgI9j9P2DfTxaBk+91uMCV+n"
        "HfSn8QH0PHsVrdy2rtAW2sEaeBq32jWCawBkePtU/HXmE55OfsnnIjmk8X4z3GHtV62JFslGv9cObMPnuvmMFMDT2qf3Wi7c"
        "VH5Kss229hn7/yA/pBXYfwhumtqGLrxkRsr8eQ64XweGO8sxjfdYhTvZJc0HvV1a9tvLfV/6HyvA2y7zubOUiWN9DqF3tSHz"
        "pXuyOyLoPdm2wdM69xPpX66A280Z7i4t32mPUnja7A3G79e6pG/alp9ZJZ+37krvxOSbOfjGfs98riFZuT7NsN3mkOdi8kIG"
        "g2NtXy1o9WvMpZPbAxrLoNY1esIu8cluPf0CnNYp+yQTHCsFHHhf2bvs1khdCXpR0DV7JMsnXemfc8CrPTKNpCMc67SxSj1j"
        "YM8J7pB2DY0/+5OYcPfB/dpMKwfpEtwFMsT6xeMVA6c81ygQ7ZcT1s3Z89AD2ybpjU7uzAuWqX1RbctDd3aCajpk3duN4NPZ"
        "YNKW8m6uaoEU8wttlFK3BlGLxYp/5777K6nq8++/0Y8zqbHPWSYwnhIybHNpTdnH/M5r3SdyEtkSS6H502/hJ6MVdOxh6in9"
        "17bb4sB6uNYHJYkbpfdruswTO7HWuazIdyX7Br7sieNJGH40c8RMeL9Y/1frcUvspuV3rRKG0CzSSJj1mXkiSDwParPdYph7"
        "7pCxsxwqf/0E2+dW+qyMLAWJeSOYc4MBz8VPiKhlZ4S5T9mOSEL7DXMgbQT4uF0XGd/PPVf4szgxe8BzfTHbsmkY9/g68Wd7"
        "v7wuendJl5afjLvpNeE+nM/JiHHQ9zGfeYMI7LN6LWELA7fSfgUOnrmfZGEHCbUN8YCxtZxbzv11ne+gDVNRkrFtzWyrQvMK"
        "h96JmkxbJQ6na1pXb+KX++BI6LBCUeLdqxE5Ey2UMG9iKrxlUoHJ7ZO1sEuYni0HIns1vZewOzFLvG1OsH225e0T7X5rXYUN"
        "5FQcXiswBxGS5M3L/s65E1mbyhh7iYzEcVWB+RAmr5JosjK/j9whGyZtl7C5fBPpQRhdjezASHjjfFDKz8TtWqFfwvSFTEX2"
        "XoG5iWXirSsw5hS1xE2sqFuBHcgPcZhVYGtiLbyzX8J++m7TWscVmIjMzOO0AvMk4sR7rsB8IUghO21whouheWzDZG7HTcK1"
        "dQR+5K3pHNjkC7rOoQXCOcmRLa1JZBudGOqCSN9laWPuQSce7GfN+4kWB9YMMNr+GQXSFsevanQgYrua7LWJ7wWCYdn2fs7t"
        "uRViE8hTm2FT0NgG/a3YfTK7iEnuMQNy2Wlhk9hPrPkJMJ8KpkWqnXB8CB8RW/IzYN9ReRY3hHuYcuDriIURYcobZm3DZv8S"
        "s4fwX0LcavjgtzMS576wlk3b4H18pTkdztLo07MWeNwn+tR4/41xrVsGxsj3cRM8zqnA/gaPq/EGV7Qvk27T2iRlfzQPXxyD"
        "0pdCC5UmURP9aZ7aYXvydeCOmiXuZQu259vMcNr9syzbSNjWDPLIgl9at9Nl2/Y2oHV3eB2AGiu2AnH4Bn5WgvWInNiP952Q"
        "buXmvrLFejltmiPeGYhb3Sb+Q+OYtCu6TbsTkfnv4/4D99udOLLrNq5/qeuEuDuL/SvEd7uTpnYzEYX/ot05nYjAOuX19Ww/"
        "x5Xr/MN+blWua5cyEtqtwSfoipPnTnhsS4vFHNGOHKR41kJcRJz6BDv5Yv87j6XfEVEb43GT5oh9ljmL1DXjscPv2G1bxPOE"
        "lyhec1yHmj0kw4qMcwd+E4yTcdQT9zf7GXO3VjxXjxTRVuoWa9fukSBttXBtwyRr9+wuERWuV+q6O7BvHLk8Mnxv4Nu3GnxT"
        "L+q5H9imSotx5DBOekFsN4BDvQY9OPxW72ijs05cFU9+hL4crYCTJIGp9ZgTSgNpfAuPBV1HletIynFWuV5a8o/J5q3cX8Gv"
        "0pbNtjQ+j8caNEr3hpV7MfwcdG9dubeBH6UtB5+Ve+8kUZ5wrXjKI3Hk0FLXlf0uHltnO+xX4HauHC5xrdb8cerK4QHXam0f"
        "554c3irPPwZy5FaeX0ZyxPBXNkUfV5riZI/fA/jtxajovTPpNVXEtBkQbWK9d7w+2wDK8yd+fzC91JadXAzdqbhhLbrr2ph9"
        "s1YvRT+WiCcPmM2jkwtVzb3ZTIT1nEMZG/stwPs90JZtfBcBmaiIhfr+AIynmL8U8DBOJ/BbiqTX3hL9Y0zsdzyhnelI8DPv"
        "faKeDcA4RPaL9soV1xySE9lvyY5d7sPr3EbMN8tKZLyTAuHuFF4Ga8w0Z4cwhayhZJPfniwnHGMGLXccP3zh+2RxKP/rkk0p"
        "+QQUi8mWvRXwaYqJPek/81ioDdobBE8aQ0Wfp7vogCE0PiWZClflS5u8iyRr4/c3+2knGcnBDMoq3Xdwf8b4mGzpvseGh/aZ"
        "RklXWmFQ+lXdgUUwb1ZFxmnYVCQDQfKpW9pLEV5zrS1E1pwvnO8rC2Qpa2Qmsd9U+WQslrdD1j+V3ZhB3jo5/KiJstES0sum"
        "8G/LrpVUbBkL+plwA/QjtiP4KT+EPSUd9bAEXqRHck4c+V5ueyPIOtkMlNPBFtabaHBMkBW5QEpxPAwLPUp6DYxjtcWwu89K"
        "+bPNjrPeo0YxB1ICyVxKxbDwWUnvFbLSnsWFzjBNcjumZXkyMCdfkoD7A9mXzLFPeg4p4F5vHxc2z3SfkG45A0x7yk45k9V5"
        "IjUss9FfjWm9t4d8nXF/pxfAnhO7ZoX5U2Eb2R+JHInsAJjzFLjpfYhZ7m3Qn3xG+sb04tsta9F6KnQh+6MlZ+LgFvMq4++9"
        "hgh9L92X8/uEXrqslfO7pHIhDocSJ70XMRfetY35nd8A85U7J2t9qsDkMhZHqwLzKha+d+d+fvjrpt+JQ/rDoALbku/iuCnn"
        "15fQZZ8rY8yJ9Vvvdglz7dKP40vZX98SUeJJODdLmIHlN5sVqtOwA9KD02gkDGxbLIk/tCuwOW2EadIsYXx5FOm9AmOTsuGN"
        "9iXMTbipFfg/YD4M5rMBYLcH0EvfFau8FyLe5XkZYB8IpflnDkZeG/zOSMx9aZ1AA9brEnzp05Yr2lJ1joapPmu5i3jQF+B+"
        "My32QxqgtD5bgDM1Yl2GT+SO4F8wZud2YIeY73aFf2pj/7nZiR1iIiK7Orli3/zug19/XQlfds9BfETTt/R7NN7TAXA435u2"
        "d0+cyX7b+wRnkVkOFmDisNYBezYd0DP5tQR9bgPrAzrIboA9Pa/NqA0nJ15te+PExEOmHu1wK4gNz7F3xIZExjZvZ8sO1iv2"
        "epiU/KFPOn47a1b880qXsndNScCkn5ftDxPa24uBiQXZ+xPt7ewZ748mwGf3D/b2oQIzJg5grWyCsb5ZuUoDor7At9OubH8k"
        "nuqvwufTAXUrvI+8bGMiYFMc/pi4lPSG2NN3zMNu8Z6e5Y5N+wRjWyL9ys66sDG9YWJ4VSiCnPZyhPTAb8CEueNby1Oj4rNi"
        "P6WdJTIUhw/Arvbc31qEifcN2M6WaTDKnRhqGPraY6xy8GHH6N9yGX+0KUKkmMlFj2VF1sQ4O9EN95Y1tD2Us3npuziu8J6D"
        "mIqcLeC/eOJ2I/g7gwapkNZbAN/CzgFJDlNpieMFMMMbw6xIlfdajJNYweQkT95FHf5MJE84Q+bf3+jbYvqfvZm5Ex8fga7k"
        "K+YXNKkRK+iC93e4vxH4eDYG7ET1d8Razx8RthzD/MFah1EfD7EHnXEX/HvHa8D7lIycPajzivGdhDn9vqkC6Tse90r59gZv"
        "nIrXUCF5uc//fiaWA4zNzRiuHd1UihnrReOE/TC7pOuuJMa7Pg5Bp3JKJmLartpxam9MM+Cc+YWynwKSLbbls4/nhDwNpxcT"
        "ztO5ZWhqegLOO6BJRavBh88yHDAPBXMCzp8AM9tCBk2vwPXU5B4QbBenH4ngAtkZnnrwgTJs3yacH/bgR58BWOX0DpzXZoQu"
        "z2aYK/wymwhr3OM17qeE87SPONyjwfN6hcxs7APEzJBGGOS+XStlXIdtFJt1kvlS7hO0O/FviIPbmMesB58Dcpp47w2GMhvw"
        "OwvMxw7wTti++V3Hb81G0BPd1oLvga8tTvj9m+XsPU24XeMldl/xDulkkwn2isN4m3n5Cqf7gIdjORI79WdVPj7xxceVcekN"
        "pXUN7LT28a2uR0RjdN2cRayvsu97ShtvtsS1FcNnar6JHCbJ7O5Hpt0wz2cZbAJ9vSAu2vu+Lni/E94s6SX279MdPt8p5gP5"
        "ZJ0ClwNGsXCkP13eT4m6TsiKTqYrOWgPcsO3zuXcT0313kk4gt7bKj9hOuF5XIBnwMUHqKZeLuVgWblme8a+dx9QamD1kV7X"
        "tR/Jw/CwYzzonTgvZ/omxUVKr2nX7MdfvO5I0qoWP0od7yR6H5GCywUpi96fTiYehS0LRyAyNTpZVLlXI7vWFp1r7VzeaxY5"
        "NKL3pcaRlDpt0JY9y643y35PA2E3clxnrKeeItt+OlWuY8dupg+jI54SsqdO78gVs08nJNtMd9vRelDqVH0hR5fK9aCMy4z+"
        "lGvSG1F7H4EEr+354FH2Wczus4Ghg9QXs9pjUOyfKVHx7GVfeZ4npHUyfNC2rrZ99mev7UGRHzHNCP5X+e08oxdkWLf8Wivi"
        "cvaZ7CLr485zOjeZLo7bwRh7ec/r3ksQRAMf4xwe2dvSUiwfUHu6TU5wucCFY10ybuPSjXq5P71uRybjBbBal36itp6GhT0v"
        "e7+J5jawwdQ16ZVyLIdFTgZ0RphRj8CM/7bNiWfn2FPXP2265Yj5t088cw5fffsF4WXngjiDkXEhO/pmCFWvfpMp67FdaTHP"
        "mefwN25qebHGztWGv/ETMGzPyrULP+MrOwdZl5/fwDN9+1bQkXNNwP+8QRHXkOtStyE+6DyMX39+h+0wjQHbRs6Vc72S7aB8"
        "cxp2wHrGA/GHiOPcD98R1qZ7L9bMuTblRBzfB0lBT+uxCHyPfQJ92Lam93lNODSV9W/gxRq0YO0S51vWyN6sgT+2JXj8sg4b"
        "NWE+yr7U+SbpWlZUAy9bIC3eOcaWFIc6YKYThmmKJPEavskjmb/53YH1Zvcq+vwfBZtbhNMbYN9uDPsqtr73G/11A9gr84QE"
        "kvXW/aIR+V3g5WRbHXE89jk8jjmuLLETXmtqeOV853dT78Ne43fqd09t36e/RqP2Xu/07jDk9lNs3ffWV8ErnPMAfzxrSige"
        "D6BrzzO/e7UmAnqa52EM58gaiHQBHXsVAnWrhdgnXufeYgUAMAfhdWk9CUaeFxX73TkjNyz97hubabUSh8Qb7loGx4fcIxu0"
        "+V34AZxzbq2SrAsYtv/laiMOVy/EGMWEae+YeLkVMoyivY+ATO3sAJhOVn43kGAP4ph7652JP88/RG9gLa4V2NRKxWEI2Lc2"
        "9JXVRZx9L7NahRybX0QvtpboT9mtziWwzuKQ9g0vWzXER+5ddtXaAQX7mfdq3tVmPH2JXqvtJ/S3632hfTf5w/f9rmhfbWrf"
        "GgEpzuVkwVVkxcBpe7XgPnPrLo4x+mxkoJ/Vq/gk+xProPjC/Nvw+T7REXRtvZ8vLetJHP/0jT2/hpPes9om/jnPk37q7dMN"
        "723RZzq60TgdvDPgwo05qRrCWkLqyeaM9yC7XjwX8eXx8q3ip53fRf/azq6AuzI/uqaWHItexLFohZs7VEX/PuhwW1drKuyh"
        "lOs+7csrEwdi1OAFtC8hKUVXhooX0DgWHL19VvyjWYnHHVzAju4DxRMIdj8zuiXxAvz5WAzY08ntz0RKtuQHHGVtttmcz8gK"
        "yJbkYIgrOX+/niPMcgEj0TJgvRNkr5Atsm1XaP6N9Z9gZk+7tOesL6aXW0zyPA7t5wHrp8wPWJe3f+H3B+uAQaLiotaCedLD"
        "noTgS8Ou4j/St53baZYyf2J+sXBZzxNvleiAijFN7QnLkv4VsONBsuKyHueNdWp3t4XL5m2Me/2h/QVPoZNeaRlSGzGujxvk"
        "xHJAMsmr7+iG50DWzGd+TLZQC0lRE6S4OWmzQ7bQi6E6LAjb58uxzHNP7EjEjjnlbR74sW/5V+RyhHOsWTboOCLzbNhjDuoT"
        "loG8JZ4NGPuZ+Vnox2QLNRewQhRM1OmK4wdsj/eQYRblCfC+14K9oWHnIj5Zk/QT+FSwaacvjg3AfmYMu5IPQXysBn8RwyxE"
        "XLMijNHqgY85Wa1DcqnZh62Z1QDzJh+YF+Gvt+W9YmrA842wVukX9gbv14PdmZCsAO/O6szvd7JGjAu8u1Pn/pb+ZmDFgLH+"
        "KJioQ1zLvSL3WV6cDij892nFYngCfjRmvk2yrIdn9tbotESWVtd10hnX3yhaR1nnzMb1kP3RZOz4M9fHNScoRws/mQ0RoxkE"
        "73y9FbMxnlPLfH1LyDKl6zGPIYqshIxdunaa/NzEInf5LMZ998T3l6E/O6H2Y9hV11kyC3LktMEKpet6PtuC0BRPjlaumO3u"
        "uZbbdD33P1bQ+OT2srKuXde9zjJOy2C+Ea0R+NxVYhPdG48POUD2CyeK8D5w3dfcfknL645s2n8GCEpdOOmjs4OtEG1IH+uL"
        "gv9v66Sf/cZ1XY2hIeTR7xd5NHL7JKvVebJ74Jx3mR7sF9Q1tp+47WmMhOI+nB762kZmKH7L75iTq+dclyOi/v00gU7jEiPB"
        "eAbWaaOubeii0WAy5H2Zs18iuZfxuKFXvU+dz2a+yVmMoL/adfYLBKq9iLpfLjkXrRFA00o4bmApe7CHhACsm/BX7vT8wjBb"
        "sktyut59uOq6Wcp3eq+zVTEuJd9P7whWcy0K666nRDkR3BywO6atZ88+cU2IaO9rH9CKhGj+EtaVrpuzN/Tf5TjDSOXYrxc8"
        "3tcctLTwqzEpW0TbmpidgcduF6sV7TgZuXLta5r3YnVNtucNffSv6ppszxreH/l8vZ+IWQPvj/X11p81uVbM31dpfk974yUp"
        "76cyn7USXk91PSXbA+1Ytrre+TOEfGnM6vqezEjZRHSKr4m+Z6OE94C6RqXKicesfS9j4gcVCfuL9zhpXHnlndGVywz/RFy2"
        "KC82/nbuW/COSDIer+Lv91VbuqZhvOJ7Yv2OvzJnXuC+TLsVmldFD+IlV/18p/8ZJ29rr8s0Za7DH9eKr5EdwxrBiuV18exx"
        "xb22ao+2jl/NfFg6aMfNGG/t+U7VXYRTyPtgyCZK1sKzaZdjX8nakoM57gcW3rl6ZG+tcM08VV57yAXaMrye13PAbR/vqu3D"
        "blDR6zbv6N9enfBOnfubNJ0++BspKPKi5qP5tZpPS2k98srz6vyGLi/WjA+rA6Kh3bddzaSfRW1hdErEir0F2jXVeYWOHnRJ"
        "/xkUNjrp6KSmHfptYz+tFmQceRmPKT0qHT2IrHWKCb0rvT51uiJjXtULWK9fyanvvWA/9l9HSjcPTtYm2Fd8Fw9wDdLRnb7I"
        "th70lDrr2RtJNt773fh0SEcPSJbGB6Nnn1vOSBx8z/jwVokkG++A8lQlf+YnPyT9soU5vqGu2fnoOpNSr6t7Rf6hXO1l6Hvf"
        "8A5p/fUswsiKI/S3ULCJsyB9GTArNcZczsl22pnc+fnVD1Pr/XqA/sMwl66zFpmLhw2HbQHjt5EL4c0gREbenPV6Edas8IqF"
        "ag6VTeCQDXLsFbkhZBOQOuJt4LAa3RRMPu9a18EZQdw56+Up9WL3ltapkH0ksoOuSM5fvQR8vVI3Iddt6eeWdTwhf/fM63AN"
        "HBs1LFPY8tmEdfQkiETy4QNe67dwyFvWB6mZJCTmDJc6HsHdAeeeWb99iOAkkssIcJuM4UzehQwSy/rMP4zdeG05qJ15wbg7"
        "wYvSq8OY4L8Bn7TZHp8Tvi0r6V6Ksn3nMyf8dntty+gG86eEjMrkNOsZmbHey4VvWUa+BwRvvfG4v4Djbm+1uxZxyPmLmNN8"
        "z8+AVzGD9UUuCU+n1qWITTpfTQe1M6cd58+zadEiM5nwlDMc6hLk+k4kaVmXGHCronfWc79T50LwNYzbmrA+S69g3D0IMs9B"
        "vxHtfd/qz7hgVNlxSdeVfWpzG12LeJOTDFzU43TvzPt5DtJfo27pu1/UDxn5HvUk6lj2tavxeyQ1l2tP7kYfmreTdUI4gKDX"
        "cjjy5Rf1e8iN7uNsbfeFOrTfm9gjNcW3xIR1Bzfg4bYnduBV6iKvkEci+NI5bjvmTfXE9Sz4SpfwjAmP9pUlsjlkPssPuYJ/"
        "k5rJi/zh+TVJbNJzkVD3i3nPJe2S3cCJgi4bLKsXS+Qe1xoaP23MjvGvPCG7AfXbkvelc6l1HZHOkQMR7Bj2lyUTD3E6IVvM"
        "677zJCY75R0MfcT2IWkD4vgMXuxwoeTasizfI/0MSGB6yPMkJQO0Ev0nI45p3e96IsUZI0TqDOsAdlyBvQE2YF1HwyQEk7Gu"
        "p/vzCIZ23+BUiaWMevw3mvG8NsBPecpKB3xDxDt+9tZCP26fcaXtghvPVcvIgTo/4I+tdIIUfImEyKtQcidjXH69qJpKq+Nc"
        "SbTw8onrDrR7ixGDMTYs56cxbcWL3LZVbKkdYW933K5si+wV+H+2GDZDrvB0m0LcgT3Ey8RpWYt0Wez7jhvLRBwkfKOKRkgA"
        "Rr63h+92aGO/xSuj17lda5kskccO8d1xc7kXhxtgX0Cm8vYplkRf0tSSxevEDYi+lkU+fqfTlQdxDABjBZzIWxMr34smxk8X"
        "b3z3ZM3JMNY8zcSkOom8kMUGn8U15f6ekUP6vgVsBpKN3xIXsm2FnG7I8E7nKr/EYQMY1hnkvS/WqXeWBOOxLhLvE/fFWkPn"
        "0fPybPktjj3AvAQVH7W8T0UsvMa2HGuad8jubpqxdrxI3sWxBdgPG7LtTqZr7rlb6LUeQnTxIen4/UmLTCWrNUEc2uPUPcTq"
        "K/eaciBKX+VewrbLEB6JTz5Zyv652TE6xX0vlr60jq3YjKMXE57t3k4aXhR/CJdo6WMCuEsAPnE/E+6ldRkA7jLB3HtNSfu1"
        "N8ZxIUa3kQCJL7l7pX578AkdkPYk73exzqV1iDc4t2OKfvsB9Wj3tlvU4bBOFX8lHZv67XeMX/3REXEirXMOuC+GGyRk8tu9"
        "mzS+vbjo/SUnSP/id4xP7/EpNqhZzaGbjPgwizEJe4JvTozPLW4lHaS+fnOf7pVNro4Vy47MuWy5Y4F3Cdmxu0O19wJVqmch"
        "xbbkNjq3qoVYPuh2KPMPuznAu2fIqA7JHvu3gFIy7XG7eWr/RhCtPVHPaydiNUs+miPhfq/2LcJ1X123cuRNuMyz6xJ2YYXX"
        "qX1KqofdxNkTSmZ0goFt11F/qPsI/IHdxHzac3Ud+DQGvD+Gj6QTRIFdH8wRJBjzdRzZTycEqtll1gmSuHNKIkU/Ze/EV20x"
        "IUyeT5GhrYD6nTSTzkdaudeke7Wkc2lV7rXoXp50PpPyXkjCYHKFpsm4k5/Xi8p3Ar2ITT4ZmnybtslteLLIdp21jS371Lbk"
        "qI3r3hT6wZNN1xtcO1z4/EQ6sHBdCHViCZx0/MW4GHSWtdkHeKh9hfzdHBMxC6Hmu4G6NnqdP7sgN7LT4vukgAlZZ2OT7Jm8"
        "tEdeowsfgIRx0NurHef0sb7g7pmnt+us24x5nUh9tvtsfrPvo7DLeM3Eq32pVt8fuS3SpqBPtNsB5peJZJNNRg38fsFz2ZgT"
        "bv7g+lVdL9pyLNomRtWI9nLs4Zp9frKxTNudYeX5ipQt0eW9anrffnPe50Df19e0gF2ba3Tu6jkctlEA+rLTFGpz3Imus19Y"
        "y44Nf+KGgGcCaVCdmrommz/EdXvwxddk8y+hCraTr8rcN3uy/RPkhXRQgyk2qRSzwQQ+RK6926QTfzaCn9bR11tan2P0qWQr"
        "yy3CcRfXnS38iLJrQeWx5J93O89HCFLzvvhCkXg6qvhpf6n7KPhafeK3e+V29BqPI9zTdrCwY57XDm2TzTRROLVHvOD+esO4"
        "2bVw3e1sm4rW1FFcb8TPZj3gQuRV//wbDsoifQT4WeVYs4J2XpPP0hcw4HpJ6uuEvzPO2w2elJ9a/Oac6ZrvNizAR69cW5ki"
        "foWTVjlP+4E8HUc+V/KoWU1V/CYLhP2ElDNrANhOhtgz8sOtg7pOunZjAJ//Q12fBnYjDeGVGDM88llXkz7nledvf+NPu58+"
        "rtV1X3G8r5hvS3xVfQ23KY87xLg78mVrN2v0qM047nwQf3zujoo60s7HoGs/x6Mipt/5IP74zOsw51jUB/hjMKrGItX9OCB6"
        "QM7UhOfBPC5a41lBB+N76+8xsj9iwHE5cat9KV3PR1zqGiCPo4f41sC2Vv4ISifacz7y8iwvQbrzR9q2Vgmec/GH84EykZcW"
        "1lL5N1cXweUIR86pX7A+s/oUeeI1kTaofMHzSzLwrTfQdFuqdlpt0sszu4z11cUt8fqyotu0E7Z3PpNBZK1O8HB9jNh2jtsd"
        "ceTjwbTt3BR34d3RsrYvv/xBam3iWaHjOZdTu0c6EJ8thfpUufpD6+0J5BT1agzzLYblaVprFBaoOmuyIdqhOKJwQPzZX9mG"
        "EPXEk8Ch8p2SHT5skt0RFmtLtjahI107Rl6sPdH0PW8bVOJZo4E180GvRxXzMr7KdibSXw4nuLM9MBTPibAvvIftzuM0Y/ul"
        "m2JlVS34kZ1XC84xEInTyH31Tp+LeJwnhEexH/uBuvb5LBL8dr+wjlZi1l3VMxNtMzd57/N6bWGqWLazI9VgAlex0iucnU16"
        "2PELa5/skfsQkXrne0f05eWweubdPO5a76DrtkD83dn5nbY4/gHM04NhMmlyzIS3QP3DsMWwXhIH1jwlsre2yAVxdnHHFVkO"
        "//MncjtkdJK33DugrL6PXBcx7/lxYq1ibJXzkMd46nji2AFM8IBWG13kPfHq6McZ1Kpxmb6Ir9aM99qngq11BuK4b5v8lOhL"
        "PnyvAV9Jt1tTezduWu8o1bcWDLOH6nd8gTxL9tzfjVRXz4LHpZ8wzCDZ2JaP3Pb2YljRbZz9oDMVB/aRt2YMW5O1nGyRLuo9"
        "sbjzob/xrfkJKqqFXFVnH5EKk7UQG/M4BoqvkCTeDkf2jW3ubyQ2sRU1AdNQMGknEoeLXcmvW7YZ9kU2fO8TFmyXz/WYj/LN"
        "iUz4KfQyBZt31mSLAPb+YJhf8kl4T4AZRQzjJ5sa2dTob8z7L/U7byLlPfvFBU7LjnwiG76635XtM58iRClWnQHzafZHav6m"
        "eZnh02yRa3k04LzewhfcAV8Woz+DRPmWASevwV/vG8w/lF70E26d8hg0j31F7owYLQYqzvDMtJy2xpx3uG9Ky+d6EG7X2be4"
        "jqBt+M3S5joC0Kl7ZTqdGBvW9q1lKRecFOXOadI2Pq5lB7mIPeg3XfuhcGTH1uw65pPy0F+ayk6SOW3DE5c9rJg8IieMGNBv"
        "H3Nvf3AtzujD+hGTcgdoY8hHRCQze865Fje0JW+Je0SOlAw5T1B+8B4rdMQa4+m5pfwGl2vlmV6PFt+j3cTjmO/5+AsxfzGe"
        "k8h7w72xz89f8khYER97ofJJvnLXwnGEoJkOHy8xf84jV/Le0Pqu6qPQQdS9XNGNqvcr4qDR15B14GatqtMq2hp6bIDpPMuL"
        "YN2yJtMmiCX8ZN1yyTEy9+PUrchc1XaR/3pknvATBzedN3uK9bPqKStjzr8i+vvW8Zm/4V/4nuit4a9p/2qzX7Bry0vt73f1"
        "vJnmClyIdazm/fOszh9wxZ76jv5uU59hZT0Cld3Z5tzoBfZ/IqOmFOkcs+fnMkK9o9edlHkbo8S3LWTnse+7yuuudlukXLCp"
        "ZGTUktL3AlnCjnM/tubwZFpsLDtp1/ZEdrGN33zZllbiccGqyzHK+UT4V2sBpUT7n9OACPrQtis0r/eVK9u+t0feUG/QYNjc"
        "b1rrpm/2cZrYPolnnp/ax560E+/BtUYqVjJNJr61gXRoc961k+b2XND/TG7bciSd3BtvKzUjOu5B6nlihSiQl9GQ8w5seykO"
        "A8CeHtzfVLqJ98q1SzUe4zyfXNsTMQ9Izv66QQ/gdZ6jEMyagMdbLyPOR8CZDpmDdZrOosp+X65wqIAtl3OpcyoU/pcLrB0H"
        "6bQvdi78rhWgTY3LLLXb6jjYG+NEzF9VHNtaDjnNpanj2NabvqbXlj/WXZ5TzGNyQZ5+j5XHbU/2Ym7PslP7+eQU/uvulHT+"
        "59gvfAxdxHDEOmA875jKImfvOxZX4ItPxuEe9YDH37bxj5df8kKMTE5sM79hHpAcvk7M2u0TxxLpDPjn/Q169vORy3hmfYno"
        "OYAhNhmhdmjMK7xzqOFucp0dUddrp09sf0FZC/2nih13Ylqf2u+kW7/LDPVJohNxzdPyCX1aknibyBb4veX7UQdrspQ2YtJ4"
        "f24JHGqw6g85PjroI/dT5Ne65h9PzO+L64/kqcJtOhfUZMn1m832StSX4hCqGhEsVoSSQ+8EWrO6TFNtn/buCueOkW7DfKdp"
        "W+LwDJi+ghlLkXs5YGxFhyTofCsGTuWsyuucrU069JH7W/OBTdEU58HKbQy41YUdAqOrOr8vOmLteuX1Y1ThYYoXFfxtyUaW"
        "e2Y5ZPjUvHp+XSErFF4KP/inxc0t76ovjcunZlPHwzl/Ftn9iNNb2xH7wDkGQiaoQJzY14XT1mAg5bBp/EPWYFjxWbmfPN/A"
        "wl6z99GUCypv9syBOjhAXZPY45n8hNEkQo/r/NZvPK8fNt6Iaw4KnvxDXyl4eMLnua1+nmukebmSU/oMwyHHWo3s2nF9VMH7"
        "NW6jP6OKv0GdA6Pb+nO9l2MoZOzynXXEpbEmMFd3NYOeeLGUnc2yrv0F3V8MV3hf26dtVStMy8zv6zXT72vdhc9/M2uU8Hq6"
        "V37/48PS71flu56P0h2VfIQ+8qz8MvlziVvhNrmdxZzX4kvh44d+mf9DH/3P2J12pWZEnrTOquag5fI/ZLXGn/Wb/562UMH8"
        "eZ/0vJE64zOeseVsxwv+243XfH8Qv9/43XjPfwNDdfYGPmfrDp2bhJbK8Ru0OOR0uPUbuN+2grp9Y3uObWuP5IT9qzsr+K83"
        "i237Vz4r+K83u9pk//KBso5ceSJXtkqf+cqqJ8qcE8+CbS34nLX5Lh8IKwwQ66yxTX3K28R7Ym6H85tXQ/gMThx1iDn/eO8P"
        "BtYqCExc9tSEDHcttsG7fHbewIr+4GDC4hwj88WHfY1sDehdSm55+6ZNmjPsuhj9eylp0ncezx5830u7kVuJxXrpwO7KQQ19"
        "8Dl21hJFNgnHfnX+E+qwXZ6j73xNUIReUt0BNVoINxPMblbCkJSaclG/SA7D7aDlFDLKip6In/C5bR+YnwW9SrgXnOEmQwv3"
        "Xc67kaHDdcqR13GUXtlxT0E1CtzpxAHHDro4RJb2p6cPRyB7hn0Fv/jMvPD7xmdwNBzORFkFIj9yMEjnW4QiJzTAF6hzYbNk"
        "YFtxKyjzweO2JY4r9osk5QlynLed517zZs7KmB9y+H9qQZknnrddoePJdsw+EEss5+MKj/+XT4trwHAChgWSWL7w+6egVd3v"
        "2u/t7uA7EW9jPjhty77gqGfFsxQ1kCM+8x5FXLM6/Djjlrr2/dkz+2jYh3vqJcnslc8NGKjrPJ9J1P611TUJ0Jk9qZzJ3K6p"
        "+xNfr1e743AgLVl1vIiPpe/0kpAtjT58k/BgRzbiH11lR7ltnPdmqfNj5TZBe6vug3nQeczTj058flwefVXPr3N8G3N0R/j0"
        "gTXY45lMuzyeMtbbrLRX+P+Xb2OuG9PXDZxhJ9ob9QkFl/enWHrI/5VHhp+ut1CWknNi/DYqj4/zxa2DXdSo6GuHZCOr6G8z"
        "jO0wtuSwzAGwDn5bHk5Wcf6LdSC9QMzGoB+L8XzOZD6bCJOres6m4qNJcyhPST3Me9Y16i2jWbhln/wvfi8XM67nG7fgQz4f"
        "cIAOlzOzgXI+QPd5Ql2Lsr17yxt874ibnRCD6i2fu/YrbwjO2+4tX337fhpx3Kai0/ZWcmrXOXa1Y7iVExCP+uUwjyVFvH6a"
        "F7lNvZB02kZ3XtT690LisQ3UWsoGzsnrhThXbPmHz9rbd5FaXOut41mMfOUO0+X5yxfmlNRKLeT5K/FnMWIQI5/n/+0nsy/A"
        "qfO1zt/bhEyOyvUtn9U4htFl/OSWmLnAl7K/zvndn3VR66bso/NtmuMQw3nFe+D3boPZm8pPRxsX4gezE9ZAjeni0Bg+bpXr"
        "JKf9z7Wl3d7OJ1YGXCh509vB+jv0kHfdw6cZrNMRuQYp4FXO0weOaSkxv+yMuS475jrL3uo6e8J8ujnP50JjecFYera6Jvxw"
        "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"
        "iu2NW2DW0/QknV2i53km+w3t2ZnPiOx77sp9u0h5fDjp0r7yXSfLJTRR7Zpv6m/btmvH3Lfn2XXyz2CVqf0jMwr0Gdf6pDwT"
        "uc/a9TNNnWAmyxvRm2nTGM/S3H22MV7Qt7PgVxCuX8r50Hjo+NoRRyi2P5Kx+p3N7uTvK/7dar8e8v7n34IC6x/eMt1e+05v"
        "zcWiE/30o2ZsFir9Q4+1VvG1awN6V95mw9Zl04gcQ71Nr00o32b4rX63s9+TOC/DPvgyuZXVVpRP4Cj6SNKzDk3RZ3Rdme++"
        "r8trUXlXrkjti8rrqPQtKk/p6X6kdyOjdivk3w7UU6an8sqnX/RyDtYqBV1eQOXduP21Gv1uqfQBlfeW/kov51XN4iBVRUUn"
        "y0Hb68Evenke1zx64/0oL4xkecwnGrWA3p97Kp+Q+8cWv8qT6bv59IlMX1TjMeT00JSqfBKZz43cJhi1eT5dKtOVVL8m+XJT"
        "SX8vMP0uR9+mfimrfvnM0bepX4oB06eF3E4rFlfGqR2kY3pqhxRNaiVb59+h/CuqH14pf1ul71D+r5Vf6SVvWBMbspkcKDoq"
        "B960xr/o5eKqNYj+UV5E5b2qfmuRbwBf5RPxPPbMX/0u6xtT+sd8inh85ib3e0Hlm+NtljHl/6b6d5rLP+b+SjhdQr+3t+p3"
        "7qfCr3J9We62r+vdpXxrj3EgHwaP9dfVXKVjVLn+tSv7PDjfGKf8X9Nf+Uv5qVamdtlbpjsS3T/jF53cGGp1Ks9dKDqaV/90"
        "fs/rvRsZdWuTxckTSz/tK+/sVmESg9+ufEn2iTefTjd0sZeua3IMuI31ZkHnEcoj2lJ53HJ5FESUvxGTefW2Oq8P7B/1yP6Z"
        "l6siijTiLJ6RU3mR9WHBvtOv6jw2gVxDysJ3kMsjlm3y8223iu+UV2vPeR1kXpzIU/4bHufsSTIJE8q7NaczYJ3Ktv7elyQf"
        "UP/gslZ3tf9I9oR1d8LOnf+etjUqJVT2asRlF2XZi99lz43OjPrZdLjsj7Fsl+qbK42VN7irPaBvsT81qzzJ5VmReXIvdJZX"
        "1B9xgT9kO+4bZQW9yWxD5frX4x7QU26VV1Ue9+xbxOjEdXoL7i24n+VYFX6fCUL2RUDv6c3qXc31vtX/YWNW9Cjv9w9mWFqy"
        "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"
        "epmX45thVoPWPizM15V77u9r7u+b4cbrUTmujOQBmaVrfUS5v8c/5TunDq3RLDEuPbN6XzS8S5gKrsNDT5RL38/9neT+3lDb"
        "lT5yUJd5+NSO90Vj9T4expt5It5HZbGay/6gsrmOJWczaeDVxq+++5F+T3qrfjFIZT7FQbs7cAbxoO7HpGPZ1gtLp76auPGN"
        "3nY+12O8D++jMunn/AKNw9x1buNhkX/HuOfwn+Pk3+fFutJ/NVQdwuhXHdbzcvg+p77aR8Uw31aZ73yr8MmwuvlZPvR19xHJ"
        "+Mbf+VI61nn1+uX/qN92touKbeNXudQ3p9ndzvcJfkPb/+j3mVu7Psqs5utMY83jV1odg+hpTLPffo/PYdpzWH8ffhiPusCD"
        "3I/5Isu95cvL//a0fmR51+9AzYvSj7rotstyvee282//U9un7uam2j7+73J74/uvfimTDnZLer/iPM3X5+l33Ab+6KeUdDy0"
        "/hej8NFX0a81QXrsKa3f8uAeyrX4a80Nq6vx7rr90Ye536gteCOGNg0ufJ80Un3J8/fnGMr5xXdHpTD91c9057f/2V7Zjt3i"
        "/nuvpN+z0hf3Rx9X/qZbyPb93lNm+8Fp5tQL02H49aPMUrU4c6/vC3f7MS0Hv/fhRzroqCk968L7kvpXey+L4fUk96jjuHS+"
        "h2r9/MxPliP79T7pzUt/7u2l8DYdkQ68fgnvc0ONBXTU77OykHvSgO4tjWycHr/xfRTluXBXR7m2H3c9PNarydBZTwf14my/"
        "kH0Uv4/LQu7R4haQbtkdrGQ7U75LoHueSN+1yrHCfdxMliHnotzT6inpAqcj2Z7H3Rzfq5UGcg6Kd74HKA3usp8P0+HiIPPd"
        "SrrbMhLFeem6nRDNzrlMSpLfLseH+W6wQr7ZXbA8Rya76vsC4+6cpsMoT/9B/y7cwbtsN52zG1nvbMy/543wfbyrf8/U3laS"
        "/zssR3KvdSeXUam+m+zD7ULyjqo+uaOeZH3FGHyFORszV9mrpJnc3ORYcEx3IrqWEv7STA/S4vdPzOR9ERUXYV4hxDVI4FUc"
        "9RexpAuFi4yvbhAL1sy/kzLm75m+wjwdM/6zRf75FPP81cyyNNPPjOlt3k6ZcuDUVLa2dP1lZXJV85ZmmoETtUHV48L2EXm+"
        "joMqKDnii8I3sTBk3si2ca7qSwEuFU7vVk+qHudMb9C8UcyTVJWTPDqJ66GEpCb5NwkeOMWIyXOVim7zsHQhJ5VMF2QBiszT"
        "NePgWuy7JmHWnf2+sBXJ6c4o46xXEZyebO8VXmAml3ESchORK/2LfAaMmC4t8ghEj/H3uJwTxcDeqHwk92T2VT4U95U5xS+y"
        "Xzuq9BRck98uNjx6t5AqnPuL078qvYouvUXNbqlyqNk3lvtvDj0C53waNZJHVD70plaV85bZvzTv7GCC06tgLCzfvvH8Ib8j"
        "/H6Tp9WJY4sb+Tih/PZ+TnRcX8UiczlqHlI56seGB30Vz3cX810pC5okkjzWC813tV74HYpaLxwjKMnz84sk0+WaBy1HNE7Z"
        "X5+af1e6CqWf03LSErpgrrzKY3/IqmQuo+xHr5/Jgyg9SbN1ZS6xVP1qprQ0+O28wi3ovfxX6EH3m0yPxvHHO6jHQ3igeii7"
        "aK5H74csQ/V5tC5JM6UL12OIejyU4lQPN0I9pqiHOKEejQj1WOp61FAP76c1L9VnjX5RATW4HuoGguuxVeVUsvXPhlRNA/U4"
        "oh6mUuKSOz7VSVyPM+rx0Cvuc2+B1T7B/XJFPdQ+wfUIUtSjgP6wxugPFejbfE+UjpqMCzH+JDerpptCj0v+3cQadErvy3SH"
        "VNGR2x3gbVUOjfiLwpVele3A6N0Ov3lhvE8qBsZl4Rne9B64Lp3XN9PJhZ/RdWrIp8Ht4XIqPI1ZLxKYGT5LMlzpp1Q5CXA1"
        "a/jZpBrXVf4NuKcs3qPs6PKWmFLkl0fdW5DfzYeK3JtAT064skPm9CpOAOGP/iTc3QD/QHrcAk9A1xyD7gS6xzUa4UEBeCkB"
        "vgf+GH9eFnx/yvVkO13GxUlkOPzTGqArgs4OhG5Phot34G4B+DLNcNMH7s+BH5HevAPH6zwbdHfkYy1A19b1/afb0+Dx5fbw"
        "HTfjXupl+BW4VQPeizJcaF+dCcYHdAvkI5drhvsB8APyMb+BBwbwAnBrDbyj0wsj/z6O6zvgnZPn2djK6MI0w+XkzHBH4xMD"
        "+A24ZwD/SDJc7lMZ3jxYufOd6S7Ix3JBF0bIp4J85Lma4Z0KcIsHi9sxFVgvvOhVO5IMF7bI8zbcHg90Y+QjLsinkQJfIx9z"
        "LPR6AX5GessEHhrAy0leX8d0J9B1DqAz+Tjk9gxFNg9Niv+m8CDJcGEAtyvAR0gvPoE3EufHKy35+wr5mH3QNT3kc0I+5j/g"
        "Qero9Z/h1gF4Z+zoeTbO2tEVSd7zP7WH2RSmayWgq4kE+xnwIfIRO+CNCHiC9GYE3K8A/+L0ON+J7hV0QQK6IvKxNsA7HnAl"
        "fqj9TGTzUKSNDG8mwCvA7XEjf74T3QD5iDXoGgbyeUc+ZgDcPwD/RHqzBDyIgBeQ3vpWeC5mYkfX1+Q3dlzfiYl1M/ewbqIM"
        "FxZwxwY+QnpxBt44AV8/0uduxEaga2q6M/Ix/wEPxsCLwK018HbN0+OyydrhmNk8NGq+wnXpDU13BJ0197N8YuAiBu5UgE9T"
        "4BXgXh/4JslwM8lwlN7cgO4MOstDPmHg63UF/AN4uwb8H+phhKY+h5o4h+iN/Y/z3SiDzvZA1wWdiIA7G+CTBPgduGcA/0B6"
        "cwq8OW8+n+9nI6OzBOiCCuhKKfAD8I5uj5GcsvZ2TL3uWlh3EfAScHCVAej6RkYnFqBzDy197ma4aQP3beB71MP8At4qAL8h"
        "f6uTjy+jxncMujLKsU7AOxvggoUvbk/PwrrkQ1LtlxHwV+D2HPjAyMVEfuwzoGsEoHtHPqYJ3DsB32l8B7yl06vDmNsRAg8P"
        "wfP5Xk1BVwCdYYcZbrMDEG4Pu29U61LjEXDRBu6cgE81frWip/O9UQj1fpTRmQPk09TlfGm8Cjzoh3pfzXBrCrw9B/7vh+bk"
        "MX5Yn6e2Xp+VrL034NYBeJxkuOgCdyrApxovAffIj8XP8/0DdGYCuqYu5wzcMi29Ltt6HwJ+BN5JgIu0Bj7FSp/Pd6+jz/ea"
        "nq/6XATeBy6Wll6XwBfAzQZwrwJ8y/iP830Pupamu0VZPlYfeFgDXkU51gV45wRcCcTcDmUZyuPKTOGP890XoLuCztpEWJ/A"
        "xTtwdww8AW42gHs14J8af+SfO9+DAHQF0FkL5NM+AP+n69myIZ/xMy3G3Rjyzg64FQCPhP10vose6NwUdEvkY7rAfZ3PQQA/"
        "A28dgF+vkMv6wNt2/Hy+v61A9wY6I+lCro4hn63tbD6bNeAdAfnMB+6MgY+vwNMM1xYvBdCtV5DPRsinGQE/oR7mP+DBCXgJ"
        "9bC2tuZDgb+gHtrax8a5uOlldP4K8t0duG0A78WQ36bA3TnwBXDTsvV52Hs+3/fXQI8f1t0JdDfkY42At/vAa0j/MLhR87CP"
        "dgjId2fgkCIPoIuvkN/6oHNt4DON14B7G+DbFeS7D+DsHORx3iG9hTehoAsroHvVdBXgRn+A824F+U45b+J5mALvACefyNk8"
        "1OknIuej9cF/g65xAN3qquU7R593wL9QjvkGPEiAF2PId2tH86GD5/P9RaA9voN1kw5xXsWQ327AGzXgHwLy2wR4cwz8dIVc"
        "ZjjJ0/keFEBXWoFuj3w6EXAj1vKbg/VyGuGc0ngduJ0AH4r50/kuPkDXiEC3vkI+GwH3ayM9jyCfdYCHuh5V4A9dPs+P/vj5"
        "fO/EkL980DlEl+1XwL+Be3PgG+DmF/DWYazXLeSuvWs8ne+dYKz3I8iRLVfrKybQVwjIKzVXz2fg4xhy1dnVchXwTbx5Pt+X"
        "oGvNJ7pfITdFwNsH4PUV6mG62fww2NWpOu+uB+wzwK359Pl8jwXkotjV/BnymSIfUQHu9YFvVpCb3oE3U+CXGPKQq/Dc+R4G"
        "oKugHpaur3r2r+T7FeSikQv9XgQ8iIH/A26fZnq+n57P9y3oGh7o3q+QiwLgzTnws4C8YwIPasDLGj8C74xnz+e7cYXcw8oO"
        "tX4Lc8iBK+Bl4HYEvB9DHloCd0/AlwLyjtN41s/7Huj2qId5Qj7BHHgR+VgfwDsG8BfUw2g2wHfNF/q8Kzyf7y+gs1PQDVeQ"
        "e/bAG/2FnmeQZ96BN3X6Swx5xgUeRovn872CfKwUdJ0K6OwY8sy8Ab6KYzox3haQVyzgdgX4EOnFJ3DYmPVBl4DOjEDnH4Af"
        "r8ALwAMb+H0FeWYGvJ0Ar+t2YL03UuiT3jO6hoA8cwRujYFHV8gzEXCnAHy6Al4G7kXver/LSofcswRdcAJdAeVY78DbGq8D"
        "f1zgqXYk2O9u4P/3wK0geT7fO6ATLdA5c+Qz0/gbcC8BvjUhryTAWwbwb+CW5z3r50NdThnlWF+6Pd4KcvUa8srFg7xyAt41"
        "cY/0BdzT+PZmP53v5ifoWjborl19TwS8PQZeQz2sf8CNwxpyyFrLIR7WC8WJ/3m+t0EnXNA5HvIZafwTeGMMfLAGf5944O+T"
        "D/D3Jvj2jfcsvzdPoCsiH0vn0y4A/wfcaPjYl6MNxqUL/v0C3Dpt9LhET+e7GIDO9TZ6nmn+3df8O/DtWvPvvp5nwL9RD6sJ"
        "PJxvns/3qgm6K+g6FeRj3sDvjn3wO/0tztW1vp/x9f0M8JGp72cUnjvfGwnoVmvNv/v6fgb4ydT3M76+nwFeWuv7GV/fzwAX"
        "5vjpfDe6PuYjP4dVfPFa38/4+n4G+NDU9zO+vp8BniC9GQP3a7vn8/2rC7o30AUb5FO8gb/f+lofBdy4af7e1/LwHudqd67n"
        "Yfp0vlunvZ6PuJ8ZIB/X2+t5ONfzEPu3Lme7nut5CHnY2Ot5OH863+V8hBwwB10V9ZDzEO1hpbtaVzfw9+Mm1ksAfG4CrwP3"
        "Dofn832LfMwN6Fo26DhurqpHC3iYAK92gd+Ad2rALRN896SJ9YL370esmxvkAAN0dgH4cA18D7wRAU+6uH9pA/dPwD9RD7OY"
        "j437uD8DXQHlWAnwdgX4i25Pswn9bvKJebaGHFFo6nsX4H0zZ2/z4EdB56agWyIf0wPuj4EfTeDlprYDAH5FeisAHnqfv/Tz"
        "XS1HgK6zQT6iCzkhbmIeFr7Ad6+B34BbFeBd4GLYTJ/Od9cD3UzTvSIfbwx8i3rIeYp1FQBPkd6aA29HwGvm6fn+vQY6dcmk"
        "+Lsb+PN9S/NFJ80Pgf/fAG8WgF+64P8d4KF9ej7fy6AzBi3IAYUz+rWLe5EicNsG3gPOfu4f/dkHvjbB/0et6Ol891PQXW/g"
        "77vIJ6wA51iej/UN3PQuOB+64N+9FvgU46LPu8rz+X5o6XMCdIkJ/txt6fuIiz7PgO9aWi8K/AW40WxBnu1/P5/vvRv47xXo"
        "3Mo35Nku+G6djz//1usO+LWl7xmA35C/NW4937+3+9+aTwTdC/Ix+LJM8ec98OfKa56ah8DZQka1IwTuHIBP7saz/F4EXaMA"
        "uo87+PMx8GYE/I5yrAHwtgf8DemtGnBjc30+350P8OeP+H7UHuOKddUDf94E7syBTyzgV+CNCvD13dbt+HX/3gfdCfUwXwLN"
        "NwEvoR7WDngnAK6kKXX/HmD/P9yw/99/6ecLoLNt0PU+tD0YcDcBvujhHuAVuMExApXcbYHvXgTQ7xzuz+d7eIccYIPOsUE3"
        "+oAc4AZazw983wP/HwMPdTlV5G9Vg9/37wW09w7+/BpCTiA//Y/5/gG+eh9ifkTAox745nao74GBTy3gON9B53lFPd/BN8+B"
        "NzfAz6iHZQEPDeBl1MP6BN6ZAxdWPn6cOjdD8NUUI/3B71jA68DtGvARcHEE3tgAT3rgl0PgzaT0fL5/3UFXBl2g61FEPtYS"
        "ePsE/J+upxPi/PfKOC/v4Ktv4fP5bhXKer6Db/5APm4KfNkD33wB3poDv1rgh2PgYQX46/1ZP29VQGf0K5CrLPC7QTubh34C"
        "/KjxEvDWCXh6B787AO6SLe7P873yAT6x3sb4cswv1R8W+L8ucCd51esS+Aa4WwO+BG6K9rN9nbcB3bYHuhXyaVaAn+/g/2zg"
        "oQ28jHKsr7aWu4CbFP/rx/lu9NqYJ7U38DN38Ill4HYAvG+B/zsCb9jA1x/g/7rA/crb8/l+Qj5mFXSBzueKelgh8FDXo9QD"
        "/gm8rdvxD/kbTuf5/l14Nb0uwN+dOtoOAHgXuBl19Dys6XkIPAXeSoHfHnju/XsfdO0+6N564EfvwDu6Hq07+MiXDvbLeR36"
        "yLvWIwNvnurP5/sZdJbd0fsm8nm1gBeAK98uSk7sgX+bdLBf9oEHGq93nu/f7QPo+h/gR5fIx9X4uwU9sQ3c1/XYa/wAvBUB"
        "T4FDfg9AFyagq6K+1rmj5Srgogf9bLej7yNfsF4s4MWOvo98eT7f+6AT847W84FuAdw0gD8cE/D6tcFnDiKcy0XgzT7wInD7"
        "xw24ks+RjzKKUfW4Al8CN23gvq7HXuMH4K0YeArcCn+8zuN+P4KuWkB9mxHkKh92/I0N+NBP4NYEeARctIE7R+CTTc5H6+Ne"
        "G3SNKujWyMecAG+udD42+D+OW6TSF2Gnv+7DTmQIvLkyf53vmq4IumCh3wMAtybA2wPg9QLwF+DGGfb1TgF85kf0fL6bddC1"
        "QWfWI+y7A0vXA3ziAnhnBdwoQE/ciTEPF7CL9wrP9vPGN+isM+hi5CN6wF2NL4CbFnBf4weN6/xbhP8836+6vnGMeXZ1dH3B"
        "zxaAWxrv2uBX34G7C+BzpBcv8bP87p1BtwWdeUE+rSLw6wb8ag94WwB/6wN/BW4sYPeuTAp+nO/LGPvzGXTtPvhVAdw5Ah9v"
        "gF+ANzS+s8GnLoA3B+6v8x3lmHXQBXXkU7K1nhh4xwf+UgA/yzFJ1LhtYRfvb8DP3uNn+d0WoOv153r8sO8egS+AmwK4p8vZ"
        "avwOvHUGfi3Mn8/3HujCOuhqyEeOH/b3BezjHRv2Gasu1ssKeKcAPXEDuBN6z+f7SNN9ga6hy0mAm33gTQH8cwO8CjxwgN/7"
        "4Ksn3ef79/bA0+0FXR35GFtfz9eNbi/0VUVfz1PokR3gjgN8BBw+Xo6gawxA97GBPnkIvOkD/9L4K/BgArwA3FoCN4q/7Oed"
        "/kG3B+tO07WBy/Zg3TlN3R7gR+CNAfAEuNkGDo8TR9AdN6C7gS44Ay8UICe8A29rvA7csLqYp3XYvbsF8NVV+GgF3+O09LqD"
        "nDAB7g5aeh6C/28B9xctvb8DLwAPrsB1JC/IAQno2prun436Nns4rwawjw9t8P914PZR2+kXYI+yAd5wftnPv28gB7RAp4w7"
        "1bj0gd+At+rA76iHNQHengCvoR70RvHpfDeKsG93N9BH73s4z2Jtp9/XdvrAnTPwk430KqS0ai/syZdSRH+6f3dA52u6fR/8"
        "+RF46wz8tgHf3QPeFm193gF/BW4sOs/nu2OD/171oF+rdjS/A77bA+4MOprfBd8tgHs6/Q7pzUPv+f69pfNJN9ATd5BPeAX+"
        "2gdeAm6EsPO2HfDDyz72fx94Z2s86+eboHMWoJsiH3EH7sXAP4rg30fA/SLwg8Y/gbf8X/bz31vw+boe4QT5VDR+Ad45Ahdb"
        "8PfdPvb/EPbkLeDmv/7z/XuwAF3RgR54hXzaVeD/iijH60MPPICdtreFnvgbuHUF3lWhXvLv4z5B1wpBlzrgz0Pg4RF4tQi8"
        "ANxwYF9tbcG/v/Wxn8a95/O9P4CeeAk694x8lg74ewe47wPfF4GfgLe2wK+oh9XrP9+/twXo3lAP67Wv+Zm+7jfw990B5mkd"
        "+BK4aQL3NL53ouf370fQtSba3rsIO5AIeFjUdt5b4OWB5kNgP+1utZ33APNwMXg+34Mi6F5AZ5+1vTdwcQLeiLWdN8oxO8D9"
        "K/DPAfDS4Nf79xB0BQdywAJ07SPwuq6nPcB8d2Bf3diCr/4Cbq2AxwPw/4jwAjqnDrqZA7oqcG8CfFME/58AbxaHer2A/28C"
        "D2Pg5e2zft46gK6t86nr9lgDyAkCdtqNAeSET+COxocO5IMN8IYY/TrfQWd6oPNj5HPQ+Al4awX8tgX/3wPe1vV4G2j5YPAs"
        "vwsfdtxuEXLCYYhzYgA82oL/7wB3rsCnA+ClodbvAN8NkufzfQe6Vgi6+0Dr14G3nbFuD/AqcGMAO297C/6f3FY91t1k8ny+"
        "B5ruH+hUsHPFnzmQE3bAG+eJXnfg79+BNxfAT0XgL8Nn+T3Q+RSL+r0v8mnXgXsO+ObtUPP/sAPvFMHfN4A7IfAR4z/O9xPo"
        "GjHoEpRjXoG3tsCvA/D3xSH0N0Vtbz7Q9gwjvFvgyfvjfG9puiro7IG20wYuFsDdI/D5Fvg/4M068HMR/K41+vU+TtOVNN0e"
        "+XRCbacN3GiNoN9ZwO7ZK4Kf/QZunYHHDzz/Pg50Th10U+QjysC91UKvB+jNh8DbIfCaA7yu6ymWz+e760B/vhlhfxawf+44"
        "2o4DuBMDLxfBN38C71yBi4HWZ4+ez3dRh11yywHdywj8SBX4oAi+egO84QB/34JvbgH3V8CPqAfO9xvoWroed9TDmgBvT4DX"
        "UA+DPUg85CFtP73T9tPArTh5Pt/5BdJDLgKdcwZdfwh+9DaG/u4Ie+LUBR/qAg+uwN+Ai8X4l/18CHvg9xL0xB7o/Bj43gV+"
        "AN7SeArcCoCHK+BVjeOUAV2nCDoxBD8aj3GuFmFP3NR4cazlf+D9EvjUGXB3AXxeevZvI15A551Bt0U+5gfwZv1Dtxd8aGus"
        "5a4P3V7tlwZ45/rxfL4r5Ta3hx81PeQR2BMHO/Cz/kTPD+DjEvAjcLcOfDEEv+tOnu3nvSrodijH3E20/AX8baf5WeCdInCj"
        "BD60OgGfGcKeeFfqP5/vmi7wQXcfgs+cAG8PgNeASwLIM1fY+bpD8GU74Fa8+/U+DnSiCTrXRz6TEvBX4J7GP3bgM/fAm3Xg"
        "V6S3RpPn+/d2CLo3Tfem27OAna9dAh+ZTGA/KYB3XPCRfeCuxmfD+fP5/go676jtknfgI9fAm1XgF+DWHni7Drw+nOt2aLns"
        "8Hy+WyXwkbMp5vsV9sBtF3yiAdzW+GgI/Ai84QN/B25G0+fz3V+B7ohyzBT5tIrAr8jHiqdavgNe3wH/B9w4wg644W6e7edv"
        "U/ABC9B1StqvDHBnAny0A54Cb+hyVq62awbur47P5/thCLoT6Fpb5JMCt0LgoS6ngnpYX8CNEHbA1hB86Gj6fP9uOqBrlkB3"
        "n2J91oF3gQvkY7i6nJnG34B7C+Cb0rN/G/MddM0z6L5RX8sBHup6vmq8CNyofunzHfrdwxTr8vj1fL53XeijO6BzQ23XXDrp"
        "9mBdLrRd8xD66AXwZhH4BbjlAscN+ORLjx/oLqDr6PqKEvjZ0UyfQ7Bbbmm8NtPrEvjQ1fpq+CXG+hSgewed6QP3t8BPQ+B1"
        "4EEReAm4tQXe8YEb8EsM/rs9A99bhN1yawi8CtyeAB/swHevgbtV4IkLu5cWcN8/P5/vO+Rj7kDXWiCfFLg1AN72z5p/A14C"
        "blxh1+zswLe/z57fv5tn0IUl8O+NmZYDL5qPAP490/YGwNcox+wC94/Aj7tf+vkb6Fr1iz4Xtf4deKjxV41XgMs6YV/dge++"
        "z8D/Db6fz/e+CzlhATq3/q3HD3JCyDj57/F94PsS4206H5C+VWScTADvqIc1m+X185RPW9f3bZjlY/1DPsY5zfJpNCAnsBDL"
        "6c0q7KfbHBiJ0otgDv5vi/TT/S/9fBn5NK7IZz3K8lHRxh/6CJUP3UeiHmZVpSe/0LoeN1WPkPSdc30epvnznepT2UP//o16"
        "dGLkY4zsRz0Md451GV6z9vgN6M2vjFN6awL76qicpRf9+bN+3nWQz3wPuecF+Xgx8tmgHuYa9WjWkf6MelgC6QNdj8KjHrn7"
        "9/Fc86vIp456GBa/VmU/USvYcTsjL+uP6Rz6m8UtS99uwA5IvaqlcXEmt+fzfVzO8hEF5OOJW+bXdzWC/BYrnIwZJqjHgV/5"
        "sl/h/VzfMyD9BfWw7Cy99jCzRT7FUZaPpdvTniCf1zLyKaMenSvSm40g8/sczrX9xT1L39gHz/bzn0xHftGsM+zO43KQ+VMe"
        "Ix83vmd+kBcjyHcC6X1f27Xvs/Tmx1zLf0gP/3UNyHkG8gkGyKcwyvKxhsinrcqhmVEtI/0d6TsrpBf8qJ79ZA8WxvP7OFbu"
        "cH38PeTI2yLzt2wtCnrdRNn4egt97hb0+EP+uwBvHYEXFE5+lueI+AD966OchMYXcmJpkflj7tSBG2XIb12+PWS/z9Vihrca"
        "jBNLXWac/AtYV+BR45d/m9ZC882gG+6B71COWwc+Rz1MC7inyiEjvC3fUlJ7zSXw5qKYP9/ZeXsDdFXQBT7yuaEca7TQ+4PC"
        "6XzQ+KtKz1O/lOHmSL8TWDyf7+IKO/yWorO432BP7pey9sZ7yLPxAv6pj8BHGj8Cb+j0C4k/37+DzndAty+PH+Nnfqp6FGjd"
        "AD+VITf/Q/pgAfwG3JoC74jSj/Nd/v5SRntbfIqRaCficpZPg09Bxg/AzSveA4QKp3n2tgAfMSln/rh7wEVv8Xz/7lRRzngP"
        "+fvM+XC/TYAvgZs+cL8O/DTK6mm+Ag9C1OPe+CG/k//xAerbdtCeGsqx/i20/QzeJbhlyN1v7Gue/L/YTkXvl5CrWwqXkK3S"
        "//BP2wDdiunIa4Ory1kiH9NbYp+ZAN9r/AS8ta1oPgNy9XD5LL+HRdDVUA+rvNTydxV6kxHub5bL6HFuWjHwSOF0XnaXWu9e"
        "zc5d45f/+Zyf+kecAmFk3s/ZT7Tyc0/jJ1L4n1fO8XkeboCrRJw+1OkfcTz7WZw/U+TO9wj5CBv5GLab5fOZ8nqg+BMNka0b"
        "FarAJP8f7nM55GcE5WRB97z3LDggpc+1/TIvb88L11kbHE/ML4yHntHahweKk/T4/TIrx9vWbnFZdKvrxXB7mphF0kleONZa"
        "txpwnGvKazc4tfbxdinPttbe387M6nG22xZ+/paVXt0u3Ry2cbq9rvytEa/G67/SVUV/U7hMRqvjpJFcZJnHhalixhsao/oz"
        "TQ67TYbpJRr4YWs3qOi4QnGFvqej6LJwB+TYBjSPdv9IR/T026wUrxYU643qhNhNBaO1K35PKB69lB8kJv92CuMux2i7tj4k"
        "/Y7SaRvyR5v2s33/QjHGp6X6ZVzqX55jCbV2FPcnuszdK7VlPZd8RWtX/V64/UtcqA5ao1C2OfySGMWsP0+GVfTHeBQX5rvt"
        "ejGKt5IHuUB74A7kOC7eH7HquJ3ZbzO3/iF/20yGfnFSrK/GO/82kWfQo77Z73J8Jt/PaVWMocH9d56yX/ScV/NkF2/H+8F+"
        "VJpQTKWt8f/4n4o/PVfrUgeTNbAuf0fq1LFNVCiMhoGoKRzbZKzjMP8KQYi4xGrhjvHjXAVDNP4I2fijdBVKZ/Mzx+DjnG0u"
        "/NZahYqw0Sg31VEUk1yQ3ugRt/3Peqr9xMzfQeeiQ7bbFQ6HbvwI/RllATyMnQ6prLvCMRDH6Dlko8K53n6+5bn3MpW3LD6o"
        "qePOCnT+I26FrgL/92EEf4y6/RRzRn43TD3+Hscp/j/svdt220a2KPqeMfIP1UjcAtskdfElidxMh5ZoW21ZVEQ67hxZiwsi"
        "IQkRCTAAKFmdzhhnnG9Y++08ntdzedvv+1P2l5x5qSpUFQCScpxePcbaWqtjAqjrrFnzVrPmPDB7N3JPGrltxhXj5ctcvWKc"
        "r+1xclIdd5zTynGad0ZkEp3vK8b71+/1eJ/fVoyTPeLccf7ojPPIGedDK0+oM954BVz/XjnOAq7dqnG+uTbG6eZAf5444/3e"
        "Hq/MJ+OMc47jfJHVjvNJ194qqoChv49rK/e7VXB9/DXt7J4a59AZZ1Y1zkeUHOrxfmVeYKPLb4oU43fFvkkOqJ/Liq3M+/K5"
        "ftZwf36LoV6eV9App3fOw1LQFfqbYHz2ngUzCwqcSsOhU0c/fVCFiE49v7SBv4fRh4vTfz1e6meP44B/363rMrHH+ZzytOff"
        "31rwK6EcjZPGsV+C/CEJU7e1lTlfkAPCPbWINeN8/kqP0yhIyY977rrb2XUJhHShzZnP8WXVZnxu0F0pkhrUobtP4+x/X8nj"
        "zPFeVo33DcY93//rX+vGeV41zpdH7yh/fBWemr2/zJ6X99V+8jXlfdH7P3Lo/9Ni/Yu/gynd0+zVLeFPXR5nJeQP/zpBmIXf"
        "18CV88n91cV8jJa36On9P3Xo6rg8TkODzscqSXfleGfdin314nILtnjB/znFV7GvXj+uwNPnd2il3emOq+eux7f3M/4mrmVA"
        "8W4faArvX+L/rx3+f3NZsf69v1/YOGjNvSh8mFSt/yWmxXlTrH9qw9X8WfzdHH2NLR10JeqEBlE0e99z6JscLxoPnj7/fqmI"
        "5G7374++73Xvbnt1dKoDfTY++2zY7x++PhiOBid7oiPSjY2NL/6wucjSzfMo3gzjGzG/y6+S+NHnn30hWn9qiXEyieLLXbHI"
        "L1pf45vPP0s9z/v8s84n/vscIJJMFqM8SabXUd6e3wnxP/67EEf91wdd0e3vP9rePnot/CcvH+20uk1x8lWDC3QPD1sHR63+"
        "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"
        "hyOkZTirEUuKIH6g74TB6Y1r1T5/Qzd941I1Pv67cycb71//O0qWs4LJY+SFjrow2s5Be48lDoLIKRfwZlUJdhTafirdlWhA"
        "xXIBS9l+qq5d3qIvlfUdsJmbO4Vmzhrs5iMXIx7rG4V+cZ+wDbNHp6WGvK3YRihEN6zB0QVIbe8kqx+8bS/meF3FhwFgh/iG"
        "jkqiv+uzu/H1iD1UOqy5ERQfSu8segNdqKKIB84ekWulB+GrBvVMm+qyZPv49d5g+2b7iUZmJbw7K/YgwzWTWqrU72go47wB"
        "zVlvrhuNT8MfdNwTIfnDF8K3osq053e7ZOPUMRb4QpobAkVFIGko193+ZOEn5+isXhwZArEBuhTloxEoT9MLPmKQRjjDumeb"
        "8TQjlxcOTZ6CrbRRmDCNdYWAASSLyRNaOpxaWFpKvbqVdjafRsDj0e6DzP20tX2m3kEL+oxON4KDhgboH+jZEUKcwlqj7hTK"
        "tVlJGvQMcyPejXIaKUzw8pfzPTPlrQGvme/OPWuz1ANlDSHP+HwFHASImNpJvzgi7luYXquLAXFA8vK9N8nfo+k02HzS3tKX"
        "9sXRUGxvtbeeCXjx9PEz8eHp44YrKzt/Xnc+n4bvwvPXUb755NFX7UdPhf/61fDNYZODVrwMx9fJylb2roC5hpvbj7bbW/h/"
        "YhBcBGkkW9QX0Ipex0j/6XYg2tXZJ38TZT72lNyknd0Uf9r8kyuVev0U9PoY6mocckuchHjElppFSO41m/rVXSCmNPoOtY0B"
        "SJWrP2XRxLh3rfcc4IPcb7Mwv0omTbpNBBP60/WtuZswVkeHvtGZPF5SzfIgzTP0F+FzNa/Bgp85F74DqF2+b9HDQnru+J7E"
        "UthOJvo2assHU1B8YMSTKMUILFCvRjKXmCpx3VczgznIiVkgIAl+HRikih4Q1CrKLvOYl0PDzkj0yOTx3Pr+7SwCnyxiBJQU"
        "gh/wae23fFv6gdTl/zroH+2KB6m3MrwQsBN7HtZhIz7iGE93H21tnTUssJFuJsEGFOM8yULrPBD/ftIAIxh7x/3BkGzL91fs"
        "ylqdJrLmDqFmoNefTuXJpkFopdmONw8U4OfX4Z1ZqFDh5JnCTyXVjk4it2q3pazAz1zY89zDRQSXe32h8KpV80iuhWHL7DzA"
        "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"
        "fwPSInb4"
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
EMBED_VERSION = "f563515d0c8b"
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
