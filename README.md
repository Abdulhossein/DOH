# DoH — DNS over HTTPS providers

A maintained list of public DNS-over-HTTPS (DoH) resolvers, checked monthly with the standard RFC 8484 wireformat. Providers are only removed after **20 consecutive failed monthly checks** (20 months), and removed providers are kept in [`data/archived-providers.json`](data/archived-providers.json).

**Last checked:** 2026-12-20 · **Working:** 163 · **Failing:** 496 · **Archived:** 0

## Recommended providers

Well-known operators, verified live at each check. `DoT` is the hostname for Android Private DNS / DNS-over-TLS.

| Provider | DoH URL | DoT hostname | Filtering | Logging | Operator | Status |
|:---|:---|:---|:---|:---|:---|:---:|
| Cloudflare | https://cloudflare-dns.com/dns-query | `one.one.one.one` | None | No logs (audited) | Cloudflare (US) | ✅ 40 ms |
| Cloudflare Malware | https://security.cloudflare-dns.com/dns-query | `security.cloudflare-dns.com` | Malware | No logs (audited) | Cloudflare (US) | ✅ 67 ms |
| Cloudflare Family | https://family.cloudflare-dns.com/dns-query | `family.cloudflare-dns.com` | Malware + adult | No logs (audited) | Cloudflare (US) | ✅ 50 ms |
| Google | https://dns.google/dns-query | `dns.google` | None | Temporary, anonymized | Google (US) | ✅ 79 ms |
| Quad9 | https://dns.quad9.net/dns-query | `dns.quad9.net` | Malware | No personal data | Quad9 Foundation (CH) | ❌ |
| Quad9 Unfiltered | https://dns10.quad9.net/dns-query | `dns10.quad9.net` | None | No personal data | Quad9 Foundation (CH) | ❌ |
| Quad9 ECS | https://dns11.quad9.net/dns-query | `dns11.quad9.net` | Malware + ECS | No personal data | Quad9 Foundation (CH) | ❌ |
| AdGuard | https://dns.adguard-dns.com/dns-query | `dns.adguard-dns.com` | Ads + tracking | No logs | AdGuard (CY) | ✅ 312 ms |
| AdGuard Unfiltered | https://unfiltered.adguard-dns.com/dns-query | `unfiltered.adguard-dns.com` | None | No logs | AdGuard (CY) | ✅ 295 ms |
| AdGuard Family | https://family.adguard-dns.com/dns-query | `family.adguard-dns.com` | Ads + adult | No logs | AdGuard (CY) | ✅ 325 ms |
| NextDNS | https://dns.nextdns.io | `dns.nextdns.io` | Configurable | Configurable | NextDNS (US) | ✅ 120 ms |
| Mullvad | https://dns.mullvad.net/dns-query | `dns.mullvad.net` | None | No logs | Mullvad (SE) | ❌ |
| Mullvad AdBlock | https://adblock.dns.mullvad.net/dns-query | `adblock.dns.mullvad.net` | Ads + tracking | No logs | Mullvad (SE) | ❌ |
| Control D Unfiltered | https://freedns.controld.com/p0 | `p0.freedns.controld.com` | None | No logs | Control D (CA) | ✅ 95 ms |
| Control D Malware | https://freedns.controld.com/p1 | `p1.freedns.controld.com` | Malware | No logs | Control D (CA) | ✅ 41 ms |
| Control D Ads+Malware | https://freedns.controld.com/p2 | `p2.freedns.controld.com` | Ads + malware | No logs | Control D (CA) | ✅ 43 ms |
| CleanBrowsing Family | https://doh.cleanbrowsing.org/doh/family-filter/ | `family-filter-dns.cleanbrowsing.org` | Adult + malware | No logs | CleanBrowsing (US) | ✅ 83 ms |
| CleanBrowsing Adult | https://doh.cleanbrowsing.org/doh/adult-filter/ | `adult-filter-dns.cleanbrowsing.org` | Adult | No logs | CleanBrowsing (US) | ✅ 99 ms |
| CleanBrowsing Security | https://doh.cleanbrowsing.org/doh/security-filter/ | `security-filter-dns.cleanbrowsing.org` | Malware | No logs | CleanBrowsing (US) | ✅ 172 ms |
| OpenDNS | https://doh.opendns.com/dns-query | — | None | Logs kept | Cisco (US) | ✅ 69 ms |
| Yandex | https://common.dot.dns.yandex.net/dns-query | `common.dot.dns.yandex.net` | None | Logs kept | Yandex (RU) | ❌ |
| Yandex Safe | https://safe.dot.dns.yandex.net/dns-query | `safe.dot.dns.yandex.net` | Malware + adult | Logs kept | Yandex (RU) | ❌ |
| AliDNS | https://dns.alidns.com/dns-query | `dns.alidns.com` | None | — | Alibaba (CN) | ✅ 276 ms |
| DNSPod (Tencent) | https://doh.pub/dns-query | `dot.pub` | None | — | Tencent (CN) | ✅ 390 ms |
| 360 Secure DNS | https://doh.360.cn/dns-query | — | Malware | — | Qihoo 360 (CN) | ✅ 983 ms |
| LibreDNS | https://doh.libredns.gr/dns-query | `dot.libredns.gr` | Ads | No logs | LibreDNS (GR) | ✅ 534 ms |
| Digitale Gesellschaft | https://dns.digitale-gesellschaft.ch/dns-query | `dns.digitale-gesellschaft.ch` | None | No logs | Digitale Gesellschaft (CH) | ❌ |
| Applied Privacy (FFMUC) | https://doh.ffmuc.net/dns-query | `dot.ffmuc.net` | None | No logs | FFMUC (DE) | ✅ 414 ms |
| dns.sb | https://doh.dns.sb/dns-query | `dot.sb` | None | No logs | dns.sb | ✅ 1918 ms |
| RethinkDNS Basic | https://basic.rethinkdns.com/dns-query | — | Configurable | No logs | RethinkDNS | ✅ 85 ms |
| CZ.NIC ODVR | https://odvr.nic.cz/doh | `odvr.nic.cz` | None (DNSSEC validating) | — | CZ.NIC (CZ) | ❌ |
| Tiarap | https://doh.tiarap.org/dns-query | — | Ads | — | Tiarap | ✅ 336 ms |
| Seby | https://doh.seby.io/dns-query | `dot.seby.io` | Ads | — | Seby | ✅ 646 ms |
| IIJ (Japan) | https://public.dns.iij.jp/dns-query | `public.dns.iij.jp` | None | — | IIJ (JP) | ✅ 722 ms |
| CIRA Canadian Shield | https://private.canadianshield.cira.ca/dns-query | `private.canadianshield.cira.ca` | None | No personal data | CIRA (CA) | ❌ |
| CIRA Protected | https://protected.canadianshield.cira.ca/dns-query | `protected.canadianshield.cira.ca` | Malware | No personal data | CIRA (CA) | ❌ |
| CIRA Family | https://family.canadianshield.cira.ca/dns-query | `family.canadianshield.cira.ca` | Malware + adult | No personal data | CIRA (CA) | ❌ |
| SafeDNS | https://doh.safedns.com/dns-query | — | Configurable | — | SafeDNS | ✅ 148 ms |
| Foundation for Applied Privacy | https://doh.applied-privacy.net/query | `dot.applied-privacy.net` | None | No logs | Applied Privacy (AT) | ❌ |
| UncensoredDNS | https://anycast.uncensoreddns.org/dns-query | `anycast.uncensoreddns.org` | None | No logs | UncensoredDNS (DK) | ❌ |
| DNS4EU Unfiltered | https://unfiltered.joindns4.eu/dns-query | `unfiltered.joindns4.eu` | None | No personal data | DNS4EU (EU) | ❌ |
| DNS4EU Protective | https://protective.joindns4.eu/dns-query | `protective.joindns4.eu` | Malware | No personal data | DNS4EU (EU) | ❌ |
| DNS4EU Child | https://child.joindns4.eu/dns-query | `child.joindns4.eu` | Malware + adult | No personal data | DNS4EU (EU) | ❌ |
| dns0.eu | https://dns0.eu/dns-query | `dns0.eu` | Malware | No logs | dns0.eu (FR) | ❌ |
| dns0.eu Zero | https://zero.dns0.eu/dns-query | `zero.dns0.eu` | Malware (strict) | No logs | dns0.eu (FR) | ❌ |
| dns0.eu Kids | https://kids.dns0.eu/dns-query | `kids.dns0.eu` | Malware + adult | No logs | dns0.eu (FR) | ❌ |

## Quick setup

- **Android:** Settings → Network → Private DNS → enter a DoT hostname from the table above (e.g. `dns.adguard-dns.com` for ad blocking, `one.one.one.one` for no filtering).
- **Firefox:** Settings → Privacy & Security → DNS over HTTPS → Custom → paste a DoH URL.
- **Chrome/Edge:** Settings → Privacy → Security → Use secure DNS → Custom → paste a DoH URL.
- **Windows 11:** Settings → Network → DNS server assignment → Manual → enter the provider's IP and its DoH URL as the template.

## All providers

<details><summary>659 endpoints (163 working)</summary>

| Host | Base URL | Status | Latency | Consecutive failures |
|:---|:---|:---:|---:|---:|
| 8888.google | https://8888.google/dns-query | ✅ | 165 ms | 0 |
| abel.waringer-atg.de | https://abel.waringer-atg.de/dns-query | ✅ | 623 ms | 0 |
| ada.openbld.net | https://ada.openbld.net/dns-query | ✅ | 310 ms | 0 |
| adb-home.xaoimoon.fr | https://adb-home.xaoimoon.fr/dns-query | ✅ | 564 ms | 0 |
| adguard.haneulo.com | https://adguard.haneulo.com/dns-query | ✅ | 543 ms | 0 |
| adguard.meddy94.de | https://adguard.meddy94.de/dns-query | ✅ | 579 ms | 0 |
| adl.adfilter.net | https://adl.adfilter.net/dns-query | ✅ | 735 ms | 0 |
| ag.ssrahul96.xyz | https://ag.ssrahul96.xyz/dns-query | ✅ | 1068 ms | 0 |
| ant.dns.qwer.pw | https://ant.dns.qwer.pw/dns-query | ✅ | 541 ms | 0 |
| arashi.eu.org | https://arashi.eu.org/dns-query | ✅ | 343 ms | 0 |
| au01.dns4me.net | https://au01.dns4me.net | ✅ | 621 ms | 0 |
| basic.rethinkdns.com | https://basic.rethinkdns.com/dns-query | ✅ | 85 ms | 0 |
| blackhole.myon.lu | https://blackhole.myon.lu/dns-query | ✅ | 3097 ms | 0 |
| block.abstergo.it | https://block.abstergo.it/dns-query | ✅ | 590 ms | 0 |
| ca01.dns4me.net | https://ca01.dns4me.net | ✅ | 191 ms | 0 |
| ca02.dns4me.net | https://ca02.dns4me.net | ✅ | 192 ms | 0 |
| cloud.tezoi.com | https://cloud.tezoi.com/dns-query | ✅ | 566 ms | 0 |
| cloudflare-dns.com | https://cloudflare-dns.com/dns-query | ✅ | 40 ms | 0 |
| d.apemlegit.my.id | https://d.apemlegit.my.id/dns-query | ✅ | 919 ms | 0 |
| d.toairs.com | https://d.toairs.com/dns-query | ✅ | 542 ms | 0 |
| dns.23-4.cn | https://dns.23-4.cn/dns-query | ✅ | 1357 ms | 0 |
| dns.7sec.com.br | https://dns.7sec.com.br/dns-query/ | ✅ | 528 ms | 0 |
| dns.7vpn.com | https://dns.7vpn.com/dns-query | ✅ | 368 ms | 0 |
| dns.adguard-dns.com | https://dns.adguard-dns.com/dns-query | ✅ | 312 ms | 0 |
| dns.alidns.com | https://dns.alidns.com/dns-query | ✅ | 276 ms | 0 |
| dns.andrewnw.xyz | https://dns.andrewnw.xyz/dns-query | ✅ | 551 ms | 0 |
| dns.artikel10.org | https://dns.artikel10.org/dns-query | ✅ | 778 ms | 0 |
| dns.bebasid.com | https://dns.bebasid.com/dns-query | ✅ | 716 ms | 0 |
| dns.belnet.be | https://dns.belnet.be/dns-query | ✅ | 1037 ms | 0 |
| dns.brahma.world | https://dns.brahma.world/dns-query | ✅ | 429 ms | 0 |
| dns.chenu.ch | https://dns.chenu.ch/dns-query | ✅ | 818 ms | 0 |
| dns.comss.one | https://dns.comss.one/dns-query | ✅ | 503 ms | 0 |
| dns.d94.xyz | https://dns.d94.xyz/dns-query | ✅ | 1014 ms | 0 |
| dns.digitalsize.net | https://dns.digitalsize.net/dns-query | ✅ | 680 ms | 0 |
| dns.doh.best | https://dns.doh.best/dns-query | ✅ | 696 ms | 0 |
| dns.edison42.dev | https://dns.edison42.dev/dns-query | ✅ | 670 ms | 0 |
| dns.elemental.software | https://dns.elemental.software/dns-query | ✅ | 307 ms | 0 |
| dns.extrawdw.net | https://dns.extrawdw.net/dns-query | ✅ | 189 ms | 0 |
| dns.fancyorg.at | https://dns.fancyorg.at/dns-query | ✅ | 662 ms | 0 |
| dns.froth.zone | https://dns.froth.zone/dns-query | ✅ | 652 ms | 0 |
| dns.google | https://dns.google/dns-query | ✅ | 79 ms | 0 |
| dns.hahnjo.de | https://dns.hahnjo.de/dns-query | ✅ | 520 ms | 0 |
| dns.hinet.net | https://dns.hinet.net/dns-query | ✅ | 680 ms | 0 |
| dns.hostux.net | https://dns.hostux.net/ads | ✅ | 563 ms | 0 |
| dns.hostux.net | https://dns.hostux.net/dns-query | ✅ | 501 ms | 0 |
| dns.imaicool.com | https://dns.imaicool.com/dns-query | ✅ | 838 ms | 0 |
| dns.jinwoo.dev | https://dns.jinwoo.dev/dns-query | ✅ | 539 ms | 0 |
| dns.jstockley.com | https://dns.jstockley.com/dns-query | ✅ | 178 ms | 0 |
| dns.kamilszczepanski.com | https://dns.kamilszczepanski.com/dns-query | ✅ | 474 ms | 0 |
| dns.kernel-error.de | https://dns.kernel-error.de/dns-query | ✅ | 536 ms | 0 |
| dns.kescher.at | https://dns.kescher.at/dns-query | ✅ | 524 ms | 0 |
| dns.maolaohei.xyz | https://dns.maolaohei.xyz/dns-query | ✅ | 908 ms | 0 |
| dns.mikeliu.org | https://dns.mikeliu.org/dns-query | ✅ | 194 ms | 0 |
| dns.nas-server.ru | https://dns.nas-server.ru/dns-query | ✅ | 788 ms | 0 |
| dns.nextdns.io | https://dns.nextdns.io | ✅ | 120 ms | 0 |
| dns.nguyendn.com | https://dns.nguyendn.com/dns-query | ✅ | 1242 ms | 0 |
| dns.njal.la | https://dns.njal.la/dns-query | ✅ | 819 ms | 0 |
| dns.novali.date | https://dns.novali.date/dns-query | ✅ | 345 ms | 0 |
| dns.nullgate.net | https://dns.nullgate.net/dns-query | ✅ | 1015 ms | 0 |
| dns.ofdoom.net | https://dns.ofdoom.net/dns-query | ✅ | 212 ms | 0 |
| dns.paesa.es | https://dns.paesa.es/dns-query | ✅ | 209 ms | 0 |
| dns.panszelescik.pl | https://dns.panszelescik.pl/dns-query | ✅ | 640 ms | 0 |
| dns.rin.sh | https://dns.rin.sh/dns-query | ✅ | 479 ms | 0 |
| dns.rotunneling.net | https://dns.rotunneling.net/dns-query/public | ✅ | 472 ms | 0 |
| dns.sev.monster | https://dns.sev.monster/dns-query | ✅ | 259 ms | 0 |
| dns.shecan.ir | https://dns.shecan.ir/dns-query | ✅ | 1040 ms | 0 |
| dns.silen.org | https://dns.silen.org/dns-query | ✅ | 514 ms | 0 |
| dns.skrep.eu | https://dns.skrep.eu/dns-query | ✅ | 572 ms | 0 |
| dns.slinkyman.net | https://dns.slinkyman.net/dns-query | ✅ | 714 ms | 0 |
| dns.startupstack.tech | https://dns.startupstack.tech/dns-query | ✅ | 237 ms | 0 |
| dns.syaifullah.com | https://dns.syaifullah.com/dns-query | ✅ | 684 ms | 0 |
| dns.tipsy.coffee | https://dns.tipsy.coffee/dns-query | ✅ | 908 ms | 0 |
| dns.tls-data.de | https://dns.tls-data.de/dns-query | ✅ | 761 ms | 0 |
| dns.twnic.tw | https://dns.twnic.tw/dns-query | ✅ | 822 ms | 0 |
| dns.vinnyp.xyz | https://dns.vinnyp.xyz/dns-query | ✅ | 183 ms | 0 |
| dns01.flm9.net | https://dns01.flm9.net/dns-query | ✅ | 594 ms | 0 |
| dnsforge.de | https://dnsforge.de/dns-query | ✅ | 627 ms | 0 |
| dnslow.me | https://dnslow.me/dns-query | ✅ | 518 ms | 0 |
| dog.dns.qwer.pw | https://dog.dns.qwer.pw/dns-query | ✅ | 547 ms | 0 |
| doh-2.seby.io | https://doh-2.seby.io/dns-query | ✅ | 601 ms | 0 |
| doh.360.cn | https://doh.360.cn/dns-query | ✅ | 983 ms | 0 |
| doh.beauty | https://doh.beauty/dns-query | ✅ | 943 ms | 0 |
| doh.boje8.me | https://doh.boje8.me/dns-query | ✅ | 1011 ms | 0 |
| doh.buzz | https://doh.buzz/dns-query | ✅ | 1011 ms | 0 |
| doh.cleanbrowsing.org | https://doh.cleanbrowsing.org/doh/adult-filter/ | ✅ | 99 ms | 0 |
| doh.cleanbrowsing.org | https://doh.cleanbrowsing.org/doh/family-filter/ | ✅ | 83 ms | 0 |
| doh.cleanbrowsing.org | https://doh.cleanbrowsing.org/doh/security-filter/ | ✅ | 172 ms | 0 |
| doh.crypto.sx | https://doh.crypto.sx/dns-query | ✅ | 488 ms | 0 |
| doh.datahata.by | https://doh.datahata.by/dns-query | ✅ | 952 ms | 0 |
| doh.disconnect.app | https://doh.disconnect.app/dns-query | ✅ | 130 ms | 0 |
| doh.dns.sb | https://doh.dns.sb/dns-query | ✅ | 1918 ms | 0 |
| doh.familyshield.opendns.com | https://doh.familyshield.opendns.com/dns-query | ✅ | 109 ms | 0 |
| doh.ffmuc.net | https://doh.ffmuc.net/dns-query | ✅ | 414 ms | 0 |
| doh.futa.gg | https://doh.futa.gg/dns-query | ✅ | 703 ms | 0 |
| doh.lacontrevoie.fr | https://doh.lacontrevoie.fr/dns-query | ✅ | 516 ms | 0 |
| doh.libredns.gr | https://doh.libredns.gr/dns-query | ✅ | 534 ms | 0 |
| doh.luigi.nexific.it | https://doh.luigi.nexific.it/dns-query | ✅ | 553 ms | 0 |
| doh.niyawe.de | https://doh.niyawe.de/dns-query | ✅ | 869 ms | 0 |
| doh.opendns.com | https://doh.opendns.com/dns-query | ✅ | 69 ms | 0 |
| doh.pub | https://doh.pub/dns-query | ✅ | 390 ms | 0 |
| doh.rezhajul.io | https://doh.rezhajul.io/dns-query | ✅ | 667 ms | 0 |
| doh.safedns.com | https://doh.safedns.com/dns-query | ✅ | 148 ms | 0 |
| doh.safesurfer.io | https://doh.safesurfer.io/dns-query | ✅ | 151 ms | 0 |
| doh.sb | https://doh.sb/dns-query | ✅ | 1271 ms | 0 |
| doh.seby.io | https://doh.seby.io/dns-query | ✅ | 646 ms | 0 |
| doh.tiar.app | https://doh.tiar.app/dns-query | ✅ | 619 ms | 0 |
| doh.tiarap.org | https://doh.tiarap.org/dns-query | ✅ | 336 ms | 0 |
| doh.xcom.pro | https://doh.xcom.pro/dns-query | ✅ | 523 ms | 0 |
| doh003.280blocker.net | https://doh003.280blocker.net/dns-query | ✅ | 581 ms | 0 |
| doh1.b-cdn.net | https://doh1.b-cdn.net/dns-query | ✅ | 246 ms | 0 |
| doth.huque.com | https://doth.huque.com/dns-query | ✅ | 230 ms | 0 |
| dukun.de | https://dukun.de/dns-query | ✅ | 551 ms | 0 |
| externalmobiel.lekdijk.online | https://externalmobiel.lekdijk.online/dns-query | ✅ | 805 ms | 0 |
| family.adguard-dns.com | https://family.adguard-dns.com/dns-query | ✅ | 325 ms | 0 |
| family.cloudflare-dns.com | https://family.cloudflare-dns.com/dns-query | ✅ | 50 ms | 0 |
| free.shecan.ir | https://free.shecan.ir/dns-query | ✅ | 1045 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/family | ✅ | 120 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/p0 | ✅ | 95 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/p1 | ✅ | 41 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/p2 | ✅ | 43 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/p3 | ✅ | 55 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/x-oisd | ✅ | 57 ms | 0 |
| frog.dns.qwer.pw | https://frog.dns.qwer.pw/dns-query | ✅ | 510 ms | 0 |
| hitian.me | https://hitian.me/dns-query | ✅ | 184 ms | 0 |
| ibuki.cgnat.net | https://ibuki.cgnat.net/dns-query | ✅ | 507 ms | 0 |
| jackyes.ovh | https://jackyes.ovh/dns-query | ✅ | 515 ms | 0 |
| lastentarvike.fi | https://lastentarvike.fi/dns-query | ✅ | 808 ms | 0 |
| link.altapo.ru | https://link.altapo.ru/dns-query | ✅ | 661 ms | 0 |
| lion.dns.qwer.pw | https://lion.dns.qwer.pw/dns-query | ✅ | 509 ms | 0 |
| lion.yazilimatolye.com | https://lion.yazilimatolye.com/dns-query | ✅ | 921 ms | 0 |
| mailer.amlegion.org | https://mailer.amlegion.org/dns-query | ✅ | 222 ms | 0 |
| masters-of-cloud.de | https://masters-of-cloud.de/dns-query | ✅ | 1000 ms | 0 |
| mozilla.cloudflare-dns.com | https://mozilla.cloudflare-dns.com/dns-query | ✅ | 47 ms | 0 |
| ns.00dani.me | https://ns.00dani.me/dns-query | ✅ | 222 ms | 0 |
| nz01.dns4me.net | https://nz01.dns4me.net | ✅ | 607 ms | 0 |
| per.adfilter.net | https://per.adfilter.net/dns-query | ✅ | 692 ms | 0 |
| pihole.aws.ketan.dev | https://pihole.aws.ketan.dev/dns-query | ✅ | 1090 ms | 0 |
| pihole1.hoerli.net | https://pihole1.hoerli.net/dns-query | ✅ | 615 ms | 0 |
| pihole2.hoerli.net | https://pihole2.hoerli.net/dns-query | ✅ | 387 ms | 0 |
| privacy.plumedns.com | https://privacy.plumedns.com/dns-query | ✅ | 440 ms | 0 |
| public.dns.iij.jp | https://public.dns.iij.jp/dns-query | ✅ | 722 ms | 0 |
| qlf-doh.inria.fr | https://qlf-doh.inria.fr/dns-query | ✅ | 595 ms | 0 |
| resolver.rferee.dev | https://resolver.rferee.dev/dns-query/ | ✅ | 1305 ms | 0 |
| ric.openbld.net | https://ric.openbld.net/dns-query | ✅ | 471 ms | 0 |
| sa01.dns4me.net | https://sa01.dns4me.net | ✅ | 779 ms | 0 |
| safeservedns.com | https://safeservedns.com/dns-query | ✅ | 237 ms | 0 |
| securedns.vendorvista.xyz | https://securedns.vendorvista.xyz/dns-query | ✅ | 478 ms | 0 |
| security.cloudflare-dns.com | https://security.cloudflare-dns.com/dns-query | ✅ | 67 ms | 0 |
| sg01.dns4me.net | https://sg01.dns4me.net | ✅ | 674 ms | 0 |
| sitdns.com | https://sitdns.com/dns-query | ✅ | 929 ms | 0 |
| sky.rethinkdns.com | https://sky.rethinkdns.com/1 | ✅ | 87 ms | 0 |
| syd.adfilter.net | https://syd.adfilter.net/dns-query | ✅ | 543 ms | 0 |
| testaghome.meshkov.info | https://testaghome.meshkov.info/dns-query | ✅ | 653 ms | 0 |
| tiger.dns.qwer.pw | https://tiger.dns.qwer.pw/dns-query | ✅ | 520 ms | 0 |
| tor.vasi.li | https://tor.vasi.li/dns-query | ✅ | 258 ms | 0 |
| uk01.dns4me.net | https://uk01.dns4me.net | ✅ | 382 ms | 0 |
| unfiltered.adguard-dns.com | https://unfiltered.adguard-dns.com/dns-query | ✅ | 295 ms | 0 |
| us01.dns4me.net | https://us01.dns4me.net | ✅ | 232 ms | 0 |
| us02.dns4me.net | https://us02.dns4me.net | ✅ | 248 ms | 0 |
| us1.blissdns.net | https://us1.blissdns.net/dns-query | ✅ | 106 ms | 0 |
| www.c-dns.com | https://www.c-dns.com/dns-query | ✅ | 1016 ms | 0 |
| www.morbitzer.de | https://www.morbitzer.de/dns-query | ✅ | 843 ms | 0 |
| yovbak.com | https://yovbak.com/dns-query | ✅ | 438 ms | 0 |
| 0ms.run | https://0ms.run/dns-query | ❌ | — | 2 |
| 140.238.202.136.sslip.io | https://140.238.202.136.sslip.io/dns-query | ❌ | — | 2 |
| 1a.ns.ozer.im | https://1a.ns.ozer.im/dns-query | ❌ | — | 2 |
| aattwwss.duckdns.org | https://aattwwss.duckdns.org/dns-query | ❌ | — | 2 |
| adblock.dns.mullvad.net | https://adblock.dns.mullvad.net/dns-query | ❌ | — | 2 |
| adblock.doh.mullvad.net | https://adblock.doh.mullvad.net/dns-query | ❌ | — | 2 |
| addguard.greenet.id | https://addguard.greenet.id/dns-query | ❌ | — | 2 |
| adg.rokh.biz | https://adg.rokh.biz/dns-query | ❌ | — | 2 |
| adguard-dns.rouga.ch | https://adguard-dns.rouga.ch/dns-query | ❌ | — | 2 |
| adguard.agadez.net | https://adguard.agadez.net/dns-query | ❌ | — | 2 |
| adguard.avdkishore.dev | https://adguard.avdkishore.dev/dns-query | ❌ | — | 2 |
| adguard.ddns.network | https://adguard.ddns.network/dns-query | ❌ | — | 2 |
| adguard.dekonix.ru | https://adguard.dekonix.ru/dns-query | ❌ | — | 2 |
| adguard.depieri.net | https://adguard.depieri.net/dns-query | ❌ | — | 2 |
| adguard.dessoi.cloud | https://adguard.dessoi.cloud/dns-query | ❌ | — | 2 |
| adguard.ef67daisuki.club | https://adguard.ef67daisuki.club/dns-query | ❌ | — | 2 |
| adguard.fresh-waffles.online | https://adguard.fresh-waffles.online/dns-query | ❌ | — | 2 |
| adguard.gbrossi.com.br | https://adguard.gbrossi.com.br/dns-query | ❌ | — | 2 |
| adguard.ihatemy.live | https://adguard.ihatemy.live/dns-query | ❌ | — | 2 |
| adguard.jfchenier.ca | https://adguard.jfchenier.ca/dns-query | ❌ | — | 2 |
| adguard.konikoni428.com | https://adguard.konikoni428.com/dns-query | ❌ | — | 2 |
| adguard.kss.ovh | https://adguard.kss.ovh/dns-query | ❌ | — | 2 |
| adguard.lege.despagne.net | https://adguard.lege.despagne.net/dns-query | ❌ | — | 2 |
| adguard.rowdyengeesje.nl | https://adguard.rowdyengeesje.nl/dns-query | ❌ | — | 2 |
| adguard.shuting.idv.tw | https://adguard.shuting.idv.tw/dns-query | ❌ | — | 2 |
| adguard.spaceindex.net | https://adguard.spaceindex.net/dns-query | ❌ | — | 2 |
| adguard.spyrisk.fr | https://adguard.spyrisk.fr/dns-query | ❌ | — | 2 |
| adguard.yamamoto.ren | https://adguard.yamamoto.ren/dns-query | ❌ | — | 2 |
| adguard1.jsanagustin.net | https://adguard1.jsanagustin.net/dns-query | ❌ | — | 2 |
| adguard1.leadmon.net | https://adguard1.leadmon.net/dns-query | ❌ | — | 2 |
| adtec.aidentec.top | https://adtec.aidentec.top/dns-query | ❌ | — | 2 |
| ag.ff0x.ca | https://ag.ff0x.ca/dns-query | ❌ | — | 2 |
| agh.xinfeng16m.top | https://agh.xinfeng16m.top/dns-query | ❌ | — | 2 |
| ams.nl.agh-dns.net | https://ams.nl.agh-dns.net/dns-query | ❌ | — | 2 |
| anycast.uncensoreddns.org | https://anycast.uncensoreddns.org/dns-query | ❌ | — | 2 |
| apne1.dns.terumi.club | https://apne1.dns.terumi.club/dns-query | ❌ | — | 2 |
| area51.mywire.org | https://area51.mywire.org/dns-query | ❌ | — | 2 |
| armorrush.eu.org | https://armorrush.eu.org/dns-query | ❌ | — | 2 |
| au02.dns4me.net | https://au02.dns4me.net | ❌ | — | 2 |
| awan.ftp.sh | https://awan.ftp.sh/dns-query | ❌ | — | 2 |
| awan.ftp.sh | https://awan.ftp.sh/no-vice | ❌ | — | 2 |
| awan.ftp.sh | https://awan.ftp.sh/noporn-cl | ❌ | — | 2 |
| awan.ftp.sh | https://awan.ftp.sh/unblocked | ❌ | — | 2 |
| blitz.ahadns.com | https://blitz.ahadns.com | ❌ | — | 2 |
| blitz.ahadns.com | https://blitz.ahadns.com/1 | ❌ | — | 2 |
| blockerads.multimediaconcept.fr | https://blockerads.multimediaconcept.fr/dns-query | ❌ | — | 2 |
| bluemood.me | https://bluemood.me/dns-query | ❌ | — | 2 |
| bvo.giize.com | https://bvo.giize.com/dns-query | ❌ | — | 2 |
| chaos.altendorfme.com | https://chaos.altendorfme.com/dns-query | ❌ | — | 2 |
| chewbacca.meganerd.nl | https://chewbacca.meganerd.nl/dns-query | ❌ | — | 2 |
| child.joindns4.eu | https://child.joindns4.eu/dns-query | ❌ | — | 2 |
| clientdns3.softcom.net | https://clientdns3.softcom.net/dns-query | ❌ | — | 2 |
| cloud.samutz.com | https://cloud.samutz.com/dns-query | ❌ | — | 2 |
| cloudns.bosco.ovh | https://cloudns.bosco.ovh/dns-query | ❌ | — | 2 |
| cluster-0.gac.edu | https://cluster-0.gac.edu/dns-query | ❌ | — | 2 |
| cluster-1.gac.edu | https://cluster-1.gac.edu/dns-query | ❌ | — | 2 |
| common.dot.dns.yandex.net | https://common.dot.dns.yandex.net/dns-query | ❌ | — | 2 |
| cossxiu.ga | https://cossxiu.ga/dns-query | ❌ | — | 2 |
| cvt-ic-us-adns-001.clearviewtechnology.net | https://cvt-ic-us-adns-001.clearviewtechnology.net/dns-query | ❌ | — | 2 |
| darkness.is.my.waifu.cz | https://darkness.is.my.waifu.cz/dns-query | ❌ | — | 2 |
| dart.kpsn.org | https://dart.kpsn.org/dns-query | ❌ | — | 2 |
| darya.persiannit.net | https://darya.persiannit.net/dns-query | ❌ | — | 1 |
| de.teradns.org | https://de.teradns.org/dns-query | ❌ | — | 2 |
| dgca.myds.me | https://dgca.myds.me/dns-query | ❌ | — | 2 |
| dns-doh.dnsforfamily.com | https://dns-doh.dnsforfamily.com/dns-query | ❌ | — | 2 |
| dns-east.tylerwahl.com | https://dns-east.tylerwahl.com/dns-query | ❌ | — | 2 |
| dns-nyc.aaflalo.me | https://dns-nyc.aaflalo.me/dns-query | ❌ | — | 2 |
| dns-public.ibakerserver.pt | https://dns-public.ibakerserver.pt/dns-query | ❌ | — | 2 |
| dns-secondary.cloudnx.cloud | https://dns-secondary.cloudnx.cloud/dns-query | ❌ | — | 2 |
| dns.1.bsh4.com | https://dns.1.bsh4.com/dns-query | ❌ | — | 2 |
| dns.163.com | https://dns.163.com/dns-query | ❌ | — | 2 |
| dns.209.wf | https://dns.209.wf/dns-query | ❌ | — | 2 |
| dns.240527.xyz | https://dns.240527.xyz | ❌ | — | 2 |
| dns.360.com | https://dns.360.com/dns-query | ❌ | — | 2 |
| dns.4-the.win | https://dns.4-the.win/dns-query | ❌ | — | 2 |
| dns.51dns.com | https://dns.51dns.com/dns-query | ❌ | — | 2 |
| dns.52306.org | https://dns.52306.org/dns-query | ❌ | — | 2 |
| dns.5ososea.com | https://dns.5ososea.com/dns-query | ❌ | — | 2 |
| dns.aa.net.uk | https://dns.aa.net.uk/dns-query | ❌ | — | 2 |
| dns.aaronplayzgaming.com | https://dns.aaronplayzgaming.com/dns-query | ❌ | — | 2 |
| dns.adrianlam.com | https://dns.adrianlam.com/dns-query | ❌ | — | 2 |
| dns.african | https://dns.african/dns-query | ❌ | — | 2 |
| dns.akamai.com | https://dns.akamai.com/dns-query | ❌ | — | 2 |
| dns.aliyun.com | https://dns.aliyun.com/dns-query | ❌ | — | 2 |
| dns.almir1904.eu | https://dns.almir1904.eu/dns-query | ❌ | — | 2 |
| dns.antarctic | https://dns.antarctic/dns-query | ❌ | — | 2 |
| dns.anycast | https://dns.anycast/dns-query | ❌ | — | 2 |
| dns.apigw.online | https://dns.apigw.online/dns-query | ❌ | — | 2 |
| dns.arabic | https://dns.arabic/dns-query | ❌ | — | 2 |
| dns.arctic | https://dns.arctic/dns-query | ❌ | — | 2 |
| dns.arpa | https://dns.arpa/dns-query | ❌ | — | 2 |
| dns.ascii | https://dns.ascii/dns-query | ❌ | — | 2 |
| dns.asian | https://dns.asian/dns-query | ❌ | — | 2 |
| dns.atlantic | https://dns.atlantic/dns-query | ❌ | — | 2 |
| dns.att.com | https://dns.att.com/dns-query | ❌ | — | 2 |
| dns.authoritative | https://dns.authoritative/dns-query | ❌ | — | 2 |
| dns.aws.com | https://dns.aws.com/dns-query | ❌ | — | 2 |
| dns.azure.com | https://dns.azure.com/dns-query | ❌ | — | 2 |
| dns.b612.me | https://dns.b612.me/dns-query | ❌ | — | 2 |
| dns.backup | https://dns.backup/dns-query | ❌ | — | 2 |
| dns.baidu.com | https://dns.baidu.com/dns-query | ❌ | — | 2 |
| dns.bengali | https://dns.bengali/dns-query | ❌ | — | 2 |
| dns.benpro.fr | https://dns.benpro.fr/dns-query | ❌ | — | 2 |
| dns.binary | https://dns.binary/dns-query | ❌ | — | 2 |
| dns.bitdefender.net | https://dns.bitdefender.net/dns-query | ❌ | — | 2 |
| dns.blokada.org | https://dns.blokada.org/dns-query | ❌ | — | 2 |
| dns.bobstrecansky.com | https://dns.bobstrecansky.com/dns-query | ❌ | — | 2 |
| dns.broadcast | https://dns.broadcast/dns-query | ❌ | — | 2 |
| dns.bw.i81.ru | https://dns.bw.i81.ru/dns-query | ❌ | — | 2 |
| dns.cache | https://dns.cache/dns-query | ❌ | — | 2 |
| dns.carson-family.com | https://dns.carson-family.com/dns-query | ❌ | — | 2 |
| dns.cctv.com | https://dns.cctv.com/dns-query | ❌ | — | 2 |
| dns.centesimal | https://dns.centesimal/dns-query | ❌ | — | 2 |
| dns.china.cn | https://dns.china.cn/dns-query | ❌ | — | 2 |
| dns.china.com.cn | https://dns.china.com.cn/dns-query | ❌ | — | 2 |
| dns.china.com | https://dns.china.com/dns-query | ❌ | — | 2 |
| dns.china.org.cn | https://dns.china.org.cn/dns-query | ❌ | — | 2 |
| dns.china.org | https://dns.china.org/dns-query | ❌ | — | 2 |
| dns.chinadaily.com.cn | https://dns.chinadaily.com.cn/dns-query | ❌ | — | 2 |
| dns.chinagate.cn | https://dns.chinagate.cn/dns-query | ❌ | — | 2 |
| dns.chinagate | https://dns.chinagate/dns-query | ❌ | — | 2 |
| dns.chinese | https://dns.chinese/dns-query | ❌ | — | 2 |
| dns.chromeina.top | https://dns.chromeina.top/dns-query | ❌ | — | 1 |
| dns.circl.lu | https://dns.circl.lu/dns-query | ❌ | — | 2 |
| dns.cisco.com | https://dns.cisco.com/dns-query | ❌ | — | 2 |
| dns.clanless.ovh | https://dns.clanless.ovh/dns-query | ❌ | — | 2 |
| dns.cloudns.net | https://dns.cloudns.net/dns-query | ❌ | — | 2 |
| dns.cm.cn | https://dns.cm.cn/dns-query | ❌ | — | 2 |
| dns.cn | https://dns.cn/dns-query | ❌ | — | 2 |
| dns.cnr.cn | https://dns.cnr.cn/dns-query | ❌ | — | 2 |
| dns.com | https://dns.com/dns-query | ❌ | — | 2 |
| dns.comcast.net | https://dns.comcast.net/dns-query | ❌ | — | 2 |
| dns.comeonjames.club | https://dns.comeonjames.club/dns-query | ❌ | — | 2 |
| dns.cretu.xyz | https://dns.cretu.xyz/dns-query | ❌ | — | 2 |
| dns.cri.cn | https://dns.cri.cn/dns-query | ❌ | — | 2 |
| dns.crownor.com | https://dns.crownor.com/dns-query | ❌ | — | 2 |
| dns.cryptomize.com | https://dns.cryptomize.com/dns-query | ❌ | — | 2 |
| dns.cwlys.com | https://dns.cwlys.com/dns-query | ❌ | — | 2 |
| dns.cynthialabs.net | https://dns.cynthialabs.net/dns-query | ❌ | — | 2 |
| dns.cyol.com | https://dns.cyol.com/dns-query | ❌ | — | 2 |
| dns.cyrillic | https://dns.cyrillic/dns-query | ❌ | — | 2 |
| dns.d96.info | https://dns.d96.info/dns-query | ❌ | — | 2 |
| dns.daw.dev | https://dns.daw.dev/dns-query | ❌ | — | 2 |
| dns.decimal | https://dns.decimal/dns-query | ❌ | — | 2 |
| dns.decisivedevops.com | https://dns.decisivedevops.com/dns-query | ❌ | — | 2 |
| dns.decloudus.com | https://dns.decloudus.com/dns-query | ❌ | — | 2 |
| dns.denary | https://dns.denary/dns-query | ❌ | — | 2 |
| dns.devanagari | https://dns.devanagari/dns-query | ❌ | — | 2 |
| dns.dgea.fr | https://dns.dgea.fr/dns-query | ❌ | — | 2 |
| dns.digitale-gesellschaft.ch | https://dns.digitale-gesellschaft.ch/dns-query | ❌ | — | 2 |
| dns.digitalocean.com | https://dns.digitalocean.com/dns-query | ❌ | — | 2 |
| dns.dns | https://dns.dns/dns-query | ❌ | — | 2 |
| dns.dnshome.de | https://dns.dnshome.de/dns-query | ❌ | — | 2 |
| dns.dnspod.cn | https://dns.dnspod.cn/dns-query | ❌ | — | 2 |
| dns.dnspod.com | https://dns.dnspod.com/dns-query | ❌ | — | 2 |
| dns.dnssec | https://dns.dnssec/dns-query | ❌ | — | 2 |
| dns.dnsvps.com | https://dns.dnsvps.com/dns-query | ❌ | — | 2 |
| dns.dnswarden.com | https://dns.dnswarden.com/adblock | ❌ | — | 2 |
| dns.dnswarden.com | https://dns.dnswarden.com/adultfilter | ❌ | — | 2 |
| dns.dnswarden.com | https://dns.dnswarden.com/uncensored | ❌ | — | 2 |
| dns.doh | https://dns.doh/dns-query | ❌ | — | 2 |
| dns.dot | https://dns.dot/dns-query | ❌ | — | 2 |
| dns.dreamhost.com | https://dns.dreamhost.com/dns-query | ❌ | — | 2 |
| dns.duodecimal | https://dns.duodecimal/dns-query | ❌ | — | 2 |
| dns.dutchwhite.nl | https://dns.dutchwhite.nl/dns-query | ❌ | — | 2 |
| dns.ebner.tech | https://dns.ebner.tech/dns-query | ❌ | — | 2 |
| dns.ecns.cn | https://dns.ecns.cn/dns-query | ❌ | — | 2 |
| dns.edu | https://dns.edu/dns-query | ❌ | — | 2 |
| dns.ellichua.com | https://dns.ellichua.com/dns-query | ❌ | — | 2 |
| dns.emiliyan.com | https://dns.emiliyan.com/dns-query | ❌ | — | 2 |
| dns.european | https://dns.european/dns-query | ❌ | — | 2 |
| dns.faze.dev | https://dns.faze.dev/dns-query | ❌ | — | 2 |
| dns.filipccz.eu | https://dns.filipccz.eu/dns-query | ❌ | — | 2 |
| dns.flwagners.com | https://dns.flwagners.com/dns-query | ❌ | — | 2 |
| dns.forwarder | https://dns.forwarder/dns-query | ❌ | — | 2 |
| dns.foximao.cn | https://dns.foximao.cn/dns-query | ❌ | — | 2 |
| dns.gateway | https://dns.gateway/dns-query | ❌ | — | 2 |
| dns.gcp.com | https://dns.gcp.com/dns-query | ❌ | — | 2 |
| dns.glorydns.com | https://dns.glorydns.com/dns-query | ❌ | — | 1 |
| dns.gmw.cn | https://dns.gmw.cn/dns-query | ❌ | — | 2 |
| dns.gnb09.id | https://dns.gnb09.id/dns-query | ❌ | — | 2 |
| dns.godaddy.com | https://dns.godaddy.com/dns-query | ❌ | — | 2 |
| dns.goldplate.org | https://dns.goldplate.org/dns-query | ❌ | — | 2 |
| dns.gov | https://dns.gov/dns-query | ❌ | — | 2 |
| dns.greek | https://dns.greek/dns-query | ❌ | — | 2 |
| dns.hafidzradhival.my.id | https://dns.hafidzradhival.my.id/dns-query | ❌ | — | 2 |
| dns.hanahira.dev | https://dns.hanahira.dev::4433/dns-query | ❌ | — | 2 |
| dns.hangul | https://dns.hangul/dns-query | ❌ | — | 2 |
| dns.hanja | https://dns.hanja/dns-query | ❌ | — | 2 |
| dns.haoxuan.xyz | https://dns.haoxuan.xyz/dns-query | ❌ | — | 2 |
| dns.hebrew | https://dns.hebrew/dns-query | ❌ | — | 2 |
| dns.hetzner.com | https://dns.hetzner.com/dns-query | ❌ | — | 2 |
| dns.hexadecimal | https://dns.hexadecimal/dns-query | ❌ | — | 2 |
| dns.hiragana | https://dns.hiragana/dns-query | ❌ | — | 2 |
| dns.hk.china.com | https://dns.hk.china.com/dns-query | ❌ | — | 2 |
| dns.hk | https://dns.hk/dns-query | ❌ | — | 2 |
| dns.huanqiu.com | https://dns.huanqiu.com/dns-query | ❌ | — | 2 |
| dns.iamninja.ru | https://dns.iamninja.ru/dns-query | ❌ | — | 2 |
| dns.ibm.com | https://dns.ibm.com/dns-query | ❌ | — | 2 |
| dns.ifeng.com | https://dns.ifeng.com/dns-query | ❌ | — | 2 |
| dns.indian | https://dns.indian/dns-query | ❌ | — | 2 |
| dns.indust.me | https://dns.indust.me/dns-query | ❌ | — | 2 |
| dns.int | https://dns.int/dns-query | ❌ | — | 2 |
| dns.invisv.com | https://dns.invisv.com/dns-query | ❌ | — | 2 |
| dns.ipv6dns.com | https://dns.ipv6dns.com/dns-query | ❌ | — | 2 |
| dns.itdept.pro | https://dns.itdept.pro/dns-query | ❌ | — | 2 |
| dns.japanese | https://dns.japanese/dns-query | ❌ | — | 2 |
| dns.jd.com | https://dns.jd.com/dns-query | ❌ | — | 2 |
| dns.joaofidelix.com.br | https://dns.joaofidelix.com.br/dns-query | ❌ | — | 2 |
| dns.jucker.engineering | https://dns.jucker.engineering/dns-query | ❌ | — | 2 |
| dns.kanji | https://dns.kanji/dns-query | ❌ | — | 2 |
| dns.karl.one | https://dns.karl.one/dns-query | ❌ | — | 2 |
| dns.katakana | https://dns.katakana/dns-query | ❌ | — | 2 |
| dns.keweon.center | https://dns.keweon.center/dns-query | ❌ | — | 2 |
| dns.korean | https://dns.korean/dns-query | ❌ | — | 2 |
| dns.latin | https://dns.latin/dns-query | ❌ | — | 2 |
| dns.linkr.ninja | https://dns.linkr.ninja/dns-query | ❌ | — | 2 |
| dns.linode.com | https://dns.linode.com/dns-query | ❌ | — | 2 |
| dns.localhost | https://dns.localhost/dns-query | ❌ | — | 2 |
| dns.lsho.top | https://dns.lsho.top::444/dns-query | ❌ | — | 2 |
| dns.meeo.win | https://dns.meeo.win/dns-query | ❌ | — | 1 |
| dns.mil | https://dns.mil/dns-query | ❌ | — | 2 |
| dns.millesimal | https://dns.millesimal/dns-query | ❌ | — | 2 |
| dns.mipauns.com | https://dns.mipauns.com/dns-query | ❌ | — | 2 |
| dns.mirror | https://dns.mirror/dns-query | ❌ | — | 2 |
| dns.mo.china.com | https://dns.mo.china.com/dns-query | ❌ | — | 2 |
| dns.mo | https://dns.mo/dns-query | ❌ | — | 2 |
| dns.molinero.dev | https://dns.molinero.dev/dns-query | ❌ | — | 2 |
| dns.moonssif.com | https://dns.moonssif.com/dns-query | ❌ | — | 2 |
| dns.msxnet.ru | https://dns.msxnet.ru/dns-query | ❌ | — | 2 |
| dns.mullvad.net | https://dns.mullvad.net/dns-query | ❌ | — | 2 |
| dns.multicast | https://dns.multicast/dns-query | ❌ | — | 2 |
| dns.murgi.de | https://dns.murgi.de/dns-query | ❌ | — | 2 |
| dns.muxinghe.cn | https://dns.muxinghe.cn/dns-query | ❌ | — | 2 |
| dns.mzrme.cn | https://dns.mzrme.cn/dns-query | ❌ | — | 2 |
| dns.namecheap.com | https://dns.namecheap.com/dns-query | ❌ | — | 2 |
| dns.nameserver | https://dns.nameserver/dns-query | ❌ | — | 2 |
| dns.net | https://dns.net/dns-query | ❌ | — | 2 |
| dns.ngc7331.top | https://dns.ngc7331.top/dns-query | ❌ | — | 2 |
| dns.nhtsky.com | https://dns.nhtsky.com/dns-query | ❌ | — | 2 |
| dns.nonary | https://dns.nonary/dns-query | ❌ | — | 2 |
| dns.northamerican | https://dns.northamerican/dns-query | ❌ | — | 2 |
| dns.oceanic | https://dns.oceanic/dns-query | ❌ | — | 2 |
| dns.octal | https://dns.octal/dns-query | ❌ | — | 2 |
| dns.octonary | https://dns.octonary/dns-query | ❌ | — | 2 |
| dns.opnsource.com.au | https://dns.opnsource.com.au/dns-query | ❌ | — | 2 |
| dns.oracle.com | https://dns.oracle.com/dns-query | ❌ | — | 2 |
| dns.org | https://dns.org/dns-query | ❌ | — | 2 |
| dns.ovh.com | https://dns.ovh.com/dns-query | ❌ | — | 2 |
| dns.pacific | https://dns.pacific/dns-query | ❌ | — | 2 |
| dns.people.com.cn | https://dns.people.com.cn/dns-query | ❌ | — | 2 |
| dns.pinyin | https://dns.pinyin/dns-query | ❌ | — | 2 |
| dns.pirate.com | https://dns.pirate.com/dns-query | ❌ | — | 2 |
| dns.primary | https://dns.primary/dns-query | ❌ | — | 2 |
| dns.privado.ovh | https://dns.privado.ovh/dns-query | ❌ | — | 2 |
| dns.privilab.net | https://dns.privilab.net/dns-query | ❌ | — | 2 |
| dns.proxy | https://dns.proxy/dns-query | ❌ | — | 2 |
| dns.pub | https://dns.pub/dns-query | ❌ | — | 1 |
| dns.purbalinggakab.go.id | https://dns.purbalinggakab.go.id/dns-query | ❌ | — | 2 |
| dns.qq.com | https://dns.qq.com/dns-query | ❌ | — | 2 |
| dns.quad9.net | https://dns.quad9.net/dns-query | ❌ | — | 2 |
| dns.quaternary | https://dns.quaternary/dns-query | ❌ | — | 2 |
| dns.quinary | https://dns.quinary/dns-query | ❌ | — | 2 |
| dns.rackspace.com | https://dns.rackspace.com/dns-query | ❌ | — | 2 |
| dns.reckoningslug.name | https://dns.reckoningslug.name/dns-query | ❌ | — | 2 |
| dns.recursive | https://dns.recursive/dns-query | ❌ | — | 2 |
| dns.recursor | https://dns.recursor/dns-query | ❌ | — | 2 |
| dns.relay | https://dns.relay/dns-query | ❌ | — | 2 |
| dns.resolver | https://dns.resolver/dns-query | ❌ | — | 2 |
| dns.rkjha.com.np | https://dns.rkjha.com.np/dns-query | ❌ | — | 2 |
| dns.ronc.ru | https://dns.ronc.ru/dns-query | ❌ | — | 2 |
| dns.root | https://dns.root/dns-query | ❌ | — | 2 |
| dns.router | https://dns.router/dns-query | ❌ | — | 2 |
| dns.safeith.com | https://dns.safeith.com/dns-query | ❌ | — | 2 |
| dns.secondary | https://dns.secondary/dns-query | ❌ | — | 2 |
| dns.sellan.fr | https://dns.sellan.fr/dns-query | ❌ | — | 2 |
| dns.senary | https://dns.senary/dns-query | ❌ | — | 2 |
| dns.septenary | https://dns.septenary/dns-query | ❌ | — | 2 |
| dns.silentlybren.com | https://dns.silentlybren.com/dns-query | ❌ | — | 2 |
| dns.simplified | https://dns.simplified/dns-query | ❌ | — | 2 |
| dns.sina.com | https://dns.sina.com/dns-query | ❌ | — | 2 |
| dns.siry.de | https://dns.siry.de/dns-query | ❌ | — | 2 |
| dns.sohu.com | https://dns.sohu.com/dns-query | ❌ | — | 2 |
| dns.southamerican | https://dns.southamerican/dns-query | ❌ | — | 2 |
| dns.spil.co.id | https://dns.spil.co.id/dns-query | ❌ | — | 2 |
| dns.stvsk.ml | https://dns.stvsk.ml/dns-query | ❌ | — | 2 |
| dns.supercluster.io | https://dns.supercluster.io/dns-query | ❌ | — | 2 |
| dns.surfshark.com | https://dns.surfshark.com/dns-query | ❌ | — | 2 |
| dns.switch.ch | https://dns.switch.ch/dns-query | ❌ | — | 2 |
| dns.switch | https://dns.switch/dns-query | ❌ | — | 2 |
| dns.t53.de | https://dns.t53.de/dns-query | ❌ | — | 2 |
| dns.taiwan.cn | https://dns.taiwan.cn/dns-query | ❌ | — | 2 |
| dns.taiwan | https://dns.taiwan/dns-query | ❌ | — | 2 |
| dns.tamil | https://dns.tamil/dns-query | ❌ | — | 2 |
| dns.taobao.com | https://dns.taobao.com/dns-query | ❌ | — | 2 |
| dns.telekom.de | https://dns.telekom.de/dns-query | ❌ | — | 2 |
| dns.tencent.com | https://dns.tencent.com/dns-query | ❌ | — | 2 |
| dns.tertiary | https://dns.tertiary/dns-query | ❌ | — | 2 |
| dns.thai | https://dns.thai/dns-query | ❌ | — | 2 |
| dns.therifleman.name | https://dns.therifleman.name/dns-query | ❌ | — | 2 |
| dns.timochan.cn | https://dns.timochan.cn/dns-query | ❌ | — | 2 |
| dns.tracker.ink | https://dns.tracker.ink/dns-query | ❌ | — | 2 |
| dns.traditional | https://dns.traditional/dns-query | ❌ | — | 2 |
| dns.truong.fi | https://dns.truong.fi/dns-query | ❌ | — | 2 |
| dns.tw.china.com | https://dns.tw.china.com/dns-query | ❌ | — | 2 |
| dns.tw | https://dns.tw/dns-query | ❌ | — | 2 |
| dns.unicast | https://dns.unicast/dns-query | ❌ | — | 2 |
| dns.unicode | https://dns.unicode/dns-query | ❌ | — | 2 |
| dns.uplenk.com | https://dns.uplenk.com/dns-query | ❌ | — | 2 |
| dns.verizon.com | https://dns.verizon.com/dns-query | ❌ | — | 2 |
| dns.vietnamese | https://dns.vietnamese/dns-query | ❌ | — | 2 |
| dns.vigesimal | https://dns.vigesimal/dns-query | ❌ | — | 2 |
| dns.vishalk.com | https://dns.vishalk.com/dns-query | ❌ | — | 2 |
| dns.vmath.my.id | https://dns.vmath.my.id/dns-query | ❌ | — | 2 |
| dns.vultr.com | https://dns.vultr.com/dns-query | ❌ | — | 2 |
| dns.wakgood.net | https://dns.wakgood.net/dns-query | ❌ | — | 2 |
| dns.webstor.net | https://dns.webstor.net/dns-query | ❌ | — | 2 |
| dns.weibo.com | https://dns.weibo.com/dns-query | ❌ | — | 2 |
| dns.worthmind.net | https://dns.worthmind.net/dns-query | ❌ | — | 2 |
| dns.xinhuanet.com | https://dns.xinhuanet.com/dns-query | ❌ | — | 2 |
| dns.xunlei.com | https://dns.xunlei.com/dns-query | ❌ | — | 2 |
| dns.yameenassotally.com | https://dns.yameenassotally.com/dns-query | ❌ | — | 2 |
| dns.youni.win | https://dns.youni.win/dns-query | ❌ | — | 2 |
| dns.yunmoc.top | https://dns.yunmoc.top/dns-query | ❌ | — | 2 |
| dns.zhuyin | https://dns.zhuyin/dns-query | ❌ | — | 2 |
| dns.zxi7.cn | https://dns.zxi7.cn/dns-query | ❌ | — | 2 |
| dns0.eu | https://dns0.eu | ❌ | — | 2 |
| dns0.eu | https://dns0.eu/dns-query | ❌ | — | 2 |
| dns1.dnscrypt.ca | https://dns1.dnscrypt.ca::453/dns-query | ❌ | — | 2 |
| dns1.in-berlin.de | https://dns1.in-berlin.de/dns-query | ❌ | — | 2 |
| dns1.nielsdb.be | https://dns1.nielsdb.be/dns-query | ❌ | — | 2 |
| dns1.techeasy.org | https://dns1.techeasy.org/dns-query | ❌ | — | 2 |
| dns10.quad9.net | https://dns10.quad9.net/dns-query | ❌ | — | 2 |
| dns11.quad9.net | https://dns11.quad9.net/dns-query | ❌ | — | 2 |
| dns140.zhhz.cc | https://dns140.zhhz.cc/dns-query | ❌ | — | 2 |
| dns168.zhhz.cc | https://dns168.zhhz.cc/dns-query | ❌ | — | 2 |
| dns2.cbio.top | https://dns2.cbio.top/dns-query | ❌ | — | 2 |
| dns2.gms.net.id | https://dns2.gms.net.id/dns-query | ❌ | — | 2 |
| dns64.cloudflare-dns.com | https://dns64.cloudflare-dns.com/dns-query | ❌ | — | 1 |
| dns64.dns.google | https://dns64.dns.google/dns-query | ❌ | — | 1 |
| dns8.org | https://dns8.org/dns-query | ❌ | — | 2 |
| dnsenc.com | https://dnsenc.com/dns-query | ❌ | — | 2 |
| dnsnl-noads.alekberg.net | https://dnsnl-noads.alekberg.net/dns-query | ❌ | — | 2 |
| dnsnl.alekberg.net | https://dnsnl.alekberg.net/dns-query | ❌ | — | 2 |
| dnsse-noads.alekberg.net | https://dnsse-noads.alekberg.net/dns-query | ❌ | — | 2 |
| dnsse.alekberg.net | https://dnsse.alekberg.net/dns-query | ❌ | — | 2 |
| dnstls.mobik.com | https://dnstls.mobik.com/dns-query | ❌ | — | 2 |
| dnsvps.familiamv.ml | https://dnsvps.familiamv.ml/dns-query | ❌ | — | 2 |
| do.shimul.me | https://do.shimul.me/dns-query | ❌ | — | 2 |
| doh-01.spectrum.com | https://doh-01.spectrum.com/dns-query | ❌ | — | 2 |
| doh-02.spectrum.com | https://doh-02.spectrum.com/dns-query | ❌ | — | 2 |
| doh-ch.blahdns.com | https://doh-ch.blahdns.com/dns-query | ❌ | — | 2 |
| doh-de.blahdns.com | https://doh-de.blahdns.com/dns-query | ❌ | — | 2 |
| doh-fi.blahdns.com | https://doh-fi.blahdns.com/dns-query | ❌ | — | 2 |
| doh-primary-pool.detoxifypornblocker.com | https://doh-primary-pool.detoxifypornblocker.com/dns-query | ❌ | — | 2 |
| doh.30x.me | https://doh.30x.me/dns-query | ❌ | — | 2 |
| doh.apad.pro | https://doh.apad.pro/dns-query | ❌ | — | 2 |
| doh.applied-privacy.net | https://doh.applied-privacy.net/query | ❌ | — | 2 |
| doh.bortzmeyer.fr | https://doh.bortzmeyer.fr | ❌ | — | 2 |
| doh.bt.com | https://doh.bt.com | ❌ | — | 2 |
| doh.ccb-net.it | https://doh.ccb-net.it | ❌ | — | 1 |
| doh.centraleu.pi-dns.com | https://doh.centraleu.pi-dns.com | ❌ | — | 2 |
| doh.cert.ee | https://doh.cert.ee/dns-query | ❌ | — | 2 |
| doh.datacore.ch | https://doh.datacore.ch/dns-query | ❌ | — | 2 |
| doh.dns1.lonet.org | https://doh.dns1.lonet.org/dns-query | ❌ | — | 2 |
| doh.dns4all.eu | https://doh.dns4all.eu/dns-query | ❌ | — | 2 |
| doh.dscloud.me | https://doh.dscloud.me/dns-query | ❌ | — | 2 |
| doh.gcp.pathofgrace.com | https://doh.gcp.pathofgrace.com/dns-query | ❌ | — | 2 |
| doh.ibr.cs.tu-bs.de | https://doh.ibr.cs.tu-bs.de/dns-query | ❌ | — | 2 |
| doh.killtw.im | https://doh.killtw.im/dns-query | ❌ | — | 2 |
| doh.lv | https://doh.lv/dns-query | ❌ | — | 2 |
| doh.moeyk.com | https://doh.moeyk.com/dns-query | ❌ | — | 2 |
| doh.mullvad.net | https://doh.mullvad.net/dns-query | ❌ | — | 2 |
| doh.nic.lv | https://doh.nic.lv/dns-query | ❌ | — | 2 |
| doh.nl.ahadns.net | https://doh.nl.ahadns.net/dns-query | ❌ | — | 2 |
| doh.onedns.net | https://doh.onedns.net/dns-query | ❌ | — | 2 |
| doh.sungai.stream | https://doh.sungai.stream/dns-query | ❌ | — | 2 |
| doh.syshero.org | https://doh.syshero.org/dns-query | ❌ | — | 2 |
| doh.vpnglobal.my.id | https://doh.vpnglobal.my.id/dns-query | ❌ | — | 2 |
| doh.xfinity.com | https://doh.xfinity.com/dns-query | ❌ | — | 2 |
| doh2.gslb2.xfinity.com | https://doh2.gslb2.xfinity.com/dns-query | ❌ | — | 2 |
| edgy-dns.com | https://edgy-dns.com/dns-query | ❌ | — | 2 |
| esel.stusta.mhn.de | https://esel.stusta.mhn.de/dns-query | ❌ | — | 2 |
| eu1.dns.lavate.ch | https://eu1.dns.lavate.ch/dns-query | ❌ | — | 2 |
| family.5ososea.com | https://family.5ososea.com/dns-query | ❌ | — | 2 |
| family.canadianshield.cira.ca | https://family.canadianshield.cira.ca/dns-query | ❌ | — | 2 |
| fr-dns1.bancuh.com | https://fr-dns1.bancuh.com/dns-query | ❌ | — | 2 |
| gateway.fomichev.cloud | https://gateway.fomichev.cloud/dns-query | ❌ | — | 2 |
| guard.sntrk.ru | https://guard.sntrk.ru/dns-query | ❌ | — | 2 |
| gztech.me | https://gztech.me/dns-query | ❌ | — | 2 |
| hermes.ohai.ca | https://hermes.ohai.ca/dns-query | ❌ | — | 2 |
| hole.elbschloss.xyz | https://hole.elbschloss.xyz/dns-query | ❌ | — | 2 |
| home27.duckdns.org | https://home27.duckdns.org/dns-query | ❌ | — | 2 |
| hoofoo.icu | https://hoofoo.icu/dns-query | ❌ | — | 2 |
| ihctw.synology.me | https://ihctw.synology.me/dns-query | ❌ | — | 2 |
| irre.li | https://irre.li/dns-query | ❌ | — | 2 |
| ivnkn.xyz | https://ivnkn.xyz/dns-query | ❌ | — | 2 |
| jp-dns1.bancuh.com | https://jp-dns1.bancuh.com/dns-query | ❌ | — | 2 |
| jp.68360612.xyz | https://jp.68360612.xyz/dns-query | ❌ | — | 2 |
| jp.tiar.app | https://jp.tiar.app/dns-query | ❌ | — | 2 |
| jp.tiarap.org | https://jp.tiarap.org/dns-query | ❌ | — | 2 |
| jurre-home.duckdns.org | https://jurre-home.duckdns.org/dns-query | ❌ | — | 2 |
| kaitain.restena.lu | https://kaitain.restena.lu/dns-query | ❌ | — | 2 |
| keithchung.hopto.org | https://keithchung.hopto.org/dns-query | ❌ | — | 2 |
| kids.5ososea.com | https://kids.5ososea.com/dns-query | ❌ | — | 2 |
| kids.dns0.eu | https://kids.dns0.eu | ❌ | — | 2 |
| kids.dns0.eu | https://kids.dns0.eu/dns-query | ❌ | — | 2 |
| kilabit.info | https://kilabit.info/dns-query | ❌ | — | 2 |
| killads.vpms.xyz | https://killads.vpms.xyz/dns-query | ❌ | — | 2 |
| korzhov.dev | https://korzhov.dev/dns-query | ❌ | — | 2 |
| krtekvpn.duckdns.org | https://krtekvpn.duckdns.org/dns-query | ❌ | — | 2 |
| lindung.pp.ua | https://lindung.pp.ua/dns-query | ❌ | — | 2 |
| lindung.pp.ua | https://lindung.pp.ua/family | ❌ | — | 2 |
| mail.data.haus | https://mail.data.haus/dns-query | ❌ | — | 2 |
| mainframe.dewed.de | https://mainframe.dewed.de/dns-query | ❌ | — | 2 |
| msr177.com | https://msr177.com/dns-query | ❌ | — | 2 |
| muli.stusta.mhn.de | https://muli.stusta.mhn.de/dns-query | ❌ | — | 2 |
| n0.eu | https://n0.eu/dns-query | ❌ | — | 2 |
| n5.lsasss.com | https://n5.lsasss.com/dns-query | ❌ | — | 2 |
| noads.imbuffering.com | https://noads.imbuffering.com/dns-query | ❌ | — | 2 |
| ns0.fdn.fr | https://ns0.fdn.fr/dns-query | ❌ | — | 2 |
| ns1.fdn.fr | https://ns1.fdn.fr/dns-query | ❌ | — | 2 |
| ns1.flodns.net | https://ns1.flodns.net/dns-query | ❌ | — | 2 |
| ns1.qquack.org | https://ns1.qquack.org/dns-query | ❌ | — | 2 |
| ns2.flodns.net | https://ns2.flodns.net/dns-query | ❌ | — | 2 |
| ns3.bit-trail.nl | https://ns3.bit-trail.nl/dns-query | ❌ | — | 2 |
| ns3.com | https://ns3.com/dns-query | ❌ | — | 2 |
| ns3.cx | https://ns3.cx/dns-query | ❌ | — | 2 |
| ns3.link | https://ns3.link/dns-query | ❌ | — | 2 |
| o.rsaikat.com | https://o.rsaikat.com/dns-query | ❌ | — | 2 |
| o1.lt | https://o1.lt/dns-query | ❌ | — | 2 |
| odvr.nic.cz | https://odvr.nic.cz/dns-query | ❌ | — | 2 |
| odvr.nic.cz | https://odvr.nic.cz/doh | ❌ | — | 2 |
| open-resolver1.unima.ac.id | https://open-resolver1.unima.ac.id/dns-query | ❌ | — | 2 |
| open.dns0.eu | https://open.dns0.eu | ❌ | — | 2 |
| ora.yingroad.top | https://ora.yingroad.top/dns-query | ❌ | — | 2 |
| orau.lz0724.com | https://orau.lz0724.com/dns-query | ❌ | — | 2 |
| ordns.he.net | https://ordns.he.net/dns-query | ❌ | — | 2 |
| osefcorp.duckdns.org | https://osefcorp.duckdns.org/dns-query | ❌ | — | 2 |
| pdns.faelix.net | https://pdns.faelix.net/ | ❌ | — | 2 |
| pi1.node15.com | https://pi1.node15.com/dns-query | ❌ | — | 2 |
| pihole.datamatter.co.za | https://pihole.datamatter.co.za/dns-query | ❌ | — | 2 |
| pihole4.hoerli.net | https://pihole4.hoerli.net/dns-query | ❌ | — | 2 |
| private.canadianshield.cira.ca | https://private.canadianshield.cira.ca/dns-query | ❌ | — | 2 |
| pro.shecan.ir | https://pro.shecan.ir/dns-query | ❌ | — | 2 |
| protected.canadianshield.cira.ca | https://protected.canadianshield.cira.ca/dns-query | ❌ | — | 2 |
| protective.joindns4.eu | https://protective.joindns4.eu/dns-query | ❌ | — | 2 |
| ps1.modr.club | https://ps1.modr.club/dns-query | ❌ | — | 2 |
| puredns.org | https://puredns.org/dns-query | ❌ | — | 2 |
| r1bnc.com | https://r1bnc.com/dns-query | ❌ | — | 2 |
| rayneau.fr | https://rayneau.fr/dns-query | ❌ | — | 2 |
| rdns.faelix.net | https://rdns.faelix.net/ | ❌ | — | 2 |
| res-acst1.absolight.net | https://res-acst1.absolight.net/dns-query | ❌ | — | 2 |
| res-acst3.absolight.net | https://res-acst3.absolight.net/dns-query | ❌ | — | 2 |
| resolver.noaddns.com | https://resolver.noaddns.com/dns-query | ❌ | — | 2 |
| resolver.r0cket.net | https://resolver.r0cket.net/dns-query | ❌ | — | 2 |
| resolver.unstoppable.io | https://resolver.unstoppable.io/dns-query | ❌ | — | 2 |
| resolver1.absolight.net | https://resolver1.absolight.net/dns-query | ❌ | — | 2 |
| resolver3.absolight.net | https://resolver3.absolight.net/dns-query | ❌ | — | 2 |
| safe.dot.dns.yandex.net | https://safe.dot.dns.yandex.net/dns-query | ❌ | — | 2 |
| sbdns.co.in | https://sbdns.co.in/dns-query | ❌ | — | 2 |
| secure.avastdns.com | https://secure.avastdns.com/dns-query | ❌ | — | 2 |
| secure.onedns.cc | https://secure.onedns.cc/dns-query | ❌ | — | 2 |
| sg-dns1.bancuh.com | https://sg-dns1.bancuh.com/dns-query | ❌ | — | 2 |
| shalenkov.dev | https://shalenkov.dev/dns-query | ❌ | — | 2 |
| sink.nolo.ltd | https://sink.nolo.ltd/dns-query | ❌ | — | 2 |
| storydoh.kinergetica.com | https://storydoh.kinergetica.com/dns-query | ❌ | — | 2 |
| surt.ml | https://surt.ml/dns-query | ❌ | — | 2 |
| thanos.pleumkungz.com | https://thanos.pleumkungz.com/dns-query | ❌ | — | 2 |
| timmes.nl | https://timmes.nl/dns-query | ❌ | — | 2 |
| tj.jamesxue.xyz | https://tj.jamesxue.xyz/dns-query | ❌ | — | 2 |
| tk31z.com | https://tk31z.com/dns-query | ❌ | — | 2 |
| ttag.dns.nomu.pw | https://ttag.dns.nomu.pw/dns-query | ❌ | — | 2 |
| tungdnsne.duckdns.org | https://tungdnsne.duckdns.org/dns-query | ❌ | — | 2 |
| typaza.com | https://typaza.com/dns-query | ❌ | — | 2 |
| ueni.dyndns.org | https://ueni.dyndns.org/dns-query | ❌ | — | 2 |
| unfiltered.joindns4.eu | https://unfiltered.joindns4.eu/dns-query | ❌ | — | 2 |
| us-ny-alula.heliumcloud.cc | https://us-ny-alula.heliumcloud.cc/dns-query | ❌ | — | 2 |
| v2.xm706v.com | https://v2.xm706v.com/dns-query | ❌ | — | 2 |
| virga.pp.ua | https://virga.pp.ua/dns-query | ❌ | — | 2 |
| virga.pp.ua | https://virga.pp.ua/porn | ❌ | — | 2 |
| vpn.gosami.xyz | https://vpn.gosami.xyz/dns-query | ❌ | — | 2 |
| vpn.vokuev.org | https://vpn.vokuev.org/dns-query | ❌ | — | 2 |
| wantaquddin.com | https://wantaquddin.com/dns-query | ❌ | — | 2 |
| www.aizi.app | https://www.aizi.app/dns-query | ❌ | — | 2 |
| www.dnsadguard.co.uk | https://www.dnsadguard.co.uk/dns-query | ❌ | — | 2 |
| www.muxyuji.ru | https://www.muxyuji.ru/dns-query | ❌ | — | 2 |
| www.nilanjan.rocks | https://www.nilanjan.rocks/dns-query | ❌ | — | 2 |
| xenergy.cc | https://xenergy.cc/dns-query | ❌ | — | 2 |
| xray.krnl.eu | https://xray.krnl.eu/dns-query | ❌ | — | 2 |
| yarp.lefolgoc.net | https://yarp.lefolgoc.net/dns-query | ❌ | — | 2 |
| ychen.cf | https://ychen.cf/dns-query | ❌ | — | 2 |
| ychen.ga | https://ychen.ga/dns-query | ❌ | — | 2 |
| zero.dns0.eu | https://zero.dns0.eu | ❌ | — | 2 |
| zero.dns0.eu | https://zero.dns0.eu/dns-query | ❌ | — | 2 |
| zxcvb.pp.ua | https://zxcvb.pp.ua/dns-query | ❌ | — | 2 |

</details>

## How this list is maintained

- [`check_doh.py`](check_doh.py) tests every endpoint monthly (RFC 8484 GET, then POST, then dns-json) and regenerates this README.
- [`data/status-history.json`](data/status-history.json) tracks consecutive failures; 20 in a row (20 months) moves a provider to the archive.
- [`data/curated.json`](data/curated.json) is the recommended table above; [`DoH provider URLs.txt`](DoH%20provider%20URLs.txt) is the full machine-readable list.
- Spec: [RFC 8484](https://tools.ietf.org/html/rfc8484). Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
