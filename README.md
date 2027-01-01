# Stash、Shadowrocket 与 AdGuard Home 综合去广告

[项目与订阅总目录](https://github.com/qjw951215-collab/OpenClash-Loon-Rules#项目与订阅总目录) / 规则源 · 去广告 · [Loon 整合版](https://github.com/qjw951215-collab/Loon-Rules)

Daily maintained DNS and domain ad-blocking lists for Stash, Shadowrocket and AdGuard Home, with China and international app coverage. Domain filtering does not remove all ads.

**快速入口 / Quick links：** [Stash 覆写](https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/main/AdBlockLite.stoverride) · [Shadowrocket 模块](https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/main/AdBlockLite.sgmodule) · [AdGuard Home DNS 清单](https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/main/AdGuardHome.txt)


适合想减少网页横幅、应用开屏和游戏插屏广告的用户。三个客户端共用精确主机和广告专用后缀清单，**无需安装证书或开启 HTTPS 解密**。可与现有 AI 分流配置一起使用。

## 国内外应用覆盖范围

Stash 和 Shadowrocket 过滤经过代理的请求，AdGuard Home 过滤发给它的 DNS 查询。新增覆盖包括腾讯广告、快手广告素材、有米、AppLovin、InMobi、Liftoff、StartApp、日本 i-mobile 和韩国 Cauly 等平台的部分主机。每 4 小时按来源检查更新，具体主机可能变化。未扩大 HTTPS 解密范围。

应用即使使用这些平台，也可能通过其他接口投放广告。无法保证每款应用都去除广告。若游戏奖励无法领取或视频加载异常，可临时停用本订阅进行对比。

## 新应用广告域名自动发现

每 4 小时计划刷新（北京时间 00:47、04:47、08:47、12:47、16:47、20:47）。除原有筛选外，新增检测会从 anti-AD、AdRules、AdGuard DNS、HaGeZi LIGHT、EasyList China 中查找开屏、插屏、激励视频、广告素材和 SDK 主机，不依赖固定 App 名单。此通道要求至少两份列表明确列出同一个完整主机名，父域不算一票。各列表可能共享来源。只被一个来源命中且未被原规则覆盖的主机仅在 Actions 日志列出样例。搜索日志中的 `App discovery` 查看结果。

新主机会随来源变化自动加入或退出，此通道不写入永久基础清单。继续执行服务排除和 20% 变更检查。未收录的应用、与正常内容共用接口的推广和本地缓存广告可能仍会显示。不会自动扩大 HTTPS 解密范围。

**2027-01-02：AWAvenue 原版规则全量同步。** 增加 [AWAvenue Ads Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) 官方来源，随原有四小时任务同步。导入所有无条件域名规则，不再按广告特征或其他来源投票精选，保留原 `||域名^` 的后缀匹配语义。仅排除现有保护名单、登录/支付/消息、共用内容及上游例外等冲突；生成日志逐项列出排除原因。独立 AWAvenue 原版列表已由维护者在 AdGuard Home 的设备环境中验证有效。不新增 HTTPS 解密或更改分流规则；仍保留 Siri、iCloud、ChatGPT/OpenAI、支付、登录及正常内容保护。

## 2026-12-18 国内高频应用专项补漏

本次新增精确广告主机，重点补充微博/新浪、小红书、快手、字节穿山甲、腾讯广告、百度、喜马拉雅、酷狗/酷我、小米、WPS、汽车之家、拼多多及部分电商广告系统。新增主机已与现有 anti-AD、HaGeZi LIGHT 或 EasyList China 域名来源核对；不拦截整个平台、视频 CDN 或通用登录接口。

微博补充广告创意、广告点击与竞价主机（如 `adstrategy.biz.weibo.com`、`click.uve.weibo.com`、`sdkclick.mobile.sina.cn`），现有两条微博 HTTPS 接口过滤规则保留，不扩大 MITM 解密名单。微博图片、视频、登录及消息等正常业务域名不作新增整域拦截。信息流内嵌推广仍可能出现。

新增规则汇入 `base.txt`，后续定期生成保留精确主机并执行服务保护检查；另为小红书开屏与字节、快手、小米等明确的广告主机命名增加窄范围候选筛选。新增 Krak、Kraken、Bybit 主要域名保护。未进行真机测试；发生异常时先停用订阅对比。

## 可以减少哪些广告

域名规则主要匹配完整主机名。另有两条番茄和红果广告视频及广告素材签名关键词规则。下表列出实际收录的主机，平台名称用于说明广告来源，具体效果取决于应用版本和投放方式。

| 使用场景 | 可能减少的内容 | 清单中的域名示例 |
| --- | --- | --- |
| 国内网页 | 百度联盟横幅、页面广告位 | `cpro.baidu.com`、`pos.baidu.com` |
| 国内应用 | 百度移动广告、腾讯优量汇提供的部分开屏和插屏广告 | `mobads.baidu.com`、`mi.gdt.qq.com` |
| 手机系统与音频应用 | 部分小米、喜马拉雅广告请求 | `api.ad.xiaomi.com`、`adse.ximalaya.com` |
| 海外网页 | Google 展示广告、DoubleClick 广告素材 | `pagead2.googlesyndication.com`、`googleads.g.doubleclick.net` |
| 应用与手游 | Unity Ads、AppLovin 等平台的插屏和激励视频 | `adserver.unityads.unity3d.com`、`ads.applovin.com` |
| 广告竞价与统计 | 部分广告位竞价、点击跟踪和投放日志 | `ads.pubmatic.com`、`mobads-logs.baidu.com` |

### 番茄短剧、红果短剧、红果漫剧与悟空浏览器

**2026-12-23 备用域名补充**　加入 32 个广告视频、广告请求和 SDK 的完整别名，以及 4 个快手、穿山甲和百度的独立主机。比如 `v5-se-sjy-daily-reading-ad.dizgslb.com` 和 `ads5-normal-lf.zijieapi.com.c.dsa.cdnbuild.net`。参考 [217heidai 的域名清单](https://github.com/217heidai/adblockfilters/blob/dist/adblockdomainlite.txt)（20261223051906）、[AWAvenue](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) 和 [anti-AD](https://github.com/privacy-protection-tools/anti-AD)。这些主机由 `base.txt` 保留，生成时仍检查例外。共用的加速域名保持原分流。别名只有在客户端或 DNS 过滤器实际看到该名称时才能命中。本次没有启用 HTTPS 解密，也没有修改播放或解锁逻辑。

**2026-12-23 集间插播更新**　Shadowrocket、Stash 和 AdGuard Home 补充穿山甲、快手联盟及腾讯广告的素材和请求域名。明确的广告服务用后缀匹配，快手和腾讯的共享业务站点下只补指定主机。AdGuard Home 新增 3 条正则，匹配不同编号的广告视频、广告签名和字节广告请求。参考[番茄广告与正片域名记录](https://github.com/abclq/home-dns-adblock/blob/main/docs/domain-list.md)、[穿山甲记录](https://github.com/k6nfmm7dbr-commits/hongguo-lite)、[快手和腾讯规则](https://github.com/zsokami/ACL4SSR/blob/main/BanProgramAD1.list)及 [AdGuard 语法](https://adguard-dns.io/kb/general/dns-filtering-syntax/)。

这次更新无需开启 HTTPS 解密。只在请求走规则模式或 DNS 查询到达 AdGuard Home 时生效。连播前先刷新原订阅，退出应用，重连后查看插播时的匹配结果。广告素材被拦截后，应用自身的倒计时仍可能显示。激励广告、看广告解锁或领金币可能受影响。

**2026-12-22 番茄小说短剧补漏：** 新增 9 个经社区资料核对的精确主机，涉及穿山甲广告素材、弹窗、点击归因与番茄应用上报；另新增 `-ad-sign.byteimg.com` 关键词，以覆盖更多编号的广告素材签名地址。原 `-reading-ad.qznovelvod.com` 规则保留。保留正片、小说图片、设备注册及 `sinfonlinea` 核心服务，不新增 MITM 主机。参考 [番茄/红果域名记录](https://github.com/abclq/home-dns-adblock/blob/main/docs/domain-list.md)、[红果短剧规则核对](https://github.com/k6nfmm7dbr-commits/hongguo-lite) 和 [番茄小说 Stash 规则](https://clashios.app/stoverride/lodepuly_vpn_tool/DragonRead_remove_ads)。广告和正片共用的接口、已缓存广告仍可能显示；激励视频或任务奖励可能受到影响。当日 AdGuard Home 仅接收精确域名，次日新增正则。新关键词同步至 Stash、Shadowrocket、Loon、OpenClash 的规则模式。尚未进行番茄小说真机播放验证。

- **番茄与红果广告视频**使用 `-reading-ad.qznovelvod.com` 关键词补充匹配不同编号和带后缀的广告素材主机，保留 `-reading-video` 和 `-novel-sign`。无需开启 HTTPS 解密。参考[社区对广告与正片域名的记录](https://github.com/abclq/home-dns-adblock/blob/main/docs/domain-list.md)。启用综合去广告后请检查请求记录，确保 REJECT 先于国内直连。开屏、缓存、与正片共用接口的广告可能仍会显示。AdGuard Home 使用独立的编号匹配规则。

- **红果短剧、红果漫剧**：针对部分广告视频、穿山甲广告素材和广告调度请求。例如 `v5-reading-ad.qznovelvod.com`。不整域拦截视频 CDN，保留正片使用的 `reading-video` 主机。若看广告解锁下一集时卡住，可暂时停用去广告再试。
- **悟空浏览器（部分覆盖）**：补充字节系广告平台的共用主机，例如 `pangolin.snssdk.com`、`ads5-normal-xh.zijieapi.com`。只对实际访问这些主机的请求生效。尚未确认专属接口，搜索结果中的推广和信息流广告可能仍会显示。
- 以上规则按域名生效，其他使用相同广告平台的应用也会受到影响。以上三款应用均未做真机验证。

## 哪些广告可能仍会出现

- **视频贴片和信息流广告**：YouTube、爱奇艺、腾讯视频、抖音和快手等应用可能通过同一域名提供广告和正常内容，域名规则无法稳定区分。
- **应用自带的推广**：本地缓存的开屏图、会员提示、主播口播和内置推广可能照常出现。
- **空白广告位和倒计时**：拦截网络请求不会修改页面布局，也不会自动点击跳过广告。

**靠看广告领取游戏奖励时**，请注意激励视频也可能被拦截，导致奖励无法领取。需要时可暂时关闭「综合去广告」。

## 选择对应客户端的订阅

只需添加自己使用的版本，保留原有节点和主配置。

### Stash 远程覆写

在「覆写 → ＋」从 URL 添加，保存并启用，使用规则模式。无需添加策略组。

~~~
https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/main/AdBlockLite.stoverride
~~~

### Shadowrocket 模块

在「配置 → 模块 → ＋」单独添加下方地址，启用后使用「配置」路由。

~~~
https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/main/AdBlockLite.sgmodule
~~~

### AdGuard Home DNS 拦截列表

在「过滤器 → DNS 拦截列表 → 添加拦截列表 → 添加自定义列表」中，名称填写「综合去广告」，粘贴下方地址并保存。

~~~
https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/main/AdGuardHome.txt
~~~

普通域名行精确匹配，`||域名^` 匹配指定广告服务及其子域名（含 AWAvenue 全量保护排除后的规则），`/正则/` 匹配轮换主机。设备需使用这台 AdGuard Home 解析 DNS。可在查询日志中查看命中记录。此订阅不包含下方的 HTTPS 接口规则。

## Stash 与 Shadowrocket 开屏与广告接口过滤（实验性）

刷新对应客户端的原订阅即可获取知乎、微博、淘宝、闲鱼和百度地图的六条接口规则。无需再叠加 Splash.stoverride。未做真机验证，缓存广告和新版接口可能仍会显示。

使用接口过滤需在所用客户端中开启 HTTPS 解密并安装、信任自己生成的证书。已开启解密的用户请注意，刷新后以下主机的正常请求也会经过本机解密，只有匹配规则的请求会被拒绝。

- 知乎 `api.zhihu.com`
- 微博 `sdkapp.uve.weibo.com`
- 淘宝和闲鱼 `acs.m.taobao.com`
- 百度地图 `newclient.map.baidu.com`

若出现连接、登录或支付异常，可关闭 HTTPS 解密后重试，域名拦截仍有效。接口参考 [app2smile](https://github.com/app2smile/rules/blob/master/module/zhihu.sgmodule) 和 [blackmatrix7](https://github.com/blackmatrix7/ios_rule_script/blob/master/rewrite/Stash/Advertising/Advertising.stoverride)。

## 如何确认生效或排查误拦

1. 启用后重新打开目标应用，在客户端连接记录里查看广告域名是否命中 `REJECT`。可在[完整清单](AdBlockLite.sgmodule)中搜索具体域名。
2. 如果登录、支付、Siri 或 ChatGPT 扩展异常，保持节点和其他配置不变，只停用「综合去广告」再试一次。
3. 若停用后恢复，请在 [Issues](https://github.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/issues) 提供客户端、应用名称、异常步骤和被拦截的域名。请勿上传账号、完整请求链接或订阅密钥。

## 更新与保护范围

[自动更新记录](https://github.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/actions/workflows/update.yml) · [生成脚本](build.py)

计划每 4 小时检查八个来源。GitHub 定时任务可能延迟，公开仓库连续 60 天无活动后可能暂停。客户端需要刷新覆写或模块才能获取新版。旧链接继续有效。

- 红果广告视频与字节广告平台的指定主机格式单独筛选，至少需一个域名来源收录，并通过保护检查。知乎、微博、QQ 浏览器和小米的指定广告主机需至少一个来源收录。Tanx、Sigmob、AnyThink 等广告平台的子域名可由两个来源共同确认，仍按完整主机名拦截。其他候选主机按来源去重计票。常见广告名称至少需两个来源，扩展特征至少三个，其他 EasyList China 主机至少四个且须出现在 AdGuard 或 HaGeZi 的域名清单中。各项目可能共用上游。手工复核的基础规则另行保留，也须通过保护检查。
- 自动收集部分仅采用可表示为域名的规则，不执行第三方脚本。排除整域例外。网页路径、特定站点例外和元素隐藏规则无法在此模式下实现。
- AWAvenue 为独立的全量导入通道，不使用其他来源计票。无条件域名规则按后缀匹配同步，已知保护主机及其父域冲突、上游例外等安全排除逐项记录；其他规则格式及 HTTPS 解密保持不变。
- 对域名拦截和 HTTPS 解密名单均执行保护检查，只读检查 Shadowrocket AI 模块、Stash 基础版及统一出口版（含 SiriAI.yaml），排除已知 Siri、iCloud、OpenAI、登录验证及部分微信支付、支付宝、银行服务域名。不会更改已有节点和路由。未知服务仍可能被误拦。
- 下载失败、校验失败或增删总量超过上版 20% 时不发布。维护者可检查 Actions 日志后手动重跑。

## 来源与许可

清单经提取、交叉筛选、排除例外、去重并转换为三种订阅格式。合并生成的规则按 [GPLv3](notices/GPL-3.0.txt) 提供，保留上游署名和许可。运行 `python3 build.py` 可使用最新来源重新生成。

- [AdGuard DNS Filter](https://github.com/AdguardTeam/AdGuardSDNSFilter) · GPLv3
- [HaGeZi Multi LIGHT](https://github.com/hagezi/dns-blocklists) · GPLv3
- [EasyList China](https://github.com/easylist/easylistchina) · [选择 GPLv3](https://easylist.to/pages/licence.html)
- [StevenBlack/hosts](https://github.com/StevenBlack/hosts) · [MIT](notices/StevenBlack.txt)
- [anti-AD](https://github.com/privacy-protection-tools/anti-AD) · [MIT](notices/anti-AD.txt)
- [AdRules](https://github.com/Cats-Team/AdRules) · [0BSD](notices/AdRules.txt)
- [AdAway](https://github.com/AdAway/adaway.github.io) · Kicelo、Dominik Schuermann 和其他贡献者 · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) · [署名与原始文件](notices/AdAway.txt)
- [AWAvenue Ads Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule) · TG-Twilight 与贡献者 · [GPLv3](notices/GPL-3.0.txt) · [署名与原始文件](notices/AWAvenue.txt)


## 支持项目 / Support this project

如果这个项目为你节省了时间、解决了实际问题，欢迎自愿请维护者喝杯咖啡，支持项目后续工作，包括去广告规则更新、误拦截修复及客户端兼容性核对。每一份鼓励都能让持续维护多一份动力。

| 支付宝 | 微信支付 |
| :---: | :---: |
| <a href="https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/alipay.jpg"><img src="https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/alipay.jpg" alt="支付宝自愿赞赏二维码" width="180"></a> | <a href="https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/wechat.jpg"><img src="https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/wechat.jpg" alt="微信自愿赞赏二维码" width="180"></a> |
| [查看原图](https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/alipay.jpg) | [查看原图](https://raw.githubusercontent.com/qjw951215-collab/Solar-Multi-Model-MCP/main/docs/assets/support/wechat.jpg) |

**赞赏完全自愿。** 本仓库现有免费功能和使用方式保持不变，是否赞赏不影响下载、订阅或更新，也不承诺额外服务。感谢每一位使用、反馈和支持此项目的朋友！

### 反馈与 Star / Feedback

如果项目对你有帮助，欢迎在仓库右上角点击 ⭐ Star，方便之后找到更新。If this project helps, consider starring it. [反馈问题 / Issues](https://github.com/qjw951215-collab/Shadowrocket-Stash-AdBlock/issues) 时请不要附上账号、密码或私有订阅地址。

**相关项目 / Related projects：** [Apple-ai](https://github.com/qjw951215-collab/Apple-ai) · [Shadowrocket-AI](https://github.com/qjw951215-collab/Shadowrocket-AI) · [Shadowrocket-CN](https://github.com/qjw951215-collab/Shadowrocket-CN)
