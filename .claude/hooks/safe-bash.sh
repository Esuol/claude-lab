#!/bin/bash
# 从 stdin 读取 JSON 输入
INPUT=$(cat)

# 尝试使用 python3 提取 tool_input 中的 command 字段
# 注意：我们要处理可能的解析错误
COMMAND=$(echo "$INPUT" | python3 -c "import sys, json;
try:
    data = json.load(sys.stdin)
    print(data.get('tool_input', {}).get('command', ''))
except:
    print('')
")

# 检查是否包含危险的 rm -rf 指令
if [[ "$COMMAND" == *"rm -rf"* ]]; then
  echo "🚨 [Hook 拦截] 警告：检测到危险的删除指令 '$COMMAND'。该操作已被阻止。请尝试使用更安全的方式或手动执行。" >&2
  exit 2  # Exit 2 代表阻止该工具执行
fi

exit 0 # Exit 0 代表允许执行
