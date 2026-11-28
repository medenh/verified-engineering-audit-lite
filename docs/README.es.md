# Verified Engineering Audit Lite

[English](../README.md) · [العربية](README.ar.md) · Español · [简体中文](README.zh-CN.md)

Un recurso gratuito para **revisar estáticamente una función pequeña frente a su contrato de comportamiento**. Incluye instrucciones en inglés y un ejemplo sintético original: [contrato](../skills/verified-engineering-audit-lite/examples/contract.md), [código](../skills/verified-engineering-audit-lite/examples/stock_gate.py) y [revisión explicada](../skills/verified-engineering-audit-lite/examples/worked-review.md).

La revisión no ejecutó la función ni las pruebas propuestas. No modifica archivos, conecta cuentas ni usa la red. Una predicción estática no es una prueba ejecutada; una corrección sugerida no es una reparación verificada.

Copia la carpeta completa `skills/verified-engineering-audit-lite` a `.agents/skills/verified-engineering-audit-lite/` en un proyecto Codex o a `.claude/skills/verified-engineering-audit-lite/` en Claude Code. Son instrucciones locales; no una afirmación de instalación o evaluación en todos los hosts. El ejemplo estático no requiere ejecutar Python.

El [producto completo](https://ahmediscape.gumroad.com/l/verified-engineering-audit?utm_source=github&utm_medium=repository&utm_campaign=engineering_lite&utm_content=readme_es) es independiente:10 flujos de ingeniería,23 áreas de auditoría y utilidades locales para registros e informes. Su biblioteca principal está en árabe. Las utilidades requieren Python 3.9+ y funciones de E/S seguras compatibles con POSIX; no analizan proyectos automáticamente. Los 55 casos técnicos de las utilidades no son 55 evaluaciones de modelos; las áreas completas conservan el estado de solo instrucciones y documentan por separado los alcances medidos.

Este sampler original tiene [licencia MIT](../LICENSE), conservando el aviso. El producto comercial tiene términos separados. No garantiza detectar todos los defectos, preparación para producción ni certificación de seguridad. Consulta los detalles en el [README en inglés](../README.md).
