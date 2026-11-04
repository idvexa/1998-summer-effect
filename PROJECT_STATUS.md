# 《1998年的夏天》项目状态

同步任务：2026-11-05-private-github-sync-plan · 2026-11-05（Asia/Singapore）

当前版本：Visible Candidate 1 / C1（实验，未验收）

当前状态：C1尚未完成第二轮收敛或用户验收。官方回读is_saved=true但is_changed=true、scene_dirty=true；磁盘场景与编辑器控制值不一致。当前夜景输入、freezeTime=true仍保留。本轮未保存或恢复这些状态。

本次范围：检查现有Git、项目记录与GitHub连接；只写本地方案和任务记录；远程创建、origin配置、上传、算法变更均等待用户确认，当前不执行。

## 已实际验证

- [只读工程状态] 当前工程确为Visible-Test；C1参数为色彩1、颗粒.6，四模块开、时钟冻结，场景存在未保存修改。；证据：docs/evidence/information-system/current-mcp.json
- [历史编译证据核对] 当前两份AUSL文件MD5与既存精确编译成功记录相同；本轮未重编译，也不代表画质通过。；证据：docs/evidence/information-system/current-source-hashes.json, docs/evidence/information-system/historical-compile-evidence.json
- [既有媒体完整性] 人物/室内/夜景旧版及C1共6张独立PNG和对应6段MP4已存在，本轮只读取与哈希，没有生成图片。；证据：docs/evidence/information-system/existing-media-hashes.json, ../Outputs/capture-observations.json
- [版本保护] 信息任务开始前的Visible 57文件及原V02/V011各55受检文件未变化；新增文档/Git不属于旧清单。；证据：docs/evidence/information-system/source-preservation-check.json
- [Git与文档检查] 检查起点为f1b6f21、codex/project-records、4个提交、工作区干净、remote为空，三份记录检查通过。；证据：docs/evidence/github-plan-20261105/environment.json
- [本机GitHub认证] GCM已保存idvexa账号，禁用交互后使用现有凭据只读访问GitHub用户API返回200；没有输出或保存凭据。；证据：docs/evidence/github-plan-20261105/environment.json
- [应用发现] GitHub应用查询installed=false，现有连接器身份调用Unknown tool；未安装或授权，未证明ChatGPT可读取目标私仓。；证据：docs/evidence/github-plan-20261105/environment.json
- [推送准备的有限检查] 可达历史88个blob中74个文本按所列高置信格式检查未命中；没有跟踪敏感文件名候选或已忽略但仍被跟踪的文件。不是完整敏感信息排除证明。；证据：docs/evidence/github-plan-20261105/environment.json, docs/evidence/github-plan-20261105/source-preservation.json

## 仅代码实现

- 无新增记录。

## 尚未验证

- [画质验收] 用户尚未验收Visible C1；计划的第二轮颗粒收敛与后续场景回归未做。
- [相机与真机] Portra同景标定、真实GPU/FPS/手机功耗温升、RAW/HDR/端到端颜色域、完整无损GPU输出均未验证。
- [远程端到端] 私仓创建/写入、push、远端哈希回读、ChatGPT读取源码/图片和云端CI均未测试，也未配置。

## 存在问题

- [保存状态不一致] 磁盘main.scene为色彩.8/颗粒.45/freezeTime=false，而编辑器为1/.6/true；重新打开不能保证直接复现当前C1渲染。；证据：docs/evidence/information-system/saved-scene-excerpt.json, docs/evidence/information-system/current-mcp.json
- [画质与证据限制] 人物颗粒在第一轮观察中过强，尚未收敛；PNG经过有损录制，夜景1298×2048输入仅有1152×2048录制输出。Bloom静态clamp=65513而脚本请求3，未作实时getter核实。；证据：../Outputs/capture-observations.json, docs/evidence/information-system/current-mcp.json, Assets/Scripts/FilmProbe.ts
- [资料可移植性] 部分证据在仓库目录外及本机绝对路径下；当前check依赖本机文件，不能直接用于GitHub Actions。方案提出复制证据和新增相对路径索引，尚未执行。；证据：docs/GITHUB_SYNC_PLAN.md

## 未解决问题

- C1未验收、未收敛，人物颗粒偏强；不能把当前候选写成已完成版本。
- 场景未保存、冻结颗粒、夜景源未恢复；本轮信息整理不擅自修改。
- 原生Bloom实际运行clamp与输入输出颜色域未核实；没有可靠同景胶片标定。
- 有损预览PNG和夜景宽度变化限制严格原帧对照；原输入缺失细节不可恢复。
- 历史早期V0.1原目录曾有与旧清单不符的记录；本轮只复核明确列出的Visible/V02/V011，不扩展成所有早期版本均已证明一致。
- GitHub应用未安装；本机已认证不能代替ChatGPT的私仓权限。
- 当前远程仓库未创建；仓库归属/名称、Private与证据上传范围待用户确认。
- GitHub无法读取仓库外E盘资料，当前记录工具尚未适配云端路径。

## 下一步与优先级

- P0：向用户报告认证状态与待确认方案；确认前不创建远程、不上传。
- P0（确认后）：确认仓库归属/名称/Private、GitHub应用授权范围和证据上传范围，更新协作约定后实施。
- P1（确认后）：准备相对路径证据索引与明确的上传清单，保留历史提交，首次push后核对远端SHA并实测ChatGPT读取。
- P2：按用户后续任务处理C1场景保存和画质验收；本轮不继续算法优化。

## 同步与审计

本地任务日志：`docs/records/tasks/`。原始事实及媒体索引见本条任务的evidence和audit_sources。审计索引：`docs/audits/`。Git保存磁盘文件，不代表像塑未保存场景已落盘。
