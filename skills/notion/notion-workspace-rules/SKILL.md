---
name: notion-workspace-rules
description: 提供本团队 Notion 项目主页布局、方案存档、双库结构与记录写入回读约定。供 init-notion-project、to-notion、to-pm 等 Notion 技能按需调用；属团队自用套件。
---

# Notion 工作区与记录写入约定

为团队自用的 Notion 技能提供统一的读写护栏与项目结构约束，避免各入口重复维护同一套规则。读取本技能仅获取约定，不启动其他显式入口技能。

## 按场景读取参考

1. **检查工具权限、定位页面、写入与回读**：读取 [项目记录写入](references/record-writing.md)。其中[通用规则](references/record-writing.md#通用规则)约定写入前告知、局部更新、重试核对与交付入口；[Notion 约定](references/record-writing.md#notion)与[Notion 执行管理](references/record-writing.md#notion-执行管理)约定 MCP 检查、权限缺口处理及数据库回读。
2. **建立主页、归档方案或配置 Issues／里程碑库**：读取 [Notion 项目布局](references/notion-project.md)。按当前操作查阅对应小节：[分阶段建立](references/notion-project.md#分阶段建立)、[方案存档](references/notion-project.md#方案存档)、[主页](references/notion-project.md#主页)、[Issues](references/notion-project.md#issues)、[Milestones](references/notion-project.md#milestones) 与[写入与核对](references/notion-project.md#写入与核对)。

## 适用边界

本技能属于团队 Notion 自用套件，服务于 `init-notion-project`、`to-notion`、`to-pm` 及尚未完成解耦的过渡技能。具体页面 ID、父页名称、工种与字段始终以当前项目约定和工具实际 schema 为准，不在此写死。
