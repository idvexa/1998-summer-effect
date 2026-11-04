# 《1998年的夏天》项目状态

同步任务：2026-11-05-information-system-ordering-fix · 2026-11-05（Asia/Singapore）

当前版本：Visible Candidate 1 / C1（实验，未验收）

当前状态：C1尚未完成第二轮收敛或用户验收。官方回读is_saved=true但is_changed=true、scene_dirty=true；磁盘场景与编辑器控制值不一致。当前夜景输入、freezeTime=true仍保留。本轮未保存或恢复这些状态。

本次范围：只建立信息管理与协作机制；只读核对当前工程、整理既有证据，初始化本地Git；不保存像塑场景、不改参数、不编译/预览新效果、不创建远程或上传。

## 已实际验证

- [只读工程状态] 当前工程确为Visible-Test；C1参数为色彩1、颗粒.6，四模块开、时钟冻结，场景存在未保存修改。；证据：docs/evidence/information-system/current-mcp.json
- [历史编译证据核对] 当前两份AUSL文件MD5与既存精确编译成功记录相同；本轮未重编译，也不代表画质通过。；证据：docs/evidence/information-system/current-source-hashes.json, docs/evidence/information-system/historical-compile-evidence.json
- [既有媒体完整性] 人物/室内/夜景旧版及C1共6张独立PNG和对应6段MP4已存在，本轮只读取与哈希，没有生成图片。；证据：docs/evidence/information-system/existing-media-hashes.json, ../Outputs/capture-observations.json
- [版本保护] 信息任务开始前的Visible 57文件及原V02/V011各55受检文件未变化；新增文档/Git不属于旧清单。；证据：docs/evidence/information-system/source-preservation-check.json
- [本地Git] 此前无Git，现已本地初始化codex/project-records，未创建远程。；证据：docs/evidence/information-system/git-initialization.json
- [记录自动化] 记录脚本已实际运行。初始同步及防覆盖检查通过；最终追加时发现CHANGELOG排序缺陷，现已修复并通过跨持久化回归。审计ZIP-001已校验；最终修订包在本地提交后导出，收据见docs/audits。工具不替代画质判断或跨聊天读取。；证据：tools/project_sync.py, docs/evidence/information-system/records-validation.json, docs/evidence/information-system/ordering-regression.json, docs/evidence/information-system/final-integrity.json, docs/audits/1998-Summer-InfoSystem-20261105-001.json

## 仅代码实现

- 无新增记录。

## 尚未验证

- [画质验收] 用户尚未验收Visible C1；计划的第二轮颗粒收敛与后续场景回归未做。
- [相机与真机] Portra同景标定、真实GPU/FPS/手机功耗温升、RAW/HDR/端到端颜色域、完整无损GPU输出均未验证。

## 存在问题

- [保存状态不一致] 磁盘main.scene为色彩.8/颗粒.45/freezeTime=false，而编辑器为1/.6/true；重新打开不能保证直接复现当前C1渲染。；证据：docs/evidence/information-system/saved-scene-excerpt.json, docs/evidence/information-system/current-mcp.json
- [画质与证据限制] 人物颗粒在第一轮观察中过强，尚未收敛；PNG经过有损录制，夜景1298×2048输入仅有1152×2048录制输出。Bloom静态clamp=65513而脚本请求3，未作实时getter核实。；证据：../Outputs/capture-observations.json, docs/evidence/information-system/current-mcp.json, Assets/Scripts/FilmProbe.ts

## 未解决问题

- C1未验收、未收敛，人物颗粒偏强；不能把当前候选写成已完成版本。
- 场景未保存、冻结颗粒、夜景源未恢复；本轮信息整理不擅自修改。
- 原生Bloom实际运行clamp与输入输出颜色域未核实；没有可靠同景胶片标定。
- 有损预览PNG和夜景宽度变化限制严格原帧对照；原输入缺失细节不可恢复。
- 历史早期V0.1原目录曾有与旧清单不符的记录；本轮只复核明确列出的Visible/V02/V011，不扩展成所有早期版本均已证明一致。

## 下一步与优先级

- P0：用户/ChatGPT阅读三份核心记录或本次审计ZIP，确认对当前C1现场和未验证项理解一致；本轮信息机制任务已完成，不继续画质开发。
- P0（后续开发任务）：先记录/解决未保存场景与冻结预览状态，避免覆盖当前现场；再依据用户与ChatGPT方向决定C1是否继续。
- P1（待后续范围确认）：人物颗粒收敛及肤色层次、三场景复核；计划的第二轮尚未实施。
- P2：补齐颜色域/Bloom实值、无损读回与多肤色/真机证据；完整任务A已取消，不自动恢复。

## 同步与审计

本地任务日志：`docs/records/tasks/`。原始事实及媒体索引见本条任务的evidence和audit_sources。审计索引：`docs/audits/`。Git保存磁盘文件，不代表像塑未保存场景已落盘。
