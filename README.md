<div align="center">

# NekoBox for Android

![Android 7.0+](https://img.shields.io/badge/Android-7.0%2B-3DDC84?style=flat-square&logo=android&logoColor=white)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-0A7BBB?style=flat-square)](LICENSE)
[![Add to Obtainium][obtainium-badge]][obtainium]

</div>

[English](README.en.md) | 简体中文

[obtainium-badge]:
  https://img.shields.io/badge/Add_to-Obtainium-6750A4?style=flat-square
[obtainium]:
  https://apps.obtainium.imranr.dev/redirect?r=obtainium%3A%2F%2Fadd%2Fhttps%3A%2F%2Fgithub.com%2FTaIn-cy%2FNekoBox

## 目录

- [免责声明](#免责声明)
- [下载](#下载)
- [协议](#协议)
  - [Tailscale](#tailscale)
  - [Nebula](#nebula)
  - [Tailcat](#tailcat)
- [订阅](#订阅)
  - [服务商元数据](#服务商元数据)
- [DNS 过滤](#dns-过滤)
- [路由](#路由)
  - [路由配置文件](#路由配置文件)
- [泄漏防护](#泄漏防护)
- [自动化、分享与诊断](#自动化分享与诊断)
- [主屏幕](#主屏幕)
- [本地 API](#本地-api)
- [使用情况与崩溃报告](#使用情况与崩溃报告)
- [许可证](#许可证)

## 免责声明

本项目的唯一目的是技术研究。它不提供任何网络代理服务。请勿将其用于任何违反当地法律法规的行为。使用本项目的一切风险由您自行承担。作者可随时更改、更新或删除本项目或其内容的任何部分，恕不另行通知。

## 下载

从 [Releases 页面](https://github.com/TaIn-cy/NekoBox/releases) 下载适合您设备处理器的 APK。

不要从 Google Play 安装 NekoBox。自 2024 年 5 月起，该应用列表已被第三方控制，其构建为闭源。

安装后，应用每天检查一次 GitHub 上是否有新版本（连接代理时通过代理检查）。发现新版本时，主页会弹出通知和横幅提示更新。更新会下载适合您处理器的 APK，按发布时公布的 SHA-256 以及本应用的签名密钥进行校验，然后安装。首次更新时，Android 会询问是否允许 NekoBox 安装应用。如需停止每日检查，请在「设置 > 高级」中关闭「自动检查更新」。

## 协议

| 分组 | 协议 |
| --- | --- |
| 标准 | SOCKS 4、4a 和 5，HTTP，HTTPS，SSH |
| Shadowsocks 与 V2Ray | Shadowsocks，ShadowsocksR，VMess，VLESS，Trojan |
| TLS 与多路复用 | AnyTLS，ShadowTLS，Snell 1 至 5 |
| QUIC | Hysteria 2，TUIC 5，Juicity |
| WireGuard | WireGuard，AmneziaWG，Tailscale |
| 您自己的电脑 | Tailcat，用于您选定的应用 |
| 内置客户端 | NaïveProxy，Mieru |
| VPN 客户端 | OpenVPN、OpenConnect、IKEv2 和 SSTP |
| HTTP 隧道 | TrustTunnel、MASQUE CONNECT-IP 和 WARP MASQUE |
| 自定义 | sing-box 配置、出站和端点，或 Xray 出站 |

配置文件编辑器提供以下传输与安全选项：

| 协议 | V2Ray 传输 | Reality | ECH | 混淆 |
| --- | :---: | :---: | :---: | :---: |
| VMess | ✅ | ✅ | ✅ | ❌ |
| VLESS | ✅ | ✅ | ✅ | ❌ |
| Trojan | ✅ | ✅ | ✅ | ❌ |
| AnyTLS | ❌ | ✅ | ✅ | ❌ |
| Hysteria 2 | ❌ | ❌ | ✅ | ✅ |
| TUIC 5 | ❌ | ❌ | ✅ | ❌ |
| Juicity | ❌ | ❌ | ❌ | ❌ |

V2Ray 传输包括 TCP、mKCP、WebSocket、HTTP/2、QUIC、gRPC、HTTPUpgrade 和 XHTTP。ECH 即 Encrypted Client Hello（加密客户端问候）。Hysteria 2 的混淆使用 Salamander 或 Gecko。

NekoBox 已停止支持 Hysteria 1。它会保留您已保存的 Hysteria 1 配置文件（包括来自订阅的），以便您导出。

### 代理引擎

在**设置 > 连接 > 代理引擎**中选择；已连接时点**应用**重建运行中的配置。**sing-box** 为默认；**自动**会为兼容的 Vision 配置使用 sing-box，为兼容的 REALITY、VLESS Encryption、XHTTP 和 gRPC 配置优先使用 Xray；**优先 Xray** 对兼容的 VLESS、VMess、Trojan 配置使用 Xray；**仅 Xray** 会拒绝这三种协议中不兼容的设置。也可以在配置文件编辑器里为单个配置文件（包括链中的一跳）单独指定引擎。无论选哪种，Android VPN、DNS、防火墙、kill switch 和路由都由 sing-box 处理。Xray 出站 JSON、客户端配置文件（OpenVPN 等）和 XHTTP/FinalMask 的详细说明见[英文 README](README.en.md)。

### Encrypted Client Hello

ECH 能向网络上的观察者隐藏内层 TLS 服务器名称。服务器 IP 和外层名称仍然可见。服务器必须支持 ECH。不要将 ECH 与 Reality 组合使用，也不要关闭 SNI。

在 HTTPS、VMess、VLESS、Trojan、AnyTLS 或 TUIC 5 配置文件中，打开**启用 ECH** 并输入服务器名称。**ECH 配置**留空时，会从 HTTPS DNS 记录获取密钥；也可以粘贴服务器的 Base64 列表或 ECH CONFIGS PEM 块。Hysteria 2 必须提供该列表。Xray 链接可以用 `name+https://…` 覆盖查询名称。NekoBox 使用其配置的解析器，而不是链接中的 URL。如想隐藏该查询，请选择加密 DNS。

当标准链接会丢失该设置时，自动 ECH 会使用 NekoBox 链接。旧版本可能无法读取新增的 AnyTLS 和 TUIC 字段。

### Tailscale

Tailscale 配置文件使用授权密钥（auth key）加入 tailnet。没有密钥时，应用会要求您通过浏览器登录。设置 Control URL 可使用 Headscale 或其他协调服务器。

从 tailnet 中选择一个出口节点（exit node），即可将互联网流量经它发出。没有出口节点时，该配置文件只能访问 tailnet 地址和 MagicDNS 名称，无法访问互联网。打开「使用 tailnet 子网路由」可访问其他节点广播的子网。

从配置文件编辑器打开 Tailscale 状态，可查看本节点及其对等节点、ping 对等节点，或在不重启 VPN 的情况下更换出口节点。服务关闭时，该界面也可以检查已保存的配置文件或为其登录。

如需在链中将其他代理置于 Tailscale 之前，请打开「始终使用 DERP」。否则，对等节点的直连会从设备直接发出，绕过那些代理。

### Nebula

Nebula 界面会让设备在所选配置文件之外，再加入一个 [Nebula](https://github.com/slackhq/nebula) 网络。网络内的主机保持可达，其他流量则遵循配置文件和您的规则。

导入一个 `config.yml`，其 `pki` 部分应内联包含 CA、本设备的证书及其密钥，而不是文件路径。仅当 CA 签发了该证书且密钥与之匹配时，应用才会保存。Overlay 地址和 `tun.unsafe_routes` 经 Nebula 传输；开启「绕过局域网」时，私有网段也包括在内。每条 unsafe route 使用单个 `via` 网关，该网关的防火墙需要设置 `default_local_cidr_any: true` 或一条 `local_cidr` 规则，才能让流量进入。

应用会关闭配置中的 SSH 服务器、指标（metrics）和 lighthouse DNS。导出和完整的自定义配置不会包含该网络。

### Tailcat

Tailcat 配置文件让您选定的应用访问一台运行 [tailcat](https://github.com/tailscale/tailcat) `serve` 的电脑，无需账号或协调服务器。这些应用连接到 `server.tailcat` 和某个端口。手机上的其他应用无法使用它。

该配置文件在 VPN 运行时与所选配置文件并行运行，因此您永远不需要选中它。菜单中的 Tailcat 界面会列出这些配置文件及其应用、密钥、出口节点，以及运行中的 VPN 报告的任何问题。通过二维码或剪贴板导入电脑的地址，在「可使用它的应用」下选择应用，并创建本设备的密钥，加入电脑的 `--allow` 列表。开启出口节点后，路由规则也可以将这些应用的其他流量经该电脑发出。

Tailcat 需要 Android 10 或更高版本以及 VPN 模式。电脑的端口仅接受 TCP；经出口节点的 UDP 接受最大 1232 字节的数据报。该 sidecar 使下载包增加 6 至 7 MiB，安装后的应用增加约 16 至 18 MiB。备份包含设备密钥。[TAILCAT.md](TAILCAT.md) 介绍了设置方法、限制，以及地址和密钥所授予的访问权限。

## 订阅

要添加订阅，打开「分组」，创建分组，将其类型设为「订阅」并输入链接。要添加单个配置文件，使用主页的「添加配置文件」，它可以读取剪贴板、文件或二维码。

应用支持以下格式：

- 分享链接，每行一条或 Base64 编码
- Clash 和 Mihomo 配置
- sing-box 出站，作为自定义配置（Custom Config）配置文件导入
- Shadowsocks 和 ShadowsocksR JSON
- Hysteria 2 客户端配置
- WireGuard 和 AmneziaWG `.conf` 文件

应用会按 Xray 面板（如 3x-ui）生成的方式原样导入其分享链接，包括 `wireguard://` 链接、AmneziaVPN 的 `vpn://` 链接、带 `ech` 参数的链接，以及 XHTTP 设置被展平的 VMess 链接。它通过内置的 `v2ray-plugin` 运行基于 WebSocket 的 Shadowsocks。其他 Shadowsocks 传输方式在 sing-box 中没有对应实现，因此应用会跳过那些链接。

基于 TLS 的 VLESS、Trojan 和 VMess 链接保留 Xray 的证书检查。`pcs` 保存服务器证书或其签发 CA 的 SHA-256 指纹，`vcn` 保存要与证书核对的名称。固定了服务器证书的配置文件即使该证书是自签名的也会信任它。固定了 CA 时，该 CA 成为配置文件唯一信任的 CA，且证书仍须与服务器名称相符。配置文件编辑器在 TLS 下显示这两项，分别为「固定的证书指纹」和「要与证书核对的名称」。「允许不安全」不会关闭它们。

应用只导入服务器配置文件，丢弃源中的其余内容，如路由规则、DNS 设置、入站和代理组。每次从剪贴板、文件、二维码或配置文件链接导入时，都会先打开导入预览。它列出源中被丢弃的内容、无法读取的条目，以及每个带复选框的配置文件。目标分组中已有的配置文件，以及导入中重复的条目，默认不勾选。只有勾选的配置文件才会被添加。重新勾选的重复项会作为新配置文件添加。

分组设置中的「订阅格式」决定应用在 User-Agent 头中请求的格式。服务商可以忽略该请求。NekoBox 的默认设置偏好 Clash 和 Mihomo。您也可以改为请求分享链接或 sing-box 出站，或选择「自动」。「自动」会尝试每种格式，保留能给出最多可导入配置文件的格式；当该格式失效时，切换到另一种。

更新时会保留服务商已停止列出、但您已选中或被规则、链或分组使用的配置文件。如果服务商切换了格式，应用会在更新替换您的配置文件之前先询问，因为被替换的配置文件会丢失其流量历史和自定义设置。后台更新会保留旧配置文件，直到您手动更新。

在分组设置中，您最多可以添加五个 HTTPS 备用链接。主链接失败时，应用会依次尝试它们。

新建的订阅会发送设备 ID。统计设备数量的服务商（如 [3x-ui](https://github.com/MHSanaei/3x-ui)、[Marzban](https://github.com/Gozargah/Marzban) 和 [Remnawave](https://github.com/remnawave/panel) 面板）会拒绝没有设备 ID 的应用，或给它一个占位服务器。应用发送 `X-HWID`（本次安装的随机 ID），以及 `X-Device-OS`、`X-Ver-OS` 和 `X-Device-Model`。这些头仅通过 HTTPS 发送，明文 HTTP 请求中不会包含。如需为某个分组关闭此功能，在分组设置的「更多选项」中关闭「发送设备 ID」。您已有的订阅保持其原有设置。

### 服务商元数据

应用从响应头，或订阅顶部的 `#key: value` 行中读取以下键。如果两者都包含某个键，应用使用响应头中的值。更新时若省略了某个键，其旧值会被清除。

| 键 | 作用 |
| --- | --- |
| `profile-title` | 为分组命名。纯文本，或 `base64:` 前缀后的 Base64。 |
| `subscription-userinfo` | 在分组上显示流量用量和 `expire=` 日期。`expire=0` 表示不过期。允许通知时，应用在到期前最后三天每天提醒一次，到期后再提醒一次。 |
| `support-url`、`profile-web-page-url` | 将链接添加到分组菜单。接受 HTTP 和 HTTPS 链接。 |
| `announce` | 在分组上显示最多 200 个字符。纯文本，或 `base64:` 前缀后的 Base64。 |
| `profile-update-interval` | 设置以小时为单位的更新间隔，并在服务商每次更改该值时开启自动更新。两次更改之间，您自己的设置保持不变。 |
| `new-url`、`new-domain` | 提议一个新的 HTTPS 链接，或将当前链接换到新主机。 |
| `fallback-url` | 提议一个 HTTPS 备用链接。 |
| `routing` | 下发一个路由配置文件。见[路由配置文件](#路由配置文件)。 |

提议的链接会出现在分组设置中。您接受后，应用才开始使用它。此后，更新会将订阅的凭据发送到该链接，并发送设备 ID（除非您已关闭）。

## DNS 过滤

在抽屉中打开 **DNS**。如需继续使用您的 VPN，保持**所选配置文件**开启，并打开**过滤 DNS 请求**。内置广告列表可离线工作，即使在全局模式下也是如此。点按**应用**可更新正在运行的连接。

如需在没有服务器配置文件的情况下过滤 DNS，停止连接并选择一个**独立 DNS** 解析器。两种本地模式都使用 Android 的 VPN 槽位。**两者都不会隐藏您的 IP 地址。**它们不会影响您所选的配置文件。

- **仅 DNS** 捕获系统 DNS。其他流量直接经您的网络发出。如果 kill switch 已开启，此模式需要明确的例外。Android 的「阻止未使用 VPN 的连接」会阻止此选择。
- **完整本地隧道** 将流量经设备路由，并拦截 53 端口的 DNS。选择此模式可在重启期间保持 kill switch。

托管解析器（如 Control D）应用其自身策略。选择托管解析器并不会安装列表。如需本地过滤，打开**附加列表**，选择文件或在连接时下载列表。在线列表会在 VPN 运行且连接不限流量时每天检查更新。本地例外无法撤销解析器或路由中的拦截。

**备用 DNS** 在本地模式下是可选的。如果主解析器不可达，NekoBox 可用您选择的加密解析器重试一次。该服务商会看到重试的名称。拦截、空的成功应答或不存在的名称不会触发重试。

打开**个人规则**可编辑「允许」和「拦截」两个标签页。保存会同时写入两个标签页。每行一个名称：`example.org` 仅匹配该名称，`*.example.org` 匹配其子域名。**按应用规则**优先于这些规则。被豁免的应用会完全跳过过滤。共享同一 UID 的 Android 应用共享其规则。如果同一名称对该 UID 同时被允许和拦截，则拦截优先。无法识别的查询使用全局规则。

**检查域名**可在不进行查询的情况下预览名称、记录类型和应用。**DNS 覆盖检查**使用一个随机的本地测试名称检查正在运行的过滤器。该结果仅适用于 NekoBox，并非所有应用。私有 DNS、应用内加密 DNS、HTTP 代理请求和直接 IP 连接都可能绕过过滤。FakeDNS 应答没有真实别名可供检查。DNS 覆盖检查允许您在确认更改后切换到真实应答。

### DNS 解析器与网站的 ECH

在抽屉中打开 **DNS > DNS 解析器的 ECH**。选择一个具名的 DoH 或 DoT 端点，并输入服务商的引导 IP 和 ECH 配置。这样可避免通过解析器自身来查询它。更改端点后，必须更新或禁用其 ECH 配置才能再次使用。如果独立 DNS 要求 ECH，备用 DNS 也必须使用 ECH 或关闭。

**检查站点是否支持 ECH** 会在 Android 10 或更高版本上，通过正在运行的 NekoBox VPN 查询 HTTPS 和 SVCB 记录。它不会打开该站点。DNS 可以显示服务器宣称支持 ECH，但无法证明浏览器已协商使用它。NekoBox 无法为其他应用开启 ECH。

### 导入 DNS 列表

除纯名称和 hosts 条目外，文本列表还支持 AdGuard DNS 语法的一个子集：

- `||example.org^` 覆盖该名称及其子域名。`|example.org|` 仅匹配该名称。`||ad*.example.org^` 也匹配 `ads.example.org`。
- `@@` 表示例外。`$important` 提高优先级。
- `$dnstype=A|AAAA` 将规则限制为地址查询。`$dnstype=~TXT` 排除 TXT。CNAME 检查使用别名记录类型。
- `||example.org^$badfilter` 禁用该列表中匹配的 `||example.org^` 规则，与顺序无关。
- `@@||example.org^|` 允许该名称及其子域名。`@@|example.org^|` 中单个前导竖线将例外限制为确切名称。
- [AdGuard 的 URL 过滤器](https://github.com/AdguardTeam/urlfilter) 处理其他 DNS 模式，包括有界正则表达式和 `$denyallow`。例如，`||example.org^$denyallow=mail.example.org` 拦截该域名，但邮件主机及其子域名除外。

**允许 DNS 重写**对每个列表默认关闭。在已保存列表的详情中，您可以授权该来源用 `$dnsrewrite` 返回其自己的应答。这可以重定向连接，并且也适用于未来的更新。仅对您信任的发布者启用它。如果多个来源可以重写某个名称，第一个匹配的已授权列表优先。已有的拦截、例外、保留名称和地址覆盖优先。旧版本导入的文件需要重新导入才能使用新语法。

不受支持的条件会被跳过，而不会变成无条件规则。打开列表详情可查看跳过的数量和原因。被跳过的例外可能导致不必要的拦截。

对于已签名的 HTTPS 列表，启用**要求 Ed25519 签名**，并从可信来源粘贴发布者的 32 字节 Base64 公钥。对于 `list.txt`，NekoBox 会下载带相同查询字符串的 `list.txt.sig`。签名必须是针对所下载列表确切字节的 64 字节原始签名。验证失败的更新会保留之前的副本。仅靠 HTTPS 并不能验证发布者签名。有效签名证明字节由谁签署，而不证明其发布时间有多近。

### DNS 活动

查询历史默认关闭。启用后，NekoBox 会在本设备上加密保存最多 5,000 条记录，保留 1、6 或 24 小时。关闭它即可删除这些记录。备份不包含历史、本地列表、例外和模式选择。

## 路由

在抽屉中打开「路由」。「设置」标签页包含全局模式、路由配置文件、局域网绕过、流量嗅探、目标查询、IPv6 和规则列表。打开「我的规则」可编辑您的规则。带规则的订阅有其自己的标签页。选择某个标签页可查看其规则，而不会切换到它们。

第一条匹配的已启用规则决定流量的去向。规则可以匹配应用、域名、IP 地址、端口、TCP 或 UDP、检测到的协议，或 `.srs` / `.json` 格式的规则集。规则可以使用代理或某个特定配置文件、直连（不经代理，仍在 VPN 内），或拦截流量。其他所有流量使用所选配置文件。「检查站点或应用」可预览您保存的设置，而不监控实时流量。

如需分应用代理（分流），在主设置界面点按「分应用代理」。选择仅选定的应用使用 VPN，或选定的应用跳过 VPN。打开「显示系统应用」可将它们包含在列表中。隐藏它们不会清除您的选择。

全局模式跳过路由规则。分应用代理、绕过局域网，以及到 Tailscale、Tailcat 和 Nebula 的路由仍然适用。如果 VPN 正在运行，点按「应用」以使您对全局模式或分应用代理的更改生效。

域名或应用规则也可以将匹配的 DNS 查询经该规则的代理发送，使查询与流量从同一出口发出。您可以为它指定自定义解析器。此设置「经此代理进行 DNS」默认关闭。如果代理失败，这些查询不会回退到其他解析器。

代理链配置文件依次经多个配置文件连接。主页 ⋮ 菜单中的「添加出口代理」会从所选配置文件到您选定的出口配置文件构建一条链，然后选中它并重新连接。在分组中，「自动选择」使用测试延迟最低的成员，并在该成员失败或更快的成员恢复时切换。

### 路由配置文件

路由配置文件将您的路由规则、DNS 设置和分应用代理设置以一个名称保存。在「路由 > 路由配置文件」中管理它们。每个配置文件会说明切换到它时是仅恢复其规则，还是同时恢复其 DNS、分应用代理和路由选项；应用在替换您的设置之前会先询问。您可以将配置文件导出到文件，或以 `sn://routing/` 链接形式导出到剪贴板，该链接以 Base64 携带导出 JSON。

打开链接，或从剪贴板或文件导入链接时，会要求确认，并添加该配置文件但不切换到它。导入会替换同名的任何配置文件。如果您替换的是当前活动的配置文件，其新规则和设置会立即生效。

订阅可以通过 `routing` 键，或正文中单独一行的链接，下发一个路由配置文件。应用将该配置文件与您的配置文件分开保存，并在每次更新时刷新它。它只采用规则，不动您的 DNS、应用和其他设置。是否切换到它由您决定。

应用还支持 `<scheme>://routing/add/<base64>` 形式的 Happ 和 INCY 路由链接。它将其域名和 IP 列表转换为拦截、代理和直连规则，并报告它省略的设置。服务商要求关闭路由或切换到下发配置文件的要求不会产生任何效果。

## 泄漏防护

「设置 > 泄漏防护」包含以下控制项：

- Kill switch 在代理重启或失败时保持 VPN 接口开启。被隧道的应用会断开连接，而不是在隧道外访问您的网络。您从 VPN 中排除的应用保持直连。停止服务可解除拦截。
- 「始终开启 VPN」和「阻止未使用 VPN 的连接」打开 Android 自身的设置。它们还覆盖应用进程未运行的时间段，这是 kill switch 无法做到的。
- WebRTC 泄漏防护在隧道内拒绝 STUN，以及标准端口上的 TURN，使网站无法利用 WebRTC 找到您的地址。被隧道应用中的语音和视频通话可能停止工作。
- 「GPS 欺骗」下的「模拟位置」为应用提供代理出口 IP 地址的大致位置，或您输入的坐标。它默认关闭，需要在「开发者选项」中将本应用设为模拟位置应用。所有应用都会看到模拟位置，包括地图和导航，因此在导航前请从其通知中关闭它。应用通过代理查询出口位置，默认使用 ipapi.co，除非您更改位置服务。

这些控制项在 VPN 模式下工作。服务正在运行并不能证明防护有效，因此每次启动或重新连接后请运行连接测试。

应用自身的请求（如订阅更新、规则集下载和更新检查）仅信任 Android 内置的证书颁发机构；Android 8 及更早版本则信任核心自带的 Mozilla 列表副本。您在 Android 设置中安装的证书颁发机构，只有在「设置 > TLS 安全」中打开「信任在 Android 设置中安装的证书」并重启应用后才会被信任。代理连接、DNS 和 Tailscale 遵循核心自身的规则。

## 自动化、分享与诊断

「设置 > 连接」下的网络自动化会在设备加入移动数据、以太网、任意 Wi-Fi 网络或您指定的 Wi-Fi 网络时执行操作。规则可以以某个配置文件连接、切换配置文件或断开连接。Android 对没有位置权限的应用隐藏 Wi-Fi 名称，因此针对指定网络的规则需要该权限。

主页 ⋮ 菜单中的「分享连接」让其他设备通过带生成用户名和密码的 HTTP 和 SOCKS5 代理使用您的连接。该代理监听设备的所有 IPv4 网络，包括 Wi-Fi 和热点，因此该网络上任何持有凭据的人都可以连接。重新生成凭据可将持有旧凭据的设备拒之门外。

主页的 ⋮ 菜单通过 URL 测试、TCP ping 或 ICMP ping 测试配置文件。URL 测试检查服务器能否访问互联网。「工具 > 网络」下的连接检查显示您的连接暴露了什么：其公网地址、解析您查询的 DNS 服务器、IPv6 和 UDP 从何处发出，以及该地址是否在公开的 VPN、数据中心或 Tor 列表上。NAT 行为测试使用 STUN 服务器测试您的 NAT 如何映射和过滤 UDP。

在抽屉中的「备份」界面，您可以将配置文件、路由规则和设置保存到文件或 WebDAV，并恢复它们。备份包含您的服务器凭据，因此会用您每次输入的密码加密，除非您选择「导出未加密」。忘记的密码无法恢复。自动备份默认关闭；开启后会在更改后将加密备份放入您选择的文件夹，并保留最新的几份。

## 主屏幕

「连接」小组件通过其圆球连接和断开。更宽的布局会添加配置文件、其分组、状态以及上传和下载速度。更高的布局会添加您收藏的配置文件，然后是您最近的选择。点按一个即可切换到它，或在 VPN 关闭时用它连接。小组件遵循应用的配色方案。如需在 Android 12 及更高版本上使用壁纸颜色，在「设置 > 外观」中打开「小组件使用 Material You 颜色」。

快速设置磁贴也可以连接和断开。连接时它会显示配置文件。

「设置 > 外观」下的「应用图标」可在 Classic、Black 和 No plate 之间切换。某些主屏幕在图标更改时会移除该图标及其固定快捷方式。在 Android 13 及更高版本上，开启主题图标时每个图标都会采用系统色调。

## 本地 API

本地 API 让设备上的脚本，或通过 ADB 连接的电脑，经 HTTP 操作应用。它默认关闭。在导航抽屉的「本地 API」下打开它。每次在那里打开时，它都会获得新令牌和随机的回环端口，并显示在该界面上。其令牌授予对应用的管理访问权限，包括凭据导出和备份恢复，因此请妥善保管。[API.md](API.md) 介绍了设置、命令列表和 Python 客户端。

## 使用情况与崩溃报告

「设置 > 高级」下的「帮助改进」开关同时打开或关闭 PostHog 和 Sentry 报告。应用在首次启动时询问一次，在您回答之前不会发送任何内容。没有 PostHog 或 Sentry 设置的构建不会向该服务发送任何内容，也永远不会询问。

报告不包含异常消息、配置文件、凭据、流量、日志，以及账号或硬件标识符。会话回放、截图、性能追踪和原生崩溃捕获保持关闭。官方构建将报告发送到开发者运行的服务器，再由该服务器转发给 PostHog 和 Sentry，因此这些服务看到的是该服务器的地址，而不是报告来源的地址。

关闭报告会在不重启 VPN 的情况下，在应用和 VPN 进程中停止报告。已在途的请求可能仍会到达。关闭报告时，应用会删除 PostHog 的事件队列。每次报告启动时，它都会开始一个新队列，因此不会发送上一次会话遗留的事件。Sentry 将报告保存在内存中，进程退出时丢失未发送的报告。崩溃仍会进入应用自身的日志。

<details>
<summary>从您自己的构建报告</summary>

创建一个 PostHog 项目和一个 Sentry 项目。将它们的公开摄取设置放入环境变量或 `local.properties` 文件（Git 会忽略该文件）：

```properties
POSTHOG_PROJECT_TOKEN=phc_example_project_token
POSTHOG_HOST=https://us.i.posthog.com
SENTRY_DSN=https://examplePublicKey@o0.ingest.us.sentry.io/0
```

将示例替换为项目仪表板中的值。欧盟 PostHog 项目使用 `https://eu.i.posthog.com`。自托管的 PostHog 实例或代理必须提供 capture v1 路由 `/i/v1/analytics/events`。环境变量覆盖 `local.properties`。令牌或 DSN 为空会关闭该服务。更改这些值后重新构建应用。

构建会将这些值嵌入 APK，因此请使用公开摄取密钥。它会拒绝以 `phx_` 开头的 PostHog 个人 API 密钥。Sentry 授权令牌也不要放入这些设置。Release 构建保留 Java 和 Kotlin 类名及行号，因此 Sentry 无需上传映射文件即可显示可读的堆栈跟踪。原生 Go 和 NDK 崩溃保留在 Android 的本地日志中。

</details>

## 许可证

[GNU General Public License v3.0](LICENSE)
