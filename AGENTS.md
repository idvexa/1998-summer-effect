# 《1998年的夏天》项目交接与同步约定

本文件只约束本项目的协作与记录，不替代官方 MCP 返回的工作区 AGENTS.md，也不扩大用户授权。

每次接手先读取 PROJECT_MASTER.md、PROJECT_STATUS.md、CHANGELOG.md 和 docs/SYNC_WORKFLOW.md；连接像塑后仍须核对实际 project_path，不能仅凭这些文档推断实时状态。

1. 用户与 ChatGPT 决定产品目标、视觉标准、验收要求、优先级。执行 AI 在明确范围内实现、测试、记录。设计冲突、技术限制或重大架构调整先报告；不暗中换目标。
2. 每项结论只能使用“已实际验证 / 仅代码实现 / 尚未验证 / 存在问题”，并注明验证类型、时间、版本及证据。编译、运行、视觉观察、用户验收、真机性能分别记录。
3. 开始任务登记基线 Git commit、当前源码哈希、MCP 工程路径及保存状态。任何未保存编辑器状态都必须明示；不为了整理记录擅自保存工程。
4. 每次任务结束（包括中断交接）填写 docs/TASK_RECORD_TEMPLATE.json 的独立副本，执行 tools/project_sync.py record，统一重建三份核心文件；不得只在聊天中报告。确认的目标变更还要更新 docs/MASTER_BASE.md，标注用户授权依据。
5. `python tools/project_sync.py check` 必须通过；关键节点再执行 audit，提供 ZIP 路径和哈希。审计包使用现有源文件和测试资料，不生成、重绘或重新编码图片。
6. Git只提交本测试工程中属于本轮的改动；缓存、MCP日志、凭据和临时文件不入库。用户于2026-11-05明确授权创建并同步`idvexa/1998-summer-effect`私有仓库，范围为源码、Shader、项目记录及必要测试证据；后续按docs/SYNC_WORKFLOW.md同步同一私仓。其他仓库、公开访问、发布、强制推送、破坏性reset及覆盖历史工程仍未授权。正式画质版本号由用户确认，记录提交不等于产品升级。
7. 当前完整任务 A 已取消。C1-Saved-Test为保护产品基线。当前仅在独立RenderDiag-Test验证现有算法的实际渲染、模块贡献及临时强化响应，归档用户确认四宫格；不改Shader或FilmProbe、不开发V0.3、不做画质优化。完成诊断后停止等待ChatGPT检查，不自动进入下一任务。
8. 新分支/测试工程必须写明记录的唯一权威位置；不要把复制出来的旧三份文档当作新的实时状态。MCP handoff 是工具续接摘要，若与证据或用户最新指令冲突，应修正摘要而非掩盖差异。

记录脚本不能替执行 AI 证明画质，也不能自行读取其他聊天。任务交付前同步是执行流程，不是后台监视服务。

当前唯一活动诊断工程/记录根：E:/XiangsuProjects/1998-Summer-RenderDiag-20261105/RenderDiag-Test，分支codex/render-chain-diagnostic。原C1-Saved-Test（d7bea357）及旧Visible-Test冻结保留，不回写其工程或核心文档。Source/C1-AUSL为可读C1源档，Assets原生封装材质未改；新增RenderChainProbe只用于本副本参数输入诊断，保存时boost/report均false。用户四宫格位于docs/visual-standards，标签「AI 概念参考，非像塑实际渲染成果」，不可冒充渲染输出。


## 最新候选开发中断（2026-11-05）

当前权威工作根为`E:/XiangsuProjects/1998-Summer-ReleaseCandidate-20261105/Summer-Test`，分支`codex/warm-dark-release-candidate`。用户新授权三个阶段连续开发，覆盖此前诊断后停止限制；保留C1和9252fac诊断快照。当前因桌面Esc中止而保留中断状态，非最终交付。

当前最新源码在Assets/Materials文本omtl，Source/C1-AUSL仅为原C1存档。暗部/颜色/局部Halation/颗粒和Bloom已修改；最新toe精确编译但未重渲染。首轮五项包含额外日光，不含真正夕阳；候选动态和手机性能待完成。编辑器有未保存场景参数，必须读取PROJECT_STATUS及docs/evidence/release-candidate-20261105/README.md，不得将磁盘或首轮结果当最终状态。
