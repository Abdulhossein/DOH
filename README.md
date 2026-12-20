# DoH — DNS over HTTPS providers

A maintained list of public DNS-over-HTTPS (DoH) resolvers, checked monthly with the standard RFC 8484 wireformat. Providers are only removed after **20 consecutive failed monthly checks** (20 months), and removed providers are kept in [`data/archived-providers.json`](data/archived-providers.json).

**Last checked:** 2026-12-20 · **Working:** 159 · **Failing:** 500 · **Archived:** 0

## Recommended providers

Well-known operators, verified live at each check. `DoT` is the hostname for Android Private DNS / DNS-over-TLS.

| Provider | DoH URL | DoT hostname | Filtering | Logging | Operator | Status |
|:---|:---|:---|:---|:---|:---|:---:|
| Cloudflare | https://cloudflare-dns.com/dns-query | `one.one.one.one` | None | No logs (audited) | Cloudflare (US) | ✅ 437 ms |
| Cloudflare Malware | https://security.cloudflare-dns.com/dns-query | `security.cloudflare-dns.com` | Malware | No logs (audited) | Cloudflare (US) | ✅ 545 ms |
| Cloudflare Family | https://family.cloudflare-dns.com/dns-query | `family.cloudflare-dns.com` | Malware + adult | No logs (audited) | Cloudflare (US) | ✅ 577 ms |
| Google | https://dns.google/dns-query | `dns.google` | None | Temporary, anonymized | Google (US) | ✅ 298 ms |
| Quad9 | https://dns.quad9.net/dns-query | `dns.quad9.net` | Malware | No personal data | Quad9 Foundation (CH) | ❌ |
| Quad9 Unfiltered | https://dns10.quad9.net/dns-query | `dns10.quad9.net` | None | No personal data | Quad9 Foundation (CH) | ❌ |
| Quad9 ECS | https://dns11.quad9.net/dns-query | `dns11.quad9.net` | Malware + ECS | No personal data | Quad9 Foundation (CH) | ❌ |
| AdGuard | https://dns.adguard-dns.com/dns-query | `dns.adguard-dns.com` | Ads + tracking | No logs | AdGuard (CY) | ✅ 3256 ms |
| AdGuard Unfiltered | https://unfiltered.adguard-dns.com/dns-query | `unfiltered.adguard-dns.com` | None | No logs | AdGuard (CY) | ✅ 2591 ms |
| AdGuard Family | https://family.adguard-dns.com/dns-query | `family.adguard-dns.com` | Ads + adult | No logs | AdGuard (CY) | ✅ 3096 ms |
| NextDNS | https://dns.nextdns.io | `dns.nextdns.io` | Configurable | Configurable | NextDNS (US) | ✅ 694 ms |
| Mullvad | https://dns.mullvad.net/dns-query | `dns.mullvad.net` | None | No logs | Mullvad (SE) | ❌ |
| Mullvad AdBlock | https://adblock.dns.mullvad.net/dns-query | `adblock.dns.mullvad.net` | Ads + tracking | No logs | Mullvad (SE) | ❌ |
| Control D Unfiltered | https://freedns.controld.com/p0 | `p0.freedns.controld.com` | None | No logs | Control D (CA) | ✅ 1366 ms |
| Control D Malware | https://freedns.controld.com/p1 | `p1.freedns.controld.com` | Malware | No logs | Control D (CA) | ✅ 1699 ms |
| Control D Ads+Malware | https://freedns.controld.com/p2 | `p2.freedns.controld.com` | Ads + malware | No logs | Control D (CA) | ✅ 1414 ms |
| CleanBrowsing Family | https://doh.cleanbrowsing.org/doh/family-filter/ | `family-filter-dns.cleanbrowsing.org` | Adult + malware | No logs | CleanBrowsing (US) | ✅ 547 ms |
| CleanBrowsing Adult | https://doh.cleanbrowsing.org/doh/adult-filter/ | `adult-filter-dns.cleanbrowsing.org` | Adult | No logs | CleanBrowsing (US) | ✅ 380 ms |
| CleanBrowsing Security | https://doh.cleanbrowsing.org/doh/security-filter/ | `security-filter-dns.cleanbrowsing.org` | Malware | No logs | CleanBrowsing (US) | ✅ 543 ms |
| OpenDNS | https://doh.opendns.com/dns-query | — | None | Logs kept | Cisco (US) | ✅ 348 ms |
| Yandex | https://common.dot.dns.yandex.net/dns-query | `common.dot.dns.yandex.net` | None | Logs kept | Yandex (RU) | ❌ |
| Yandex Safe | https://safe.dot.dns.yandex.net/dns-query | `safe.dot.dns.yandex.net` | Malware + adult | Logs kept | Yandex (RU) | ❌ |
| AliDNS | https://dns.alidns.com/dns-query | `dns.alidns.com` | None | — | Alibaba (CN) | ✅ 3994 ms |
| DNSPod (Tencent) | https://doh.pub/dns-query | `dot.pub` | None | — | Tencent (CN) | ✅ 2807 ms |
| 360 Secure DNS | https://doh.360.cn/dns-query | — | Malware | — | Qihoo 360 (CN) | ✅ 1096 ms |
| LibreDNS | https://doh.libredns.gr/dns-query | `dot.libredns.gr` | Ads | No logs | LibreDNS (GR) | ✅ 3098 ms |
| Digitale Gesellschaft | https://dns.digitale-gesellschaft.ch/dns-query | `dns.digitale-gesellschaft.ch` | None | No logs | Digitale Gesellschaft (CH) | ❌ |
| Applied Privacy (FFMUC) | https://doh.ffmuc.net/dns-query | `dot.ffmuc.net` | None | No logs | FFMUC (DE) | ✅ 1780 ms |
| dns.sb | https://doh.dns.sb/dns-query | `dot.sb` | None | No logs | dns.sb | ✅ 424 ms |
| RethinkDNS Basic | https://basic.rethinkdns.com/dns-query | — | Configurable | No logs | RethinkDNS | ✅ 335 ms |
| CZ.NIC ODVR | https://odvr.nic.cz/doh | `odvr.nic.cz` | None (DNSSEC validating) | — | CZ.NIC (CZ) | ❌ |
| Tiarap | https://doh.tiarap.org/dns-query | — | Ads | — | Tiarap | ✅ 791 ms |
| Seby | https://doh.seby.io/dns-query | `dot.seby.io` | Ads | — | Seby | ✅ 3354 ms |
| IIJ (Japan) | https://public.dns.iij.jp/dns-query | `public.dns.iij.jp` | None | — | IIJ (JP) | ✅ 1169 ms |
| CIRA Canadian Shield | https://private.canadianshield.cira.ca/dns-query | `private.canadianshield.cira.ca` | None | No personal data | CIRA (CA) | ❌ |
| CIRA Protected | https://protected.canadianshield.cira.ca/dns-query | `protected.canadianshield.cira.ca` | Malware | No personal data | CIRA (CA) | ❌ |
| CIRA Family | https://family.canadianshield.cira.ca/dns-query | `family.canadianshield.cira.ca` | Malware + adult | No personal data | CIRA (CA) | ❌ |
| SafeDNS | https://doh.safedns.com/dns-query | — | Configurable | — | SafeDNS | ✅ 2681 ms |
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

<details><summary>659 endpoints (159 working)</summary>

| Host | Base URL | Status | Latency | Consecutive failures |
|:---|:---|:---:|---:|---:|
| 8888.google | https://8888.google/dns-query | ✅ | 378 ms | 0 |
| abel.waringer-atg.de | https://abel.waringer-atg.de/dns-query | ✅ | 2902 ms | 0 |
| ada.openbld.net | https://ada.openbld.net/dns-query | ✅ | 1099 ms | 0 |
| adb-home.xaoimoon.fr | https://adb-home.xaoimoon.fr/dns-query | ✅ | 1255 ms | 0 |
| adguard.haneulo.com | https://adguard.haneulo.com/dns-query | ✅ | 1974 ms | 0 |
| adguard.meddy94.de | https://adguard.meddy94.de/dns-query | ✅ | 861 ms | 0 |
| adl.adfilter.net | https://adl.adfilter.net/dns-query | ✅ | 3896 ms | 0 |
| ant.dns.qwer.pw | https://ant.dns.qwer.pw/dns-query | ✅ | 1267 ms | 0 |
| arashi.eu.org | https://arashi.eu.org/dns-query | ✅ | 3214 ms | 0 |
| au01.dns4me.net | https://au01.dns4me.net | ✅ | 2037 ms | 0 |
| basic.rethinkdns.com | https://basic.rethinkdns.com/dns-query | ✅ | 335 ms | 0 |
| blackhole.myon.lu | https://blackhole.myon.lu/dns-query | ✅ | 860 ms | 0 |
| block.abstergo.it | https://block.abstergo.it/dns-query | ✅ | 2860 ms | 0 |
| ca01.dns4me.net | https://ca01.dns4me.net | ✅ | 1366 ms | 0 |
| ca02.dns4me.net | https://ca02.dns4me.net | ✅ | 1198 ms | 0 |
| cloud.tezoi.com | https://cloud.tezoi.com/dns-query | ✅ | 1204 ms | 0 |
| cloudflare-dns.com | https://cloudflare-dns.com/dns-query | ✅ | 437 ms | 0 |
| d.apemlegit.my.id | https://d.apemlegit.my.id/dns-query | ✅ | 4348 ms | 0 |
| d.toairs.com | https://d.toairs.com/dns-query | ✅ | 1172 ms | 0 |
| darya.persiannit.net | https://darya.persiannit.net/dns-query | ✅ | 1244 ms | 0 |
| dns.23-4.cn | https://dns.23-4.cn/dns-query | ✅ | 1244 ms | 0 |
| dns.7sec.com.br | https://dns.7sec.com.br/dns-query/ | ✅ | 780 ms | 0 |
| dns.7vpn.com | https://dns.7vpn.com/dns-query | ✅ | 880 ms | 0 |
| dns.adguard-dns.com | https://dns.adguard-dns.com/dns-query | ✅ | 3256 ms | 0 |
| dns.alidns.com | https://dns.alidns.com/dns-query | ✅ | 3994 ms | 0 |
| dns.artikel10.org | https://dns.artikel10.org/dns-query | ✅ | 3218 ms | 0 |
| dns.bebasid.com | https://dns.bebasid.com/dns-query | ✅ | 2529 ms | 0 |
| dns.belnet.be | https://dns.belnet.be/dns-query | ✅ | 2170 ms | 0 |
| dns.brahma.world | https://dns.brahma.world/dns-query | ✅ | 1398 ms | 0 |
| dns.chenu.ch | https://dns.chenu.ch/dns-query | ✅ | 1072 ms | 0 |
| dns.chromeina.top | https://dns.chromeina.top/dns-query | ✅ | 977 ms | 0 |
| dns.comss.one | https://dns.comss.one/dns-query | ✅ | 1868 ms | 0 |
| dns.d94.xyz | https://dns.d94.xyz/dns-query | ✅ | 2585 ms | 0 |
| dns.digitalsize.net | https://dns.digitalsize.net/dns-query | ✅ | 963 ms | 0 |
| dns.doh.best | https://dns.doh.best/dns-query | ✅ | 2014 ms | 0 |
| dns.edison42.dev | https://dns.edison42.dev/dns-query | ✅ | 2318 ms | 0 |
| dns.elemental.software | https://dns.elemental.software/dns-query | ✅ | 1558 ms | 0 |
| dns.extrawdw.net | https://dns.extrawdw.net/dns-query | ✅ | 1475 ms | 0 |
| dns.fancyorg.at | https://dns.fancyorg.at/dns-query | ✅ | 2043 ms | 0 |
| dns.froth.zone | https://dns.froth.zone/dns-query | ✅ | 1271 ms | 0 |
| dns.glorydns.com | https://dns.glorydns.com/dns-query | ✅ | 2424 ms | 0 |
| dns.google | https://dns.google/dns-query | ✅ | 298 ms | 0 |
| dns.hahnjo.de | https://dns.hahnjo.de/dns-query | ✅ | 1233 ms | 0 |
| dns.hinet.net | https://dns.hinet.net/dns-query | ✅ | 1504 ms | 0 |
| dns.hostux.net | https://dns.hostux.net/ads | ✅ | 1707 ms | 0 |
| dns.hostux.net | https://dns.hostux.net/dns-query | ✅ | 2087 ms | 0 |
| dns.imaicool.com | https://dns.imaicool.com/dns-query | ✅ | 2097 ms | 0 |
| dns.jinwoo.dev | https://dns.jinwoo.dev/dns-query | ✅ | 1595 ms | 0 |
| dns.jstockley.com | https://dns.jstockley.com/dns-query | ✅ | 1180 ms | 0 |
| dns.kamilszczepanski.com | https://dns.kamilszczepanski.com/dns-query | ✅ | 1186 ms | 0 |
| dns.kernel-error.de | https://dns.kernel-error.de/dns-query | ✅ | 945 ms | 0 |
| dns.kescher.at | https://dns.kescher.at/dns-query | ✅ | 1277 ms | 0 |
| dns.meeo.win | https://dns.meeo.win/dns-query | ✅ | 1143 ms | 0 |
| dns.mikeliu.org | https://dns.mikeliu.org/dns-query | ✅ | 521 ms | 0 |
| dns.nas-server.ru | https://dns.nas-server.ru/dns-query | ✅ | 910 ms | 0 |
| dns.nextdns.io | https://dns.nextdns.io | ✅ | 694 ms | 0 |
| dns.nguyendn.com | https://dns.nguyendn.com/dns-query | ✅ | 1500 ms | 0 |
| dns.njal.la | https://dns.njal.la/dns-query | ✅ | 1075 ms | 0 |
| dns.novali.date | https://dns.novali.date/dns-query | ✅ | 1281 ms | 0 |
| dns.nullgate.net | https://dns.nullgate.net/dns-query | ✅ | 1312 ms | 0 |
| dns.ofdoom.net | https://dns.ofdoom.net/dns-query | ✅ | 983 ms | 0 |
| dns.paesa.es | https://dns.paesa.es/dns-query | ✅ | 878 ms | 0 |
| dns.panszelescik.pl | https://dns.panszelescik.pl/dns-query | ✅ | 1559 ms | 0 |
| dns.pub | https://dns.pub/dns-query | ✅ | 1713 ms | 0 |
| dns.rin.sh | https://dns.rin.sh/dns-query | ✅ | 1226 ms | 0 |
| dns.rotunneling.net | https://dns.rotunneling.net/dns-query/public | ✅ | 1107 ms | 0 |
| dns.sev.monster | https://dns.sev.monster/dns-query | ✅ | 1835 ms | 0 |
| dns.silen.org | https://dns.silen.org/dns-query | ✅ | 1811 ms | 0 |
| dns.skrep.eu | https://dns.skrep.eu/dns-query | ✅ | 1690 ms | 0 |
| dns.slinkyman.net | https://dns.slinkyman.net/dns-query | ✅ | 2113 ms | 0 |
| dns.startupstack.tech | https://dns.startupstack.tech/dns-query | ✅ | 1230 ms | 0 |
| dns.syaifullah.com | https://dns.syaifullah.com/dns-query | ✅ | 1306 ms | 0 |
| dns.tipsy.coffee | https://dns.tipsy.coffee/dns-query | ✅ | 1109 ms | 0 |
| dns.tls-data.de | https://dns.tls-data.de/dns-query | ✅ | 1080 ms | 0 |
| dns.twnic.tw | https://dns.twnic.tw/dns-query | ✅ | 1121 ms | 0 |
| dns.vinnyp.xyz | https://dns.vinnyp.xyz/dns-query | ✅ | 562 ms | 0 |
| dns01.flm9.net | https://dns01.flm9.net/dns-query | ✅ | 1704 ms | 0 |
| dns64.cloudflare-dns.com | https://dns64.cloudflare-dns.com/dns-query | ✅ | 693 ms | 0 |
| dns64.dns.google | https://dns64.dns.google/dns-query | ✅ | 265 ms | 0 |
| dnsforge.de | https://dnsforge.de/dns-query | ✅ | 2040 ms | 0 |
| dnslow.me | https://dnslow.me/dns-query | ✅ | 1300 ms | 0 |
| dog.dns.qwer.pw | https://dog.dns.qwer.pw/dns-query | ✅ | 1356 ms | 0 |
| doh-2.seby.io | https://doh-2.seby.io/dns-query | ✅ | 1345 ms | 0 |
| doh.360.cn | https://doh.360.cn/dns-query | ✅ | 1096 ms | 0 |
| doh.beauty | https://doh.beauty/dns-query | ✅ | 1597 ms | 0 |
| doh.buzz | https://doh.buzz/dns-query | ✅ | 1867 ms | 0 |
| doh.ccb-net.it | https://doh.ccb-net.it | ✅ | 3010 ms | 0 |
| doh.cleanbrowsing.org | https://doh.cleanbrowsing.org/doh/adult-filter/ | ✅ | 380 ms | 0 |
| doh.cleanbrowsing.org | https://doh.cleanbrowsing.org/doh/family-filter/ | ✅ | 547 ms | 0 |
| doh.cleanbrowsing.org | https://doh.cleanbrowsing.org/doh/security-filter/ | ✅ | 543 ms | 0 |
| doh.crypto.sx | https://doh.crypto.sx/dns-query | ✅ | 605 ms | 0 |
| doh.datahata.by | https://doh.datahata.by/dns-query | ✅ | 2288 ms | 0 |
| doh.disconnect.app | https://doh.disconnect.app/dns-query | ✅ | 952 ms | 0 |
| doh.dns.sb | https://doh.dns.sb/dns-query | ✅ | 424 ms | 0 |
| doh.familyshield.opendns.com | https://doh.familyshield.opendns.com/dns-query | ✅ | 369 ms | 0 |
| doh.ffmuc.net | https://doh.ffmuc.net/dns-query | ✅ | 1780 ms | 0 |
| doh.futa.gg | https://doh.futa.gg/dns-query | ✅ | 1761 ms | 0 |
| doh.lacontrevoie.fr | https://doh.lacontrevoie.fr/dns-query | ✅ | 1659 ms | 0 |
| doh.libredns.gr | https://doh.libredns.gr/dns-query | ✅ | 3098 ms | 0 |
| doh.luigi.nexific.it | https://doh.luigi.nexific.it/dns-query | ✅ | 978 ms | 0 |
| doh.niyawe.de | https://doh.niyawe.de/dns-query | ✅ | 1489 ms | 0 |
| doh.opendns.com | https://doh.opendns.com/dns-query | ✅ | 348 ms | 0 |
| doh.pub | https://doh.pub/dns-query | ✅ | 2807 ms | 0 |
| doh.rezhajul.io | https://doh.rezhajul.io/dns-query | ✅ | 1284 ms | 0 |
| doh.safedns.com | https://doh.safedns.com/dns-query | ✅ | 2681 ms | 0 |
| doh.safesurfer.io | https://doh.safesurfer.io/dns-query | ✅ | 1841 ms | 0 |
| doh.sb | https://doh.sb/dns-query | ✅ | 1613 ms | 0 |
| doh.seby.io | https://doh.seby.io/dns-query | ✅ | 3354 ms | 0 |
| doh.tiar.app | https://doh.tiar.app/dns-query | ✅ | 1286 ms | 0 |
| doh.tiarap.org | https://doh.tiarap.org/dns-query | ✅ | 791 ms | 0 |
| doh.xcom.pro | https://doh.xcom.pro/dns-query | ✅ | 1272 ms | 0 |
| doh003.280blocker.net | https://doh003.280blocker.net/dns-query | ✅ | 1379 ms | 0 |
| doh1.b-cdn.net | https://doh1.b-cdn.net/dns-query | ✅ | 1043 ms | 0 |
| doth.huque.com | https://doth.huque.com/dns-query | ✅ | 1461 ms | 0 |
| dukun.de | https://dukun.de/dns-query | ✅ | 1994 ms | 0 |
| family.adguard-dns.com | https://family.adguard-dns.com/dns-query | ✅ | 3096 ms | 0 |
| family.cloudflare-dns.com | https://family.cloudflare-dns.com/dns-query | ✅ | 577 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/family | ✅ | 1716 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/p0 | ✅ | 1366 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/p1 | ✅ | 1699 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/p2 | ✅ | 1414 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/p3 | ✅ | 1538 ms | 0 |
| freedns.controld.com | https://freedns.controld.com/x-oisd | ✅ | 1505 ms | 0 |
| frog.dns.qwer.pw | https://frog.dns.qwer.pw/dns-query | ✅ | 1048 ms | 0 |
| hitian.me | https://hitian.me/dns-query | ✅ | 1254 ms | 0 |
| ibuki.cgnat.net | https://ibuki.cgnat.net/dns-query | ✅ | 1108 ms | 0 |
| jackyes.ovh | https://jackyes.ovh/dns-query | ✅ | 1494 ms | 0 |
| link.altapo.ru | https://link.altapo.ru/dns-query | ✅ | 3268 ms | 0 |
| lion.dns.qwer.pw | https://lion.dns.qwer.pw/dns-query | ✅ | 1099 ms | 0 |
| mailer.amlegion.org | https://mailer.amlegion.org/dns-query | ✅ | 3222 ms | 0 |
| masters-of-cloud.de | https://masters-of-cloud.de/dns-query | ✅ | 991 ms | 0 |
| mozilla.cloudflare-dns.com | https://mozilla.cloudflare-dns.com/dns-query | ✅ | 821 ms | 0 |
| ns.00dani.me | https://ns.00dani.me/dns-query | ✅ | 1764 ms | 0 |
| nz01.dns4me.net | https://nz01.dns4me.net | ✅ | 2427 ms | 0 |
| per.adfilter.net | https://per.adfilter.net/dns-query | ✅ | 3847 ms | 0 |
| pihole.aws.ketan.dev | https://pihole.aws.ketan.dev/dns-query | ✅ | 2563 ms | 0 |
| pihole1.hoerli.net | https://pihole1.hoerli.net/dns-query | ✅ | 1758 ms | 0 |
| pihole2.hoerli.net | https://pihole2.hoerli.net/dns-query | ✅ | 2024 ms | 0 |
| privacy.plumedns.com | https://privacy.plumedns.com/dns-query | ✅ | 1418 ms | 0 |
| public.dns.iij.jp | https://public.dns.iij.jp/dns-query | ✅ | 1169 ms | 0 |
| qlf-doh.inria.fr | https://qlf-doh.inria.fr/dns-query | ✅ | 1888 ms | 0 |
| resolver.rferee.dev | https://resolver.rferee.dev/dns-query/ | ✅ | 717 ms | 0 |
| ric.openbld.net | https://ric.openbld.net/dns-query | ✅ | 1497 ms | 0 |
| sa01.dns4me.net | https://sa01.dns4me.net | ✅ | 2082 ms | 0 |
| safeservedns.com | https://safeservedns.com/dns-query | ✅ | 1515 ms | 0 |
| security.cloudflare-dns.com | https://security.cloudflare-dns.com/dns-query | ✅ | 545 ms | 0 |
| sg01.dns4me.net | https://sg01.dns4me.net | ✅ | 2193 ms | 0 |
| sky.rethinkdns.com | https://sky.rethinkdns.com/1 | ✅ | 295 ms | 0 |
| testaghome.meshkov.info | https://testaghome.meshkov.info/dns-query | ✅ | 1030 ms | 0 |
| tiger.dns.qwer.pw | https://tiger.dns.qwer.pw/dns-query | ✅ | 1091 ms | 0 |
| tor.vasi.li | https://tor.vasi.li/dns-query | ✅ | 460 ms | 0 |
| uk01.dns4me.net | https://uk01.dns4me.net | ✅ | 1424 ms | 0 |
| unfiltered.adguard-dns.com | https://unfiltered.adguard-dns.com/dns-query | ✅ | 2591 ms | 0 |
| us01.dns4me.net | https://us01.dns4me.net | ✅ | 1132 ms | 0 |
| us02.dns4me.net | https://us02.dns4me.net | ✅ | 1135 ms | 0 |
| us1.blissdns.net | https://us1.blissdns.net/dns-query | ✅ | 1692 ms | 0 |
| www.c-dns.com | https://www.c-dns.com/dns-query | ✅ | 3263 ms | 0 |
| www.morbitzer.de | https://www.morbitzer.de/dns-query | ✅ | 990 ms | 0 |
| yovbak.com | https://yovbak.com/dns-query | ✅ | 1313 ms | 0 |
| 0ms.run | https://0ms.run/dns-query | ❌ | — | 1 |
| 140.238.202.136.sslip.io | https://140.238.202.136.sslip.io/dns-query | ❌ | — | 1 |
| 1a.ns.ozer.im | https://1a.ns.ozer.im/dns-query | ❌ | — | 1 |
| aattwwss.duckdns.org | https://aattwwss.duckdns.org/dns-query | ❌ | — | 1 |
| adblock.dns.mullvad.net | https://adblock.dns.mullvad.net/dns-query | ❌ | — | 1 |
| adblock.doh.mullvad.net | https://adblock.doh.mullvad.net/dns-query | ❌ | — | 1 |
| addguard.greenet.id | https://addguard.greenet.id/dns-query | ❌ | — | 1 |
| adg.rokh.biz | https://adg.rokh.biz/dns-query | ❌ | — | 1 |
| adguard-dns.rouga.ch | https://adguard-dns.rouga.ch/dns-query | ❌ | — | 1 |
| adguard.agadez.net | https://adguard.agadez.net/dns-query | ❌ | — | 1 |
| adguard.avdkishore.dev | https://adguard.avdkishore.dev/dns-query | ❌ | — | 1 |
| adguard.ddns.network | https://adguard.ddns.network/dns-query | ❌ | — | 1 |
| adguard.dekonix.ru | https://adguard.dekonix.ru/dns-query | ❌ | — | 1 |
| adguard.depieri.net | https://adguard.depieri.net/dns-query | ❌ | — | 1 |
| adguard.dessoi.cloud | https://adguard.dessoi.cloud/dns-query | ❌ | — | 1 |
| adguard.ef67daisuki.club | https://adguard.ef67daisuki.club/dns-query | ❌ | — | 1 |
| adguard.fresh-waffles.online | https://adguard.fresh-waffles.online/dns-query | ❌ | — | 1 |
| adguard.gbrossi.com.br | https://adguard.gbrossi.com.br/dns-query | ❌ | — | 1 |
| adguard.ihatemy.live | https://adguard.ihatemy.live/dns-query | ❌ | — | 1 |
| adguard.jfchenier.ca | https://adguard.jfchenier.ca/dns-query | ❌ | — | 1 |
| adguard.konikoni428.com | https://adguard.konikoni428.com/dns-query | ❌ | — | 1 |
| adguard.kss.ovh | https://adguard.kss.ovh/dns-query | ❌ | — | 1 |
| adguard.lege.despagne.net | https://adguard.lege.despagne.net/dns-query | ❌ | — | 1 |
| adguard.rowdyengeesje.nl | https://adguard.rowdyengeesje.nl/dns-query | ❌ | — | 1 |
| adguard.shuting.idv.tw | https://adguard.shuting.idv.tw/dns-query | ❌ | — | 1 |
| adguard.spaceindex.net | https://adguard.spaceindex.net/dns-query | ❌ | — | 1 |
| adguard.spyrisk.fr | https://adguard.spyrisk.fr/dns-query | ❌ | — | 1 |
| adguard.yamamoto.ren | https://adguard.yamamoto.ren/dns-query | ❌ | — | 1 |
| adguard1.jsanagustin.net | https://adguard1.jsanagustin.net/dns-query | ❌ | — | 1 |
| adguard1.leadmon.net | https://adguard1.leadmon.net/dns-query | ❌ | — | 1 |
| adtec.aidentec.top | https://adtec.aidentec.top/dns-query | ❌ | — | 1 |
| ag.ff0x.ca | https://ag.ff0x.ca/dns-query | ❌ | — | 1 |
| ag.ssrahul96.xyz | https://ag.ssrahul96.xyz/dns-query | ❌ | — | 1 |
| agh.xinfeng16m.top | https://agh.xinfeng16m.top/dns-query | ❌ | — | 1 |
| ams.nl.agh-dns.net | https://ams.nl.agh-dns.net/dns-query | ❌ | — | 1 |
| anycast.uncensoreddns.org | https://anycast.uncensoreddns.org/dns-query | ❌ | — | 1 |
| apne1.dns.terumi.club | https://apne1.dns.terumi.club/dns-query | ❌ | — | 1 |
| area51.mywire.org | https://area51.mywire.org/dns-query | ❌ | — | 1 |
| armorrush.eu.org | https://armorrush.eu.org/dns-query | ❌ | — | 1 |
| au02.dns4me.net | https://au02.dns4me.net | ❌ | — | 1 |
| awan.ftp.sh | https://awan.ftp.sh/dns-query | ❌ | — | 1 |
| awan.ftp.sh | https://awan.ftp.sh/no-vice | ❌ | — | 1 |
| awan.ftp.sh | https://awan.ftp.sh/noporn-cl | ❌ | — | 1 |
| awan.ftp.sh | https://awan.ftp.sh/unblocked | ❌ | — | 1 |
| blitz.ahadns.com | https://blitz.ahadns.com | ❌ | — | 1 |
| blitz.ahadns.com | https://blitz.ahadns.com/1 | ❌ | — | 1 |
| blockerads.multimediaconcept.fr | https://blockerads.multimediaconcept.fr/dns-query | ❌ | — | 1 |
| bluemood.me | https://bluemood.me/dns-query | ❌ | — | 1 |
| bvo.giize.com | https://bvo.giize.com/dns-query | ❌ | — | 1 |
| chaos.altendorfme.com | https://chaos.altendorfme.com/dns-query | ❌ | — | 1 |
| chewbacca.meganerd.nl | https://chewbacca.meganerd.nl/dns-query | ❌ | — | 1 |
| child.joindns4.eu | https://child.joindns4.eu/dns-query | ❌ | — | 1 |
| clientdns3.softcom.net | https://clientdns3.softcom.net/dns-query | ❌ | — | 1 |
| cloud.samutz.com | https://cloud.samutz.com/dns-query | ❌ | — | 1 |
| cloudns.bosco.ovh | https://cloudns.bosco.ovh/dns-query | ❌ | — | 1 |
| cluster-0.gac.edu | https://cluster-0.gac.edu/dns-query | ❌ | — | 1 |
| cluster-1.gac.edu | https://cluster-1.gac.edu/dns-query | ❌ | — | 1 |
| common.dot.dns.yandex.net | https://common.dot.dns.yandex.net/dns-query | ❌ | — | 1 |
| cossxiu.ga | https://cossxiu.ga/dns-query | ❌ | — | 1 |
| cvt-ic-us-adns-001.clearviewtechnology.net | https://cvt-ic-us-adns-001.clearviewtechnology.net/dns-query | ❌ | — | 1 |
| darkness.is.my.waifu.cz | https://darkness.is.my.waifu.cz/dns-query | ❌ | — | 1 |
| dart.kpsn.org | https://dart.kpsn.org/dns-query | ❌ | — | 1 |
| de.teradns.org | https://de.teradns.org/dns-query | ❌ | — | 1 |
| dgca.myds.me | https://dgca.myds.me/dns-query | ❌ | — | 1 |
| dns-doh.dnsforfamily.com | https://dns-doh.dnsforfamily.com/dns-query | ❌ | — | 1 |
| dns-east.tylerwahl.com | https://dns-east.tylerwahl.com/dns-query | ❌ | — | 1 |
| dns-nyc.aaflalo.me | https://dns-nyc.aaflalo.me/dns-query | ❌ | — | 1 |
| dns-public.ibakerserver.pt | https://dns-public.ibakerserver.pt/dns-query | ❌ | — | 1 |
| dns-secondary.cloudnx.cloud | https://dns-secondary.cloudnx.cloud/dns-query | ❌ | — | 1 |
| dns.1.bsh4.com | https://dns.1.bsh4.com/dns-query | ❌ | — | 1 |
| dns.163.com | https://dns.163.com/dns-query | ❌ | — | 1 |
| dns.209.wf | https://dns.209.wf/dns-query | ❌ | — | 1 |
| dns.240527.xyz | https://dns.240527.xyz | ❌ | — | 1 |
| dns.360.com | https://dns.360.com/dns-query | ❌ | — | 1 |
| dns.4-the.win | https://dns.4-the.win/dns-query | ❌ | — | 1 |
| dns.51dns.com | https://dns.51dns.com/dns-query | ❌ | — | 1 |
| dns.52306.org | https://dns.52306.org/dns-query | ❌ | — | 1 |
| dns.5ososea.com | https://dns.5ososea.com/dns-query | ❌ | — | 1 |
| dns.aa.net.uk | https://dns.aa.net.uk/dns-query | ❌ | — | 1 |
| dns.aaronplayzgaming.com | https://dns.aaronplayzgaming.com/dns-query | ❌ | — | 1 |
| dns.adrianlam.com | https://dns.adrianlam.com/dns-query | ❌ | — | 1 |
| dns.african | https://dns.african/dns-query | ❌ | — | 1 |
| dns.akamai.com | https://dns.akamai.com/dns-query | ❌ | — | 1 |
| dns.aliyun.com | https://dns.aliyun.com/dns-query | ❌ | — | 1 |
| dns.almir1904.eu | https://dns.almir1904.eu/dns-query | ❌ | — | 1 |
| dns.andrewnw.xyz | https://dns.andrewnw.xyz/dns-query | ❌ | — | 1 |
| dns.antarctic | https://dns.antarctic/dns-query | ❌ | — | 1 |
| dns.anycast | https://dns.anycast/dns-query | ❌ | — | 1 |
| dns.apigw.online | https://dns.apigw.online/dns-query | ❌ | — | 1 |
| dns.arabic | https://dns.arabic/dns-query | ❌ | — | 1 |
| dns.arctic | https://dns.arctic/dns-query | ❌ | — | 1 |
| dns.arpa | https://dns.arpa/dns-query | ❌ | — | 1 |
| dns.ascii | https://dns.ascii/dns-query | ❌ | — | 1 |
| dns.asian | https://dns.asian/dns-query | ❌ | — | 1 |
| dns.atlantic | https://dns.atlantic/dns-query | ❌ | — | 1 |
| dns.att.com | https://dns.att.com/dns-query | ❌ | — | 1 |
| dns.authoritative | https://dns.authoritative/dns-query | ❌ | — | 1 |
| dns.aws.com | https://dns.aws.com/dns-query | ❌ | — | 1 |
| dns.azure.com | https://dns.azure.com/dns-query | ❌ | — | 1 |
| dns.b612.me | https://dns.b612.me/dns-query | ❌ | — | 1 |
| dns.backup | https://dns.backup/dns-query | ❌ | — | 1 |
| dns.baidu.com | https://dns.baidu.com/dns-query | ❌ | — | 1 |
| dns.bengali | https://dns.bengali/dns-query | ❌ | — | 1 |
| dns.benpro.fr | https://dns.benpro.fr/dns-query | ❌ | — | 1 |
| dns.binary | https://dns.binary/dns-query | ❌ | — | 1 |
| dns.bitdefender.net | https://dns.bitdefender.net/dns-query | ❌ | — | 1 |
| dns.blokada.org | https://dns.blokada.org/dns-query | ❌ | — | 1 |
| dns.bobstrecansky.com | https://dns.bobstrecansky.com/dns-query | ❌ | — | 1 |
| dns.broadcast | https://dns.broadcast/dns-query | ❌ | — | 1 |
| dns.bw.i81.ru | https://dns.bw.i81.ru/dns-query | ❌ | — | 1 |
| dns.cache | https://dns.cache/dns-query | ❌ | — | 1 |
| dns.carson-family.com | https://dns.carson-family.com/dns-query | ❌ | — | 1 |
| dns.cctv.com | https://dns.cctv.com/dns-query | ❌ | — | 1 |
| dns.centesimal | https://dns.centesimal/dns-query | ❌ | — | 1 |
| dns.china.cn | https://dns.china.cn/dns-query | ❌ | — | 1 |
| dns.china.com.cn | https://dns.china.com.cn/dns-query | ❌ | — | 1 |
| dns.china.com | https://dns.china.com/dns-query | ❌ | — | 1 |
| dns.china.org.cn | https://dns.china.org.cn/dns-query | ❌ | — | 1 |
| dns.china.org | https://dns.china.org/dns-query | ❌ | — | 1 |
| dns.chinadaily.com.cn | https://dns.chinadaily.com.cn/dns-query | ❌ | — | 1 |
| dns.chinagate.cn | https://dns.chinagate.cn/dns-query | ❌ | — | 1 |
| dns.chinagate | https://dns.chinagate/dns-query | ❌ | — | 1 |
| dns.chinese | https://dns.chinese/dns-query | ❌ | — | 1 |
| dns.circl.lu | https://dns.circl.lu/dns-query | ❌ | — | 1 |
| dns.cisco.com | https://dns.cisco.com/dns-query | ❌ | — | 1 |
| dns.clanless.ovh | https://dns.clanless.ovh/dns-query | ❌ | — | 1 |
| dns.cloudns.net | https://dns.cloudns.net/dns-query | ❌ | — | 1 |
| dns.cm.cn | https://dns.cm.cn/dns-query | ❌ | — | 1 |
| dns.cn | https://dns.cn/dns-query | ❌ | — | 1 |
| dns.cnr.cn | https://dns.cnr.cn/dns-query | ❌ | — | 1 |
| dns.com | https://dns.com/dns-query | ❌ | — | 1 |
| dns.comcast.net | https://dns.comcast.net/dns-query | ❌ | — | 1 |
| dns.comeonjames.club | https://dns.comeonjames.club/dns-query | ❌ | — | 1 |
| dns.cretu.xyz | https://dns.cretu.xyz/dns-query | ❌ | — | 1 |
| dns.cri.cn | https://dns.cri.cn/dns-query | ❌ | — | 1 |
| dns.crownor.com | https://dns.crownor.com/dns-query | ❌ | — | 1 |
| dns.cryptomize.com | https://dns.cryptomize.com/dns-query | ❌ | — | 1 |
| dns.cwlys.com | https://dns.cwlys.com/dns-query | ❌ | — | 1 |
| dns.cynthialabs.net | https://dns.cynthialabs.net/dns-query | ❌ | — | 1 |
| dns.cyol.com | https://dns.cyol.com/dns-query | ❌ | — | 1 |
| dns.cyrillic | https://dns.cyrillic/dns-query | ❌ | — | 1 |
| dns.d96.info | https://dns.d96.info/dns-query | ❌ | — | 1 |
| dns.daw.dev | https://dns.daw.dev/dns-query | ❌ | — | 1 |
| dns.decimal | https://dns.decimal/dns-query | ❌ | — | 1 |
| dns.decisivedevops.com | https://dns.decisivedevops.com/dns-query | ❌ | — | 1 |
| dns.decloudus.com | https://dns.decloudus.com/dns-query | ❌ | — | 1 |
| dns.denary | https://dns.denary/dns-query | ❌ | — | 1 |
| dns.devanagari | https://dns.devanagari/dns-query | ❌ | — | 1 |
| dns.dgea.fr | https://dns.dgea.fr/dns-query | ❌ | — | 1 |
| dns.digitale-gesellschaft.ch | https://dns.digitale-gesellschaft.ch/dns-query | ❌ | — | 1 |
| dns.digitalocean.com | https://dns.digitalocean.com/dns-query | ❌ | — | 1 |
| dns.dns | https://dns.dns/dns-query | ❌ | — | 1 |
| dns.dnshome.de | https://dns.dnshome.de/dns-query | ❌ | — | 1 |
| dns.dnspod.cn | https://dns.dnspod.cn/dns-query | ❌ | — | 1 |
| dns.dnspod.com | https://dns.dnspod.com/dns-query | ❌ | — | 1 |
| dns.dnssec | https://dns.dnssec/dns-query | ❌ | — | 1 |
| dns.dnsvps.com | https://dns.dnsvps.com/dns-query | ❌ | — | 1 |
| dns.dnswarden.com | https://dns.dnswarden.com/adblock | ❌ | — | 1 |
| dns.dnswarden.com | https://dns.dnswarden.com/adultfilter | ❌ | — | 1 |
| dns.dnswarden.com | https://dns.dnswarden.com/uncensored | ❌ | — | 1 |
| dns.doh | https://dns.doh/dns-query | ❌ | — | 1 |
| dns.dot | https://dns.dot/dns-query | ❌ | — | 1 |
| dns.dreamhost.com | https://dns.dreamhost.com/dns-query | ❌ | — | 1 |
| dns.duodecimal | https://dns.duodecimal/dns-query | ❌ | — | 1 |
| dns.dutchwhite.nl | https://dns.dutchwhite.nl/dns-query | ❌ | — | 1 |
| dns.ebner.tech | https://dns.ebner.tech/dns-query | ❌ | — | 1 |
| dns.ecns.cn | https://dns.ecns.cn/dns-query | ❌ | — | 1 |
| dns.edu | https://dns.edu/dns-query | ❌ | — | 1 |
| dns.ellichua.com | https://dns.ellichua.com/dns-query | ❌ | — | 1 |
| dns.emiliyan.com | https://dns.emiliyan.com/dns-query | ❌ | — | 1 |
| dns.european | https://dns.european/dns-query | ❌ | — | 1 |
| dns.faze.dev | https://dns.faze.dev/dns-query | ❌ | — | 1 |
| dns.filipccz.eu | https://dns.filipccz.eu/dns-query | ❌ | — | 1 |
| dns.flwagners.com | https://dns.flwagners.com/dns-query | ❌ | — | 1 |
| dns.forwarder | https://dns.forwarder/dns-query | ❌ | — | 1 |
| dns.foximao.cn | https://dns.foximao.cn/dns-query | ❌ | — | 1 |
| dns.gateway | https://dns.gateway/dns-query | ❌ | — | 1 |
| dns.gcp.com | https://dns.gcp.com/dns-query | ❌ | — | 1 |
| dns.gmw.cn | https://dns.gmw.cn/dns-query | ❌ | — | 1 |
| dns.gnb09.id | https://dns.gnb09.id/dns-query | ❌ | — | 1 |
| dns.godaddy.com | https://dns.godaddy.com/dns-query | ❌ | — | 1 |
| dns.goldplate.org | https://dns.goldplate.org/dns-query | ❌ | — | 1 |
| dns.gov | https://dns.gov/dns-query | ❌ | — | 1 |
| dns.greek | https://dns.greek/dns-query | ❌ | — | 1 |
| dns.hafidzradhival.my.id | https://dns.hafidzradhival.my.id/dns-query | ❌ | — | 1 |
| dns.hanahira.dev | https://dns.hanahira.dev::4433/dns-query | ❌ | — | 1 |
| dns.hangul | https://dns.hangul/dns-query | ❌ | — | 1 |
| dns.hanja | https://dns.hanja/dns-query | ❌ | — | 1 |
| dns.haoxuan.xyz | https://dns.haoxuan.xyz/dns-query | ❌ | — | 1 |
| dns.hebrew | https://dns.hebrew/dns-query | ❌ | — | 1 |
| dns.hetzner.com | https://dns.hetzner.com/dns-query | ❌ | — | 1 |
| dns.hexadecimal | https://dns.hexadecimal/dns-query | ❌ | — | 1 |
| dns.hiragana | https://dns.hiragana/dns-query | ❌ | — | 1 |
| dns.hk.china.com | https://dns.hk.china.com/dns-query | ❌ | — | 1 |
| dns.hk | https://dns.hk/dns-query | ❌ | — | 1 |
| dns.huanqiu.com | https://dns.huanqiu.com/dns-query | ❌ | — | 1 |
| dns.iamninja.ru | https://dns.iamninja.ru/dns-query | ❌ | — | 1 |
| dns.ibm.com | https://dns.ibm.com/dns-query | ❌ | — | 1 |
| dns.ifeng.com | https://dns.ifeng.com/dns-query | ❌ | — | 1 |
| dns.indian | https://dns.indian/dns-query | ❌ | — | 1 |
| dns.indust.me | https://dns.indust.me/dns-query | ❌ | — | 1 |
| dns.int | https://dns.int/dns-query | ❌ | — | 1 |
| dns.invisv.com | https://dns.invisv.com/dns-query | ❌ | — | 1 |
| dns.ipv6dns.com | https://dns.ipv6dns.com/dns-query | ❌ | — | 1 |
| dns.itdept.pro | https://dns.itdept.pro/dns-query | ❌ | — | 1 |
| dns.japanese | https://dns.japanese/dns-query | ❌ | — | 1 |
| dns.jd.com | https://dns.jd.com/dns-query | ❌ | — | 1 |
| dns.joaofidelix.com.br | https://dns.joaofidelix.com.br/dns-query | ❌ | — | 1 |
| dns.jucker.engineering | https://dns.jucker.engineering/dns-query | ❌ | — | 1 |
| dns.kanji | https://dns.kanji/dns-query | ❌ | — | 1 |
| dns.karl.one | https://dns.karl.one/dns-query | ❌ | — | 1 |
| dns.katakana | https://dns.katakana/dns-query | ❌ | — | 1 |
| dns.keweon.center | https://dns.keweon.center/dns-query | ❌ | — | 1 |
| dns.korean | https://dns.korean/dns-query | ❌ | — | 1 |
| dns.latin | https://dns.latin/dns-query | ❌ | — | 1 |
| dns.linkr.ninja | https://dns.linkr.ninja/dns-query | ❌ | — | 1 |
| dns.linode.com | https://dns.linode.com/dns-query | ❌ | — | 1 |
| dns.localhost | https://dns.localhost/dns-query | ❌ | — | 1 |
| dns.lsho.top | https://dns.lsho.top::444/dns-query | ❌ | — | 1 |
| dns.maolaohei.xyz | https://dns.maolaohei.xyz/dns-query | ❌ | — | 1 |
| dns.mil | https://dns.mil/dns-query | ❌ | — | 1 |
| dns.millesimal | https://dns.millesimal/dns-query | ❌ | — | 1 |
| dns.mipauns.com | https://dns.mipauns.com/dns-query | ❌ | — | 1 |
| dns.mirror | https://dns.mirror/dns-query | ❌ | — | 1 |
| dns.mo.china.com | https://dns.mo.china.com/dns-query | ❌ | — | 1 |
| dns.mo | https://dns.mo/dns-query | ❌ | — | 1 |
| dns.molinero.dev | https://dns.molinero.dev/dns-query | ❌ | — | 1 |
| dns.moonssif.com | https://dns.moonssif.com/dns-query | ❌ | — | 1 |
| dns.msxnet.ru | https://dns.msxnet.ru/dns-query | ❌ | — | 1 |
| dns.mullvad.net | https://dns.mullvad.net/dns-query | ❌ | — | 1 |
| dns.multicast | https://dns.multicast/dns-query | ❌ | — | 1 |
| dns.murgi.de | https://dns.murgi.de/dns-query | ❌ | — | 1 |
| dns.muxinghe.cn | https://dns.muxinghe.cn/dns-query | ❌ | — | 1 |
| dns.mzrme.cn | https://dns.mzrme.cn/dns-query | ❌ | — | 1 |
| dns.namecheap.com | https://dns.namecheap.com/dns-query | ❌ | — | 1 |
| dns.nameserver | https://dns.nameserver/dns-query | ❌ | — | 1 |
| dns.net | https://dns.net/dns-query | ❌ | — | 1 |
| dns.ngc7331.top | https://dns.ngc7331.top/dns-query | ❌ | — | 1 |
| dns.nhtsky.com | https://dns.nhtsky.com/dns-query | ❌ | — | 1 |
| dns.nonary | https://dns.nonary/dns-query | ❌ | — | 1 |
| dns.northamerican | https://dns.northamerican/dns-query | ❌ | — | 1 |
| dns.oceanic | https://dns.oceanic/dns-query | ❌ | — | 1 |
| dns.octal | https://dns.octal/dns-query | ❌ | — | 1 |
| dns.octonary | https://dns.octonary/dns-query | ❌ | — | 1 |
| dns.opnsource.com.au | https://dns.opnsource.com.au/dns-query | ❌ | — | 1 |
| dns.oracle.com | https://dns.oracle.com/dns-query | ❌ | — | 1 |
| dns.org | https://dns.org/dns-query | ❌ | — | 1 |
| dns.ovh.com | https://dns.ovh.com/dns-query | ❌ | — | 1 |
| dns.pacific | https://dns.pacific/dns-query | ❌ | — | 1 |
| dns.people.com.cn | https://dns.people.com.cn/dns-query | ❌ | — | 1 |
| dns.pinyin | https://dns.pinyin/dns-query | ❌ | — | 1 |
| dns.pirate.com | https://dns.pirate.com/dns-query | ❌ | — | 1 |
| dns.primary | https://dns.primary/dns-query | ❌ | — | 1 |
| dns.privado.ovh | https://dns.privado.ovh/dns-query | ❌ | — | 1 |
| dns.privilab.net | https://dns.privilab.net/dns-query | ❌ | — | 1 |
| dns.proxy | https://dns.proxy/dns-query | ❌ | — | 1 |
| dns.purbalinggakab.go.id | https://dns.purbalinggakab.go.id/dns-query | ❌ | — | 1 |
| dns.qq.com | https://dns.qq.com/dns-query | ❌ | — | 1 |
| dns.quad9.net | https://dns.quad9.net/dns-query | ❌ | — | 1 |
| dns.quaternary | https://dns.quaternary/dns-query | ❌ | — | 1 |
| dns.quinary | https://dns.quinary/dns-query | ❌ | — | 1 |
| dns.rackspace.com | https://dns.rackspace.com/dns-query | ❌ | — | 1 |
| dns.reckoningslug.name | https://dns.reckoningslug.name/dns-query | ❌ | — | 1 |
| dns.recursive | https://dns.recursive/dns-query | ❌ | — | 1 |
| dns.recursor | https://dns.recursor/dns-query | ❌ | — | 1 |
| dns.relay | https://dns.relay/dns-query | ❌ | — | 1 |
| dns.resolver | https://dns.resolver/dns-query | ❌ | — | 1 |
| dns.rkjha.com.np | https://dns.rkjha.com.np/dns-query | ❌ | — | 1 |
| dns.ronc.ru | https://dns.ronc.ru/dns-query | ❌ | — | 1 |
| dns.root | https://dns.root/dns-query | ❌ | — | 1 |
| dns.router | https://dns.router/dns-query | ❌ | — | 1 |
| dns.safeith.com | https://dns.safeith.com/dns-query | ❌ | — | 1 |
| dns.secondary | https://dns.secondary/dns-query | ❌ | — | 1 |
| dns.sellan.fr | https://dns.sellan.fr/dns-query | ❌ | — | 1 |
| dns.senary | https://dns.senary/dns-query | ❌ | — | 1 |
| dns.septenary | https://dns.septenary/dns-query | ❌ | — | 1 |
| dns.shecan.ir | https://dns.shecan.ir/dns-query | ❌ | — | 1 |
| dns.silentlybren.com | https://dns.silentlybren.com/dns-query | ❌ | — | 1 |
| dns.simplified | https://dns.simplified/dns-query | ❌ | — | 1 |
| dns.sina.com | https://dns.sina.com/dns-query | ❌ | — | 1 |
| dns.siry.de | https://dns.siry.de/dns-query | ❌ | — | 1 |
| dns.sohu.com | https://dns.sohu.com/dns-query | ❌ | — | 1 |
| dns.southamerican | https://dns.southamerican/dns-query | ❌ | — | 1 |
| dns.spil.co.id | https://dns.spil.co.id/dns-query | ❌ | — | 1 |
| dns.stvsk.ml | https://dns.stvsk.ml/dns-query | ❌ | — | 1 |
| dns.supercluster.io | https://dns.supercluster.io/dns-query | ❌ | — | 1 |
| dns.surfshark.com | https://dns.surfshark.com/dns-query | ❌ | — | 1 |
| dns.switch.ch | https://dns.switch.ch/dns-query | ❌ | — | 1 |
| dns.switch | https://dns.switch/dns-query | ❌ | — | 1 |
| dns.t53.de | https://dns.t53.de/dns-query | ❌ | — | 1 |
| dns.taiwan.cn | https://dns.taiwan.cn/dns-query | ❌ | — | 1 |
| dns.taiwan | https://dns.taiwan/dns-query | ❌ | — | 1 |
| dns.tamil | https://dns.tamil/dns-query | ❌ | — | 1 |
| dns.taobao.com | https://dns.taobao.com/dns-query | ❌ | — | 1 |
| dns.telekom.de | https://dns.telekom.de/dns-query | ❌ | — | 1 |
| dns.tencent.com | https://dns.tencent.com/dns-query | ❌ | — | 1 |
| dns.tertiary | https://dns.tertiary/dns-query | ❌ | — | 1 |
| dns.thai | https://dns.thai/dns-query | ❌ | — | 1 |
| dns.therifleman.name | https://dns.therifleman.name/dns-query | ❌ | — | 1 |
| dns.timochan.cn | https://dns.timochan.cn/dns-query | ❌ | — | 1 |
| dns.tracker.ink | https://dns.tracker.ink/dns-query | ❌ | — | 1 |
| dns.traditional | https://dns.traditional/dns-query | ❌ | — | 1 |
| dns.truong.fi | https://dns.truong.fi/dns-query | ❌ | — | 1 |
| dns.tw.china.com | https://dns.tw.china.com/dns-query | ❌ | — | 1 |
| dns.tw | https://dns.tw/dns-query | ❌ | — | 1 |
| dns.unicast | https://dns.unicast/dns-query | ❌ | — | 1 |
| dns.unicode | https://dns.unicode/dns-query | ❌ | — | 1 |
| dns.uplenk.com | https://dns.uplenk.com/dns-query | ❌ | — | 1 |
| dns.verizon.com | https://dns.verizon.com/dns-query | ❌ | — | 1 |
| dns.vietnamese | https://dns.vietnamese/dns-query | ❌ | — | 1 |
| dns.vigesimal | https://dns.vigesimal/dns-query | ❌ | — | 1 |
| dns.vishalk.com | https://dns.vishalk.com/dns-query | ❌ | — | 1 |
| dns.vmath.my.id | https://dns.vmath.my.id/dns-query | ❌ | — | 1 |
| dns.vultr.com | https://dns.vultr.com/dns-query | ❌ | — | 1 |
| dns.wakgood.net | https://dns.wakgood.net/dns-query | ❌ | — | 1 |
| dns.webstor.net | https://dns.webstor.net/dns-query | ❌ | — | 1 |
| dns.weibo.com | https://dns.weibo.com/dns-query | ❌ | — | 1 |
| dns.worthmind.net | https://dns.worthmind.net/dns-query | ❌ | — | 1 |
| dns.xinhuanet.com | https://dns.xinhuanet.com/dns-query | ❌ | — | 1 |
| dns.xunlei.com | https://dns.xunlei.com/dns-query | ❌ | — | 1 |
| dns.yameenassotally.com | https://dns.yameenassotally.com/dns-query | ❌ | — | 1 |
| dns.youni.win | https://dns.youni.win/dns-query | ❌ | — | 1 |
| dns.yunmoc.top | https://dns.yunmoc.top/dns-query | ❌ | — | 1 |
| dns.zhuyin | https://dns.zhuyin/dns-query | ❌ | — | 1 |
| dns.zxi7.cn | https://dns.zxi7.cn/dns-query | ❌ | — | 1 |
| dns0.eu | https://dns0.eu | ❌ | — | 1 |
| dns0.eu | https://dns0.eu/dns-query | ❌ | — | 1 |
| dns1.dnscrypt.ca | https://dns1.dnscrypt.ca::453/dns-query | ❌ | — | 1 |
| dns1.in-berlin.de | https://dns1.in-berlin.de/dns-query | ❌ | — | 1 |
| dns1.nielsdb.be | https://dns1.nielsdb.be/dns-query | ❌ | — | 1 |
| dns1.techeasy.org | https://dns1.techeasy.org/dns-query | ❌ | — | 1 |
| dns10.quad9.net | https://dns10.quad9.net/dns-query | ❌ | — | 1 |
| dns11.quad9.net | https://dns11.quad9.net/dns-query | ❌ | — | 1 |
| dns140.zhhz.cc | https://dns140.zhhz.cc/dns-query | ❌ | — | 1 |
| dns168.zhhz.cc | https://dns168.zhhz.cc/dns-query | ❌ | — | 1 |
| dns2.cbio.top | https://dns2.cbio.top/dns-query | ❌ | — | 1 |
| dns2.gms.net.id | https://dns2.gms.net.id/dns-query | ❌ | — | 1 |
| dns8.org | https://dns8.org/dns-query | ❌ | — | 1 |
| dnsenc.com | https://dnsenc.com/dns-query | ❌ | — | 1 |
| dnsnl-noads.alekberg.net | https://dnsnl-noads.alekberg.net/dns-query | ❌ | — | 1 |
| dnsnl.alekberg.net | https://dnsnl.alekberg.net/dns-query | ❌ | — | 1 |
| dnsse-noads.alekberg.net | https://dnsse-noads.alekberg.net/dns-query | ❌ | — | 1 |
| dnsse.alekberg.net | https://dnsse.alekberg.net/dns-query | ❌ | — | 1 |
| dnstls.mobik.com | https://dnstls.mobik.com/dns-query | ❌ | — | 1 |
| dnsvps.familiamv.ml | https://dnsvps.familiamv.ml/dns-query | ❌ | — | 1 |
| do.shimul.me | https://do.shimul.me/dns-query | ❌ | — | 1 |
| doh-01.spectrum.com | https://doh-01.spectrum.com/dns-query | ❌ | — | 1 |
| doh-02.spectrum.com | https://doh-02.spectrum.com/dns-query | ❌ | — | 1 |
| doh-ch.blahdns.com | https://doh-ch.blahdns.com/dns-query | ❌ | — | 1 |
| doh-de.blahdns.com | https://doh-de.blahdns.com/dns-query | ❌ | — | 1 |
| doh-fi.blahdns.com | https://doh-fi.blahdns.com/dns-query | ❌ | — | 1 |
| doh-primary-pool.detoxifypornblocker.com | https://doh-primary-pool.detoxifypornblocker.com/dns-query | ❌ | — | 1 |
| doh.30x.me | https://doh.30x.me/dns-query | ❌ | — | 1 |
| doh.apad.pro | https://doh.apad.pro/dns-query | ❌ | — | 1 |
| doh.applied-privacy.net | https://doh.applied-privacy.net/query | ❌ | — | 1 |
| doh.boje8.me | https://doh.boje8.me/dns-query | ❌ | — | 1 |
| doh.bortzmeyer.fr | https://doh.bortzmeyer.fr | ❌ | — | 1 |
| doh.bt.com | https://doh.bt.com | ❌ | — | 1 |
| doh.centraleu.pi-dns.com | https://doh.centraleu.pi-dns.com | ❌ | — | 1 |
| doh.cert.ee | https://doh.cert.ee/dns-query | ❌ | — | 1 |
| doh.datacore.ch | https://doh.datacore.ch/dns-query | ❌ | — | 1 |
| doh.dns1.lonet.org | https://doh.dns1.lonet.org/dns-query | ❌ | — | 1 |
| doh.dns4all.eu | https://doh.dns4all.eu/dns-query | ❌ | — | 1 |
| doh.dscloud.me | https://doh.dscloud.me/dns-query | ❌ | — | 1 |
| doh.gcp.pathofgrace.com | https://doh.gcp.pathofgrace.com/dns-query | ❌ | — | 1 |
| doh.ibr.cs.tu-bs.de | https://doh.ibr.cs.tu-bs.de/dns-query | ❌ | — | 1 |
| doh.killtw.im | https://doh.killtw.im/dns-query | ❌ | — | 1 |
| doh.lv | https://doh.lv/dns-query | ❌ | — | 1 |
| doh.moeyk.com | https://doh.moeyk.com/dns-query | ❌ | — | 1 |
| doh.mullvad.net | https://doh.mullvad.net/dns-query | ❌ | — | 1 |
| doh.nic.lv | https://doh.nic.lv/dns-query | ❌ | — | 1 |
| doh.nl.ahadns.net | https://doh.nl.ahadns.net/dns-query | ❌ | — | 1 |
| doh.onedns.net | https://doh.onedns.net/dns-query | ❌ | — | 1 |
| doh.sungai.stream | https://doh.sungai.stream/dns-query | ❌ | — | 1 |
| doh.syshero.org | https://doh.syshero.org/dns-query | ❌ | — | 1 |
| doh.vpnglobal.my.id | https://doh.vpnglobal.my.id/dns-query | ❌ | — | 1 |
| doh.xfinity.com | https://doh.xfinity.com/dns-query | ❌ | — | 1 |
| doh2.gslb2.xfinity.com | https://doh2.gslb2.xfinity.com/dns-query | ❌ | — | 1 |
| edgy-dns.com | https://edgy-dns.com/dns-query | ❌ | — | 1 |
| esel.stusta.mhn.de | https://esel.stusta.mhn.de/dns-query | ❌ | — | 1 |
| eu1.dns.lavate.ch | https://eu1.dns.lavate.ch/dns-query | ❌ | — | 1 |
| externalmobiel.lekdijk.online | https://externalmobiel.lekdijk.online/dns-query | ❌ | — | 1 |
| family.5ososea.com | https://family.5ososea.com/dns-query | ❌ | — | 1 |
| family.canadianshield.cira.ca | https://family.canadianshield.cira.ca/dns-query | ❌ | — | 1 |
| fr-dns1.bancuh.com | https://fr-dns1.bancuh.com/dns-query | ❌ | — | 1 |
| free.shecan.ir | https://free.shecan.ir/dns-query | ❌ | — | 1 |
| gateway.fomichev.cloud | https://gateway.fomichev.cloud/dns-query | ❌ | — | 1 |
| guard.sntrk.ru | https://guard.sntrk.ru/dns-query | ❌ | — | 1 |
| gztech.me | https://gztech.me/dns-query | ❌ | — | 1 |
| hermes.ohai.ca | https://hermes.ohai.ca/dns-query | ❌ | — | 1 |
| hole.elbschloss.xyz | https://hole.elbschloss.xyz/dns-query | ❌ | — | 1 |
| home27.duckdns.org | https://home27.duckdns.org/dns-query | ❌ | — | 1 |
| hoofoo.icu | https://hoofoo.icu/dns-query | ❌ | — | 1 |
| ihctw.synology.me | https://ihctw.synology.me/dns-query | ❌ | — | 1 |
| irre.li | https://irre.li/dns-query | ❌ | — | 1 |
| ivnkn.xyz | https://ivnkn.xyz/dns-query | ❌ | — | 1 |
| jp-dns1.bancuh.com | https://jp-dns1.bancuh.com/dns-query | ❌ | — | 1 |
| jp.68360612.xyz | https://jp.68360612.xyz/dns-query | ❌ | — | 1 |
| jp.tiar.app | https://jp.tiar.app/dns-query | ❌ | — | 1 |
| jp.tiarap.org | https://jp.tiarap.org/dns-query | ❌ | — | 1 |
| jurre-home.duckdns.org | https://jurre-home.duckdns.org/dns-query | ❌ | — | 1 |
| kaitain.restena.lu | https://kaitain.restena.lu/dns-query | ❌ | — | 1 |
| keithchung.hopto.org | https://keithchung.hopto.org/dns-query | ❌ | — | 1 |
| kids.5ososea.com | https://kids.5ososea.com/dns-query | ❌ | — | 1 |
| kids.dns0.eu | https://kids.dns0.eu | ❌ | — | 1 |
| kids.dns0.eu | https://kids.dns0.eu/dns-query | ❌ | — | 1 |
| kilabit.info | https://kilabit.info/dns-query | ❌ | — | 1 |
| killads.vpms.xyz | https://killads.vpms.xyz/dns-query | ❌ | — | 1 |
| korzhov.dev | https://korzhov.dev/dns-query | ❌ | — | 1 |
| krtekvpn.duckdns.org | https://krtekvpn.duckdns.org/dns-query | ❌ | — | 1 |
| lastentarvike.fi | https://lastentarvike.fi/dns-query | ❌ | — | 1 |
| lindung.pp.ua | https://lindung.pp.ua/dns-query | ❌ | — | 1 |
| lindung.pp.ua | https://lindung.pp.ua/family | ❌ | — | 1 |
| lion.yazilimatolye.com | https://lion.yazilimatolye.com/dns-query | ❌ | — | 1 |
| mail.data.haus | https://mail.data.haus/dns-query | ❌ | — | 1 |
| mainframe.dewed.de | https://mainframe.dewed.de/dns-query | ❌ | — | 1 |
| msr177.com | https://msr177.com/dns-query | ❌ | — | 1 |
| muli.stusta.mhn.de | https://muli.stusta.mhn.de/dns-query | ❌ | — | 1 |
| n0.eu | https://n0.eu/dns-query | ❌ | — | 1 |
| n5.lsasss.com | https://n5.lsasss.com/dns-query | ❌ | — | 1 |
| noads.imbuffering.com | https://noads.imbuffering.com/dns-query | ❌ | — | 1 |
| ns0.fdn.fr | https://ns0.fdn.fr/dns-query | ❌ | — | 1 |
| ns1.fdn.fr | https://ns1.fdn.fr/dns-query | ❌ | — | 1 |
| ns1.flodns.net | https://ns1.flodns.net/dns-query | ❌ | — | 1 |
| ns1.qquack.org | https://ns1.qquack.org/dns-query | ❌ | — | 1 |
| ns2.flodns.net | https://ns2.flodns.net/dns-query | ❌ | — | 1 |
| ns3.bit-trail.nl | https://ns3.bit-trail.nl/dns-query | ❌ | — | 1 |
| ns3.com | https://ns3.com/dns-query | ❌ | — | 1 |
| ns3.cx | https://ns3.cx/dns-query | ❌ | — | 1 |
| ns3.link | https://ns3.link/dns-query | ❌ | — | 1 |
| o.rsaikat.com | https://o.rsaikat.com/dns-query | ❌ | — | 1 |
| o1.lt | https://o1.lt/dns-query | ❌ | — | 1 |
| odvr.nic.cz | https://odvr.nic.cz/dns-query | ❌ | — | 1 |
| odvr.nic.cz | https://odvr.nic.cz/doh | ❌ | — | 1 |
| open-resolver1.unima.ac.id | https://open-resolver1.unima.ac.id/dns-query | ❌ | — | 1 |
| open.dns0.eu | https://open.dns0.eu | ❌ | — | 1 |
| ora.yingroad.top | https://ora.yingroad.top/dns-query | ❌ | — | 1 |
| orau.lz0724.com | https://orau.lz0724.com/dns-query | ❌ | — | 1 |
| ordns.he.net | https://ordns.he.net/dns-query | ❌ | — | 1 |
| osefcorp.duckdns.org | https://osefcorp.duckdns.org/dns-query | ❌ | — | 1 |
| pdns.faelix.net | https://pdns.faelix.net/ | ❌ | — | 1 |
| pi1.node15.com | https://pi1.node15.com/dns-query | ❌ | — | 1 |
| pihole.datamatter.co.za | https://pihole.datamatter.co.za/dns-query | ❌ | — | 1 |
| pihole4.hoerli.net | https://pihole4.hoerli.net/dns-query | ❌ | — | 1 |
| private.canadianshield.cira.ca | https://private.canadianshield.cira.ca/dns-query | ❌ | — | 1 |
| pro.shecan.ir | https://pro.shecan.ir/dns-query | ❌ | — | 1 |
| protected.canadianshield.cira.ca | https://protected.canadianshield.cira.ca/dns-query | ❌ | — | 1 |
| protective.joindns4.eu | https://protective.joindns4.eu/dns-query | ❌ | — | 1 |
| ps1.modr.club | https://ps1.modr.club/dns-query | ❌ | — | 1 |
| puredns.org | https://puredns.org/dns-query | ❌ | — | 1 |
| r1bnc.com | https://r1bnc.com/dns-query | ❌ | — | 1 |
| rayneau.fr | https://rayneau.fr/dns-query | ❌ | — | 1 |
| rdns.faelix.net | https://rdns.faelix.net/ | ❌ | — | 1 |
| res-acst1.absolight.net | https://res-acst1.absolight.net/dns-query | ❌ | — | 1 |
| res-acst3.absolight.net | https://res-acst3.absolight.net/dns-query | ❌ | — | 1 |
| resolver.noaddns.com | https://resolver.noaddns.com/dns-query | ❌ | — | 1 |
| resolver.r0cket.net | https://resolver.r0cket.net/dns-query | ❌ | — | 1 |
| resolver.unstoppable.io | https://resolver.unstoppable.io/dns-query | ❌ | — | 1 |
| resolver1.absolight.net | https://resolver1.absolight.net/dns-query | ❌ | — | 1 |
| resolver3.absolight.net | https://resolver3.absolight.net/dns-query | ❌ | — | 1 |
| safe.dot.dns.yandex.net | https://safe.dot.dns.yandex.net/dns-query | ❌ | — | 1 |
| sbdns.co.in | https://sbdns.co.in/dns-query | ❌ | — | 1 |
| secure.avastdns.com | https://secure.avastdns.com/dns-query | ❌ | — | 1 |
| secure.onedns.cc | https://secure.onedns.cc/dns-query | ❌ | — | 1 |
| securedns.vendorvista.xyz | https://securedns.vendorvista.xyz/dns-query | ❌ | — | 1 |
| sg-dns1.bancuh.com | https://sg-dns1.bancuh.com/dns-query | ❌ | — | 1 |
| shalenkov.dev | https://shalenkov.dev/dns-query | ❌ | — | 1 |
| sink.nolo.ltd | https://sink.nolo.ltd/dns-query | ❌ | — | 1 |
| sitdns.com | https://sitdns.com/dns-query | ❌ | — | 1 |
| storydoh.kinergetica.com | https://storydoh.kinergetica.com/dns-query | ❌ | — | 1 |
| surt.ml | https://surt.ml/dns-query | ❌ | — | 1 |
| syd.adfilter.net | https://syd.adfilter.net/dns-query | ❌ | — | 1 |
| thanos.pleumkungz.com | https://thanos.pleumkungz.com/dns-query | ❌ | — | 1 |
| timmes.nl | https://timmes.nl/dns-query | ❌ | — | 1 |
| tj.jamesxue.xyz | https://tj.jamesxue.xyz/dns-query | ❌ | — | 1 |
| tk31z.com | https://tk31z.com/dns-query | ❌ | — | 1 |
| ttag.dns.nomu.pw | https://ttag.dns.nomu.pw/dns-query | ❌ | — | 1 |
| tungdnsne.duckdns.org | https://tungdnsne.duckdns.org/dns-query | ❌ | — | 1 |
| typaza.com | https://typaza.com/dns-query | ❌ | — | 1 |
| ueni.dyndns.org | https://ueni.dyndns.org/dns-query | ❌ | — | 1 |
| unfiltered.joindns4.eu | https://unfiltered.joindns4.eu/dns-query | ❌ | — | 1 |
| us-ny-alula.heliumcloud.cc | https://us-ny-alula.heliumcloud.cc/dns-query | ❌ | — | 1 |
| v2.xm706v.com | https://v2.xm706v.com/dns-query | ❌ | — | 1 |
| virga.pp.ua | https://virga.pp.ua/dns-query | ❌ | — | 1 |
| virga.pp.ua | https://virga.pp.ua/porn | ❌ | — | 1 |
| vpn.gosami.xyz | https://vpn.gosami.xyz/dns-query | ❌ | — | 1 |
| vpn.vokuev.org | https://vpn.vokuev.org/dns-query | ❌ | — | 1 |
| wantaquddin.com | https://wantaquddin.com/dns-query | ❌ | — | 1 |
| www.aizi.app | https://www.aizi.app/dns-query | ❌ | — | 1 |
| www.dnsadguard.co.uk | https://www.dnsadguard.co.uk/dns-query | ❌ | — | 1 |
| www.muxyuji.ru | https://www.muxyuji.ru/dns-query | ❌ | — | 1 |
| www.nilanjan.rocks | https://www.nilanjan.rocks/dns-query | ❌ | — | 1 |
| xenergy.cc | https://xenergy.cc/dns-query | ❌ | — | 1 |
| xray.krnl.eu | https://xray.krnl.eu/dns-query | ❌ | — | 1 |
| yarp.lefolgoc.net | https://yarp.lefolgoc.net/dns-query | ❌ | — | 1 |
| ychen.cf | https://ychen.cf/dns-query | ❌ | — | 1 |
| ychen.ga | https://ychen.ga/dns-query | ❌ | — | 1 |
| zero.dns0.eu | https://zero.dns0.eu | ❌ | — | 1 |
| zero.dns0.eu | https://zero.dns0.eu/dns-query | ❌ | — | 1 |
| zxcvb.pp.ua | https://zxcvb.pp.ua/dns-query | ❌ | — | 1 |

</details>

## How this list is maintained

- [`check_doh.py`](check_doh.py) tests every endpoint monthly (RFC 8484 GET, then POST, then dns-json) and regenerates this README.
- [`data/status-history.json`](data/status-history.json) tracks consecutive failures; 20 in a row (20 months) moves a provider to the archive.
- [`data/curated.json`](data/curated.json) is the recommended table above; [`DoH provider URLs.txt`](DoH%20provider%20URLs.txt) is the full machine-readable list.
- Spec: [RFC 8484](https://tools.ietf.org/html/rfc8484). Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
