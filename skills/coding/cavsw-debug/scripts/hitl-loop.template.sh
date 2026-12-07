#!/usr/bin/env bash
# 人工介入（HITL）故障复现回路模板（最后手段）。
# 复制本文件、改写下方步骤后运行；Agent 执行脚本，用户按终端提示操作。
#
# 用法：
#   bash hitl-loop.template.sh
#
# 两个辅助函数：
#   step "<指令>"              → 打印操作步骤，等待用户按 Enter
#   capture VAR "<问题>"       → 打印问题并读取回答存入 VAR（末尾以 KEY=VALUE 输出）
#
# 注意：capture 会把输入打印到终端供 Agent 读取；登录与敏感凭据请放在 step 中由人自行完成，
# 切勿用 capture 采集密码、token 或 API key。

set -euo pipefail

step() {
  printf '\n>>> %s\n' "$1"
  read -r -p "    [完成后按 Enter] " _
}

capture() {
  local var="$1" question="$2" answer
  printf '\n>>> %s\n' "$question"
  read -r -p "    > " answer
  printf -v "$var" '%s' "$answer"
}

# --- 在下方编辑具体步骤 ---------------------------------------------------

step "打开 http://localhost:3000 并完成登录。"

capture ERRORED "点击“导出”按钮，是否出现报错？(y/n)"

capture ERROR_MSG "粘贴脱敏后的报错信息（无则填 none）："

# --- 在上方编辑具体步骤 ---------------------------------------------------

printf '\n--- Captured ---\n'
printf 'ERRORED=%s\n' "$ERRORED"
printf 'ERROR_MSG=%s\n' "$ERROR_MSG"
