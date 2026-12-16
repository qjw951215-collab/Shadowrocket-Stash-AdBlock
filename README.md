# Stash 与 Shadowrocket 轻量去广告

两款应用使用相同的 1,648 条广告域名规则。保留原有 AI 配置，按应用选用一个链接。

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

仅按完整主机名拦截部分广告，无需证书、脚本或 HTTPS 解密。此清单独立维护，不随 AI 规则每日更新。同域视频广告可能仍会显示。若应用无法加载奖励广告或其他功能出现异常，先停用「轻量去广告」再重试。

## 规则来源与保护范围

保留原始 30 条规则。其余条目从下列来源筛选，要求至少两个来源覆盖同一主机（含上级域名覆盖），且名称符合广告特征。不同项目可能使用相同的上游数据。结果去重后仅按完整主机名拒绝连接。

- [anti-AD](https://github.com/privacy-protection-tools/anti-AD) · [MIT](notices/anti-AD.txt)
- [AdRules](https://github.com/Cats-Team/AdRules) · [0BSD](notices/AdRules.txt)
- [AdAway](https://github.com/AdAway/adaway.github.io) · Kicelo、Dominik Schuermann 和其他贡献者 · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) · [署名与原始文件](notices/AdAway.txt)

生成时读取 Apple-ai 和 Shadowrocket-AI 的线上域名，排除与这些规则重叠的主机，并额外保护 Apple、iCloud、OpenAI、登录、验证码及部分共享网络服务。不会添加直连或代理策略。此检查只能覆盖已知域名。若 Siri 或 GPT 扩展异常，请暂时停用去广告并对比连接记录。

维护者可运行 `python3 build.py` 重新生成两个文件，审查变更后再发布。规则源可能变化。
