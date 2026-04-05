 ## 文档
 
 以下是各个文件的详细作用：

  1. .claude-plugin/plugin.json (插件的心脏)

  这是清单文件 (Manifest)。Claude Code 在加载目录时，首先找的就是它。
  - 作用：定义插件的元数据（名称、版本、作者）。
  - 关键点：有了这个文件，Claude 才会把这个文件夹当成一个“插件”来解析，而不是普通的文件夹。
  - 扩展能力：如果你以后想给插件增加配置项（比如 API Key），也都在这里声明。

  2. commands/health-check.md (新的快捷键)

  这个文件定义了一个自定义命令，你会发现在安装插件后，输入 / 就会出现 /health-check。
  - 作用：封装一段复杂的 Prompt。
  - 原理：文件顶部的 YAML 区（Frontmatter）定义了命令的名字。文件体（Markdown 内容）是告诉
  Claude 收到命令后该干什么。
  - 优势：你可以把公司常用的固定流程（比如“准备发布周报”、“环境一键检查”）写成 MD
  文件，从此告别重复输入长指令。

  3. agents/inspector.md (随叫随到的专家)

  这个文件定义了一个子代理 (Subagent)。
  - 作用：创建一个拥有特定性格和工具权限的“分身”。
  - 原理：
    - model: haiku：指定它用最快的模型。
    - description：非常重要！这是它的“招工广告”。当你问“帮我查查代码哪里写得烂”时，主代理会通
  过这段描述识别出 inspector 最适合干这活。
  - 价值：它让任务处理更专业。主代理像个项目经理，而子代理就是具体的实施专家。

  ---
  总结：为什么要把它们包成 Plugin？

  如果你只是自己用，写在 CLAUDE.md (Memory) 里也可以。但包成 Plugin 的终极意义在于：

  1. 一键部署：你可以把这个 my-plugin 文件夹扔到 GitHub 上。你同事只需要运行 /plugin install
  github:your-name/my-plugin，就能瞬间拥有和你一模一样的命令、专家和自动化流程。
  2. 命名空间：插件会自动给命令加上前缀（如
  /project-health:health-check），防止和你装的其他一百个插件冲突。
  3. 模块化管理：当你不想要这套功能时，只需 /plugin disable，你的 CLAUDE.md 依然保持清爽。


##执行
  1. 修改 ~/.claude/settings.json：
  我们将添加一个名为 local-market 的市场，它的源就是你现在的插件目录。
  2. 更新后的配置预览：
  "pluginMarketplaces": [
    {
      "name": "local-market",
      "source": "settings",
      "plugins": [
        {
          "name": "project-health",
          "source": "/Users/berlinen/berlin/www/claude-howto/my-plugin"
        }
      ]
    }
  ]

  你想让我帮你把这段配置写进你的全局设置吗？

  写完后，只要执行 /reload-plugins，你的插件就能原地复活！