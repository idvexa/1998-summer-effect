# 任务交付与跨聊天同步

## 每次任务的固定流程

1. 读取三份核心记录与本项目AGENTS.md，连接官方MCP核对当前工程；登记Git起点、源文件哈希、编辑器保存状态和用户范围。
2. 只在授权副本工作。为实际变更保留diff；为实际测试保留结果文件、时间、版本/源码哈希、输入和输出来源。未测试项明确保留，不用编译或截图替代其他验证。
3. 复制 `docs/TASK_RECORD_TEMPLATE.json` 成一个新的任务JSON，填真实事实。`verification`每条必须有四种状态之一和验证种类；“已实际验证”必须引用真实证据文件。手动观察仍由执行AI负责，不会因脚本运行而自动成立。
4. 若用户已确认产品目标/架构改变，更新 `docs/MASTER_BASE.md` 并在变更条目记录授权来源；否则不改变它。把当前实际参数、模块连接顺序、版本/保存状态、问题和建议写进任务JSON。
5. 在工程根目录运行：

   ```powershell
   python tools/project_sync.py record docs/records/pending/新的任务.json
   python tools/project_sync.py check
   ```

   `record`保存不可覆盖的任务日志，并统一重建PROJECT_MASTER.md、PROJECT_STATUS.md、CHANGELOG.md；`check`检查三份文件一致及证据哈希。不得复用已有task_id；更正也要新建条目并说明替代关系。

6. 检查本地Git差异后提交本轮授权的文件。Git只保存磁盘快照；未保存的像塑场景仍是未保存状态。别为提交记录擅自保存、改参数或重置预览。
7. 开发版本/验收/工程切换/审计交接等关键节点运行：

   ```powershell
   python tools/project_sync.py audit --output E:/XiangsuExports/1998-Summer-新的任务-唯一时间.zip
   ```

   它打包当前工程源文件、三份记录、事实证据和任务指定的现有外部资料，附SHA-256、Git提交和工作区diff；逐字节复制，不处理图片。禁止覆盖旧ZIP。`docs/audits/`保存收据，ZIP旁有校验文件。审计收据属于生成该ZIP之后的元数据，可能位于下一个本地提交；以ZIP内manifest记录的提交和文件哈希定位快照。
8. 最终回复链接三份记录及审计包，说明变化、实际验证、仍未验证和下一步；本轮无算法/图片变化时也明确记录。更新MCP handoff指向当前核心记录，清除失效摘要。

## 结论口径

| 状态 | 含义 |
|---|---|
| 已实际验证 | 只覆盖所写验证类型和范围，有具体证据；必须说明是本轮还是历史结果。 |
| 仅代码实现 | 代码/配置中存在，但相应运行行为或视觉效果没有被证明。 |
| 尚未验证 | 缺设备、数据、接口或尚未开展。不能推定通过或失败。 |
| 存在问题 | 已观察到失败、退化、证据缺口、状态不一致或交付未完成；说明影响及待处理项。 |

编译、脚本运行、材质绑定、视觉观察、用户验收、真机性能必须分项。文件MD5用于对应已有编译记录；交付完整性使用SHA-256。不将主观观感、像素变化或黑白比例当Portra还原评分。

## 与ChatGPT和其他聊天共享

日常提供三份核心文档；完整审查上传最新审计ZIP。接手者先读PROJECT_STATUS.md，再读MASTER和CHANGELOG，按证据路径查源码与原始媒体。

本机制不自动读取另一聊天、不主动发送消息、不后台监控。所谓“自动同步”是执行AI在每次任务交付前调用统一脚本，自动更新三份文件；证据和设计结论仍需要负责该任务的AI准确填写。当前唯一活动记录根在PROJECT_MASTER.md中注明，禁止多个聊天各自维护互相矛盾的“当前版本”。

## 本地Git范围

本轮只在独立RenderDiag-Test中管理，分支codex/render-chain-diagnostic，保留从d7bea357继承的完整Git历史。C1-Saved-Test、旧Visible-Test、V0.1.1/V0.2及原测试资料均保护保留。当前活动记录根以PROJECT_MASTER.md为准；本次诊断不等于产品升级或画质验收。用commit+源码哈希+原视频/输入定位结果。

## 已授权的私仓同步（2026-11-05）

用户已明确授权`idvexa/1998-summer-effect`，必须始终为Private，仅同步信息，不等于发布抖音特效。HTTPS origin中不含凭据，Git由本机GCM取用现有登录；不得把令牌写进文件或URL。

首次同步保留原分支，新增main指向同一提交，不生成冲突的远端初始提交。以后按任务在`codex/<任务>`分支修改、记录、验证、提交并推送；通过PR评审后整合main。不自动合并或切换公开性。回退用revert的新提交；查看历史用独立副本/worktree，不覆盖原工程。

每次任务交付前：

1. 补充`docs/evidence/shared/`及其manifest中的相对路径证据，原字节复制、SHA-256核对；原文件留存。大视频/审计ZIP默认保留本地；本轮用户明确要求上传诊断短片，已选择必要原生2–3秒视频（单文件不足6MiB）随独立分支同步，完整ZIP仍只留E盘。
2. 运行record和check，更新三份文档，区分四种验证状态。当前任务只能引用仓库内证据路径；历史任务原件不改写。
3. 明确逐项暂存本轮文件，再运行`python -X utf8 tools/repo_guard.py`，检查全部可达历史及暂存blob、敏感文件名、已知凭据格式、个人邮箱、图片GPS/身份元数据、25MiB单文件上限和共享证据哈希。检查是有限规则，不代表绝对排除敏感信息。机器缓存路径已有人工审查说明。
4. 查看暂存差异，提交本轮文件。推送前用已登录GitHub的仓库页面或官方API确认目标仍为Private；无法确认则停止推送。
5. `git push -u origin codex/<任务>`进行普通推送，不用force。仓库本地已配置`core.hooksPath=.githooks`，pre-push运行记录检查和上传检查；新克隆需执行`git config core.hooksPath .githooks`，本机需Python 3.11及Pillow。钩子只读检查，不自动读取凭据、提交或联网。
6. 对比本地/远端分支SHA，必要时从远端读回关键文档、Shader和PNG核对哈希，提供仓库链接、分支和完整commit。ChatGPT读取能力由ChatGPT单独验收，不从本机API成功推断。

新克隆的当前记录check和证据检查只依赖仓库内资料；不要求历史E盘路径存在。不配置云端CI或后台定时上传。完整审计ZIP保留E盘，仓库中保存收据。


## 最新候选开发中断（2026-11-05）

当前权威工作根为`E:/XiangsuProjects/1998-Summer-ReleaseCandidate-20261105/Summer-Test`，分支`codex/warm-dark-release-candidate`。用户新授权三个阶段连续开发，覆盖此前诊断后停止限制；保留C1和9252fac诊断快照。当前因桌面Esc中止而保留中断状态，非最终交付。

当前最新源码在Assets/Materials文本omtl，Source/C1-AUSL仅为原C1存档。暗部/颜色/局部Halation/颗粒和Bloom已修改；最新toe精确编译但未重渲染。首轮五项包含额外日光，不含真正夕阳；候选动态和手机性能待完成。编辑器有未保存场景参数，必须读取PROJECT_STATUS及docs/evidence/release-candidate-20261105/README.md，不得将磁盘或首轮结果当最终状态。
