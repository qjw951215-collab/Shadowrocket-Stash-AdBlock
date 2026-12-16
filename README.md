# Stash 与 Shadowrocket 综合去广告

两款应用使用同一份广告域名清单。保留原有 AI 配置，按应用选用一个链接。

## Stash 远程覆写

在「覆写 → ＋」从 URL 添加，保存并启用，使用规则模式。无需添加策略组。

~~~
https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-AdBlock/main/AdBlockLite.stoverride
~~~

## Shadowrocket 模块

在「配置 → 模块 → ＋」单独添加下方地址，启用后使用「配置」路由。

~~~
https://raw.githubusercontent.com/qjw951215-collab/Shadowrocket-AdBlock/main/AdBlockLite.sgmodule
~~~

## 使用范围

使用完整域名拦截部分国内外网页、应用、开屏与游戏广告。无需安装证书或解密 HTTPS。同域视频和信息流广告可能仍会出现。若奖励视频或其他功能异常，先单独停用去广告再测试。

## 更新与保护范围

[每日更新记录](https://github.com/qjw951215-collab/Shadowrocket-AdBlock/actions/workflows/update.yml) · [生成脚本](build.py)

计划每天北京时间 05:47 检查七个来源。GitHub 定时任务可能延迟，公开仓库连续 60 天无活动后可能暂停。客户端需要刷新覆写或模块才能获取新版。旧链接继续有效。

- 对候选主机按来源去重计票。常见广告名称至少需两个来源，扩展特征至少三个，其他 EasyList China 主机至少四个且须出现在 AdGuard 或 HaGeZi 的域名清单中。各项目可能共用上游。原始 30 条规则另行保留，也须通过保护检查。
- 仅采用可表示为域名的规则，不执行第三方脚本。排除整域例外。网页路径、特定站点例外和元素隐藏规则无法在此模式下实现。
- 只读检查两套 AI 订阅，排除已知 Siri、iCloud、OpenAI、登录验证及部分微信支付、支付宝、银行服务域名。不会更改已有节点和路由。未知服务仍可能被误拦。
- 下载失败、校验失败或增删总量超过上版 20% 时不发布。维护者可检查 Actions 日志后手动重跑。

## 来源与许可

清单经提取、交叉筛选、排除例外、去重并转换为两个客户端格式。合并生成的规则按 [GPLv3](notices/GPL-3.0.txt) 提供，保留上游署名和许可。运行 `python3 build.py` 可使用最新来源重新生成。

- [AdGuard DNS Filter](https://github.com/AdguardTeam/AdGuardSDNSFilter) · GPLv3
- [HaGeZi Multi LIGHT](https://github.com/hagezi/dns-blocklists) · GPLv3
- [EasyList China](https://github.com/easylist/easylistchina) · [选择 GPLv3](https://easylist.to/pages/licence.html)
- [StevenBlack/hosts](https://github.com/StevenBlack/hosts) · [MIT](notices/StevenBlack.txt)
- [anti-AD](https://github.com/privacy-protection-tools/anti-AD) · [MIT](notices/anti-AD.txt)
- [AdRules](https://github.com/Cats-Team/AdRules) · [0BSD](notices/AdRules.txt)
- [AdAway](https://github.com/AdAway/adaway.github.io) · Kicelo、Dominik Schuermann 和其他贡献者 · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) · [署名与原始文件](notices/AdAway.txt)
