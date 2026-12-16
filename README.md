# Stash 与 Shadowrocket 轻量去广告

两款应用使用相同的 30 条广告域名规则。保留原有 AI 配置，按应用选用一个链接。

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
