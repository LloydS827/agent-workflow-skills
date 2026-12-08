# 定制与贡献

本项目按适用范围将技能分为两个纯开源物理分桶（`skills/core/` 通用核心 `cav-*`、`skills/coding/` 软件工程 `cavsw-*`），优先在对应桶的原技能目录中逐项校订和定制，让调用者始终有一个明确入口。需要协助新建或修订技能时，请显式调用 `/cav-skill-builder`（[cav-skill-builder](skills/core/cav-skill-builder/SKILL.md)）。当前使用方法见 [README](README.md)，原始版本见 [来源说明](SOURCES.md)。

## 修订原则

1. **方法归 Skill，结构归 Template**：不要把特定协作平台的页面结构、数据库字段或私有链接写进技能正文；平台配置留给工具原生模板。
2. **单技能自包含**：严禁跨技能目录的 `../` 相对链接；较长的细则、模板与样例放入该技能自身的 `references/` 按需读取。
3. **统一命名与严格门控**：通用技能采用小写 `cav-*`、软件工程技能采用小写 `cavsw-*`（满足 DSH `^[a-z0-9]+(?:-[a-z0-9]+)*$` 正则）；统一 4 字中文名、`agents/openai.yaml` 的 `【中文名】` 前缀与严格门控 `description`（仅英文名／简名或中文名显式点名触发，禁普通中文误触）。
4. **验证先行**：修改后必须运行 `python3 scripts/check.py` 与临时目录安装校验；重要行为改动应补独立对照测试并将结果与未覆盖边界如实记入 [验证记录](docs/validation.md)。
5. **归属与隐私**：保留上游作者声明与 `licenses/mattpocock-skills-MIT.txt`，不得引入本机绝对路径、私有链接、密钥或未脱敏内部信息。
