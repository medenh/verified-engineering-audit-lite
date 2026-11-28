# Verified Engineering Audit Lite

[English](../README.md) · [العربية](README.ar.md) · [Español](README.es.md) · 简体中文

一个免费的技能示例，用于**根据明确的行为契约，静态审查一个小函数**。包含英文说明和原创合成示例：[契约](../skills/verified-engineering-audit-lite/examples/contract.md)、[代码](../skills/verified-engineering-audit-lite/examples/stock_gate.py)及[审查示例](../skills/verified-engineering-audit-lite/examples/worked-review.md)。

示例没有执行函数或建议的测试，不修改文件、不连接账户，也不使用网络。静态推断不等于已执行的测试；修复建议不等于已验证的修复。

将完整的 `skills/verified-engineering-audit-lite` 文件夹复制到 Codex 项目的 `.agents/skills/verified-engineering-audit-lite/`，或 Claude Code 项目的 `.claude/skills/verified-engineering-audit-lite/`。这些是本地设置说明，不代表已在所有宿主或账户上完成安装及评估。静态示例不需要执行 Python。

[完整版](https://ahmediscape.gumroad.com/l/verified-engineering-audit?utm_source=github&utm_medium=repository&utm_campaign=engineering_lite&utm_content=readme_zh)单独提供10个工程工作流程、23个审计领域及本地证据记录和报告工具。核心说明与参考资料主要为阿拉伯语。工具要求 Python 3.9+ 及受支持的 POSIX 安全输入输出功能；不会自动扫描项目。55个本地工具测试案例不是55次模型评估；完整领域仍标记为“仅提供说明”，有限的已测范围单独记录。

本原创 Lite 示例采用 [MIT 许可证](../LICENSE)，再发布时需保留声明。商业完整版适用独立条款。两者均不保证发现所有缺陷、生产就绪或安全认证。完整说明以[英文 README](../README.md)为主。
