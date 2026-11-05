# 《1998年的夏天》变更记录

同步任务：2026-11-05-lut-optics-runtime-test · 2026-11-05（Asia/Singapore）

编译、运行、视觉观察和用户验收分开记录；历史回填不视为本轮重测。

## 2026-11-05 · 2026-11-05-lut-optics-runtime-test

从chatgpt/lut-optics-test建立独立像塑工程，完成LUT、动态颗粒和Bloom的原生保存、关闭重开、三态同源渲染及3秒动态预览测试。三模块均有实际运行证据；未改算法。

版本：LUT + 光学模块独立运行测试（不构成V0.3或最终画质版本）；未升级产品版本；新增独立运行测试工程状态、实际渲染证据和记录。

- `Assets/main.scene / Assets/main.scene.extra / effect.dyehpj / Assets/*.extra`：在独立副本中由像塑原生保存并关闭重开；保留分支既定LUT+颗粒+Bloom配置，序列化运行时资源元数据。；原因：验证Git分支配置在新路径中经原生保存后仍能真实运行，不依赖历史编译记录。；测试：重开后保存标志干净；材质编译succeeded、OTSC退出码0；运行时颗粒时钟递增，Bloom getter与LUT画面差异均存在。。
- `docs/evidence/lut-optics-test-20261105/`：保存同源原图、仅LUT、LUT+颗粒+Bloom的720x1280原生录制解码帧、三联图、3秒完整预览和颗粒/Bloom隔离证据。；原因：提供可复核的实际像塑输出，证明三个模块参与最终渲染。；测试：原图vs LUT RGB MAD 17.355；LUT vs完整2.596；Bloom隔离2.321；完整时域MAD0.1241，颗粒隔离0.0859，均高于仅LUT控制0.0452。。
- `docs/LUT_OPTICS_TEST_RESULT_20261105.md / 三份核心记录 / docs/records/tasks/2026-11-05-lut-optics-runtime-test.json`：登记实际参数、执行顺序、编译与运行结果、证据格式限制和未验证项。；原因：让GitHub状态与独立像塑工程实测一致，区分运行通过和最终画质验收。；测试：由project_sync统一生成核心记录并执行check；最终结果以本轮检查输出为准。。

## 2026-11-05 · 2026-11-05-lut-import-preview

在独立像塑测试副本中导入用户提供的暖暗 LUT，关闭旧算法链避免叠加，完成同源真实预览前后对比并保存工程。

版本：LUT 独立测试副本（不构成V0.3或最终画质验收）；未升级正式产品版本；新增独立 LUT 测试副本和实际预览证据。。

- `Assets/1998_summer_warmdark_512.png / Assets/main.scene / effect.dyehpj`：导入512x512用户LUT，绑定现有原生Filter；设为无压缩、无mipmap、Linear、Clamp；强度1，关闭额外色彩校正和旧处理链。；原因：按用户要求仅验证附件 LUT，并防止旧算法叠加影响判断。；测试：官方MCP导入和绑定成功；保存后回读Filter仍绑定该LUT，工程is_changed=false、scene_dirty=false。。
- `docs/evidence/lut-preview-20261105/`：保存处理前、LUT处理后原生720x1280解码帧、并排对比图、两段像塑原生预览录制和参数报告。；原因：提供可复核的实际处理前后画面。；测试：同一静态实拍输入、相同预览取景；RGB通道MAE为13.493/15.656/22.914，变化像素比例0.99928。。
- `PROJECT_MASTER.md / PROJECT_STATUS.md / CHANGELOG.md / docs/records/tasks/2026-11-05-lut-import-preview.json`：把本轮独立LUT测试状态、参数、证据和限制同步到既有项目信息系统。；原因：保持GitHub与实际工程状态一致。；测试：由既有project_sync工具生成并执行一致性检查；结果以本轮check输出为准。。

## 2026-11-05 · 2026-11-05-warm-dark-candidate-interrupted

建立独立候选并复用C1链路，首轮人物/室内/路面/夜景/额外日光实际对照已输出；最后toe修订仅精确编译未重渲染。桌面Esc中止，未完成第三阶段和最终保存。

版本：暖暗胶片候选开发中（非最终版，未验收）；未升级正式产品版本；未完成最终画质验收。

- `Assets/Materials/1998胶片成像.omtl`：复用壳实现单调印相明暗曲线、亮度依赖色彩、肤色保护、13采样局部Halation；最后改善toe深阴影斜率；原因：按用户最终视觉目标连续优化；测试：首轮MD5 45d4d7cfaa937f171592c29313ef6fd1已实际渲染；当前9d0f897cdc271f274b17b9294d2496b3精确编译succeeded但未重测画面。
- `Assets/Materials/1998胶片颗粒.omtl / Assets/Scripts/FilmProbe.ts`：细颗粒减幅/24Hz；更新默认值和Bloom参数；冻结时显式Clock0；原因：细腻动态颗粒与局部高光，复用现有控制；测试：颗粒编译succeeded；脚本compile_state=succeeded、OTSC exit0；候选动态视频待测。
- `docs/evidence/release-candidate-20261105/ / 三核心记录`：保留真实首轮媒体、源码、精确编译和未保存状态；记录中断而非最终完成；原因：保护证据对应关系及原版本；测试：原C1 200文件哈希不变；首轮相同源旁路/效果输出保留，无AI生成成果。

## 2026-11-05 · 2026-11-05-render-chain-diagnostic

原生C1冷打开后实际渲染通过；四模块最终贡献可测，动态颗粒递增并有连续帧控制。保留原尺寸视频/PNG及参考原件。用户随后授权连续三阶段开发，诊断快照保留作为新任务起点。

版本：C1 / 渲染链路诊断快照（无画质升级）；未改变产品版本；诊断结果与用户视觉参考归档。

- `Assets/Scripts/RenderChainProbe.ts / Assets/main.scene及extra`：添加独立运行getter与临时强化探针，原生绑定保存；最终boost/report=false；原因：检验实际参数及强化响应，保留原算法；测试：MCP脚本编译succeeded、OTSC exit0；只读探针前后MAE=0；原FilmProbe/材质不变。
- `docs/evidence/render-chain-diagnostic-20261105/ / tools/analyze_render_chain.py`：收录原生录制、原尺寸解码PNG、参数日志、静态与时域指标；原因：证明真实输入上的实际贡献；测试：正常vs旁路MAE7.38764；强化vs正常16.89567；四消融非零；动态时钟递增。
- `docs/visual-standards/ / docs/MASTER_BASE.md / README.md / AGENTS.md / docs/SYNC_WORKFLOW.md / docs/RENDER_CHAIN_DIAGNOSTIC_REPORT.md`：标注AI概念参考，登记八项标准、活动诊断位置、可复核方法和未验证项；原因：用户最终视觉参考与同步要求；测试：原附件字节归档；概念参考没有混入实拍输入/结果。

## 2026-11-05 · 2026-11-05-c1-unification-delivery

C1独立副本状态固化与千禧年暖暗油画胶片标准已交付核查分支；195项远端克隆文件哈希一致、可移植检查通过，完整历史与原196文件保留。当前副本保存标志干净，停止等待ChatGPT核查。

版本：Visible Candidate 1 / C1（状态已保存统一，仍未画质验收）；无新画质版本、无V0.3；仅现有C1状态固化和用户确认视觉目标的记录变更。

- `docs/evidence/state-unification-20261105/remote-roundtrip.json / delivery-live-status.json / original-final-hashes.json`：登记源状态提交37e2e7228f737715f8f0fb4d78f5fed8e688bc05的远端SHA/全新克隆195文件哈希、最终活动副本保存标志及旧工程196文件核对；原因：用实际结果证明同步完成和原版本保护，避免只留准备推送的计划；测试：远端SHA一致、195文件一致、三核心文档及46证据检查通过；新副本is_changed=false/scene_dirty=false，旧196文件全部保持哈希。
- `PROJECT_MASTER.md / PROJECT_STATUS.md / CHANGELOG.md / docs/records/`：把远端验证和已完成审计收据纳入统一最终记录，保留视觉未验收、重启dirty及材质二进制验证限制；原因：用户要求提交真实可核查的状态，完成后停止；测试：随后record/check，普通推送本条交付记录；无场景或源码变更。

## 2026-11-05 · 2026-11-05-c1-state-unification-visual-standard

分别备份原磁盘和C1内存状态；原生另存到独立C1-Saved-Test并实际关闭重启读取，公开场景/材质属性一致。登记「千禧年暖暗油画胶片」视觉标准，保留原工程与历史，未改算法或开发V0.3。

版本：Visible Candidate 1 / C1（状态已保存统一，仍未画质验收）；无新画质版本、无V0.3；仅现有C1状态固化和用户确认视觉目标的记录变更。

- `Assets/main.scene / effect.dyehpj / Graph/graph.json / Assets原生资源`：通过像塑原生另存保存当前C1内存状态到新副本；场景仅色彩.8→1、颗粒.45→.6、冻结false→true；保存当前夜景和编辑器元数据/资源封装；原因：消除旧磁盘与最新内存参数不一致，保留原工程；测试：新实例generation确认实际重启；完整公开场景、两材质参数与原内存相同；第二次仅保存后标志干净；最终7个工程文件的原生序列化差异全部登记。
- `Source/C1-AUSL/ / docs/evidence/state-unification-20261105/`：原字节保留两份可读C1文本材质；收录磁盘/内存双备份清单、前后回读、原生文件diff、参数归属、保存标志及保护证据；原因：编辑器另存自动将活动omtl封装为TTEH二进制，仍需可审查源码和真实格式变更边界；测试：两可读源档与基线原字节一致，FilmProbe.ts不变；旧196文件最终哈希不变；没有反解二进制或宣称其独立源码等价已证明。
- `docs/MASTER_BASE.md / PROJECT_MASTER.md`：正式登记千禧年暖暗油画胶片的九项要求和用户授权，Portra 400保留为技术参考，不再唯一目标；更新新活动根与源码位置；原因：用户已明确最终视觉方向，下一阶段需同一标准；测试：逐条覆盖用户要求；仅文档标准确认，未按标准优化或验收当前C1。
- `PROJECT_STATUS.md / CHANGELOG.md / README.md / AGENTS.md / docs/SYNC_WORKFLOW.md / docs/STATE_UNIFICATION_REPORT.md / docs/records/`：同步状态、差异报告、活动根/分支、重启dirty限制和用户报告的ChatGPT读取成功，保持历史任务记录原件；原因：让ChatGPT依据新副本和同一commit独立核查；测试：本轮记录统一生成后执行check、凭据/证据检查及审计；私仓普通推送后另行回读SHA，不将当前记录生成等同push已完成。

## 2026-11-05 · 2026-11-05-private-github-delivered

指定Private仓库已建立并普通推送完整历史与资料；149个远端克隆文件逐项哈希一致，状态/Shader/PNG经API读回一致；可移植检查通过。ChatGPT独立读取仍待验收。

版本：Visible Candidate 1 / C1（实验，未验收）；无产品版本升级；新增私仓信息同步及其验证记录。

- `Git origin / main / codex/project-records`：创建idvexa/1998-summer-effect Private，配置无凭据HTTPS origin，普通推送main与原记录分支，保留原始5提交及新增记录提交；原因：用户明确授权私仓创建与信息同步，支持完整对比和回退；测试：首推提交bffd6cccfb4864923540013f0d40ede081806e7b，两远端分支SHA一致；重新克隆149文件逐项SHA-256一致；最终记录提交随后普通推送。
- `docs/evidence/shared/ / README.md / docs/SYNC_WORKFLOW.md / AGENTS.md`：交付46项原字节共享证据与相对路径索引，登记私仓同步/任务分支/普通推送/revert和检查钩子；历史记录不改写；原因：让ChatGPT按同一commit读取源代码、实际参数、渲染证据与状态；测试：全新远端克隆中project_sync check与repo_guard通过，46项证据哈希通过；本地core.hooksPath已配置且首推实际执行两检查。
- `docs/evidence/github-sync-20261105/remote-roundtrip.json / source-preservation-final.json`：记录私仓元数据、两远端ref、重新克隆及API文件读回、可移植性和原文件保护结果；原因：用实际远程结果区分本机认证、上传成功和ChatGPT读取权限；测试：149文件一致，API状态/成像Shader/PNG三项一致；167个受保护文件最终仍不变。Python API间歇证书错误后改用Windows curl的正常TLS验证成功，未关闭证书校验。
- `PROJECT_MASTER.md / PROJECT_STATUS.md / CHANGELOG.md / docs/records/ / docs/audits/`：同步最终真实状态并在本记录生成后导出完整审计ZIP；收据保存在docs/audits，ZIP留E盘不上传；原因：任务交付需统一记录和可离线独立审查的证据包；测试：record/check已按流程运行；随后audit执行CRC与每文件SHA-256检查，实际结果以对应审计收据为准。

## 2026-11-05 · 2026-11-05-private-github-prepared

按用户明确授权创建idvexa/1998-summer-effect，API确认Private；补齐可移植证据、备份和上传检查，准备普通推送。此条不宣称push或ChatGPT读取已通过。

版本：Visible Candidate 1 / C1（实验，未验收）；产品版本不变；仅私仓同步和项目协作资料。

- `AGENTS.md / docs/SYNC_WORKFLOW.md / docs/GITHUB_SYNC_PLAN.md / README.md`：登记用户已批准的指定私仓上传范围，建立任务分支、记录、普通推送、SHA回读与revert流程；原因：用户明确授权创建1998-summer-effect私仓，避免继续引用旧的待确认限制；测试：仓库官方API回读private=true/visibility=private；push尚未执行。
- `docs/evidence/shared/`：逐字节复制46项既有输入、V011/V02五场景及C1三场景结果、6段C1录制、源码基线及历史报告；建立相对路径manifest和来源导航；原因：让ChatGPT在同一commit读取素材、结果和参数，而不依赖E盘外部路径；测试：46项SHA-256/字节数通过；PNG未生成或重编码；C1未验收及有损录制/夜景尺寸变化限制保留。
- `.gitignore / .githooks/pre-push / tools/repo_guard.py`：扩充凭据和缓存排除；增加历史/暂存blob、元数据、体积与证据哈希的本地推送前检查；原因：防止后续误传敏感信息和不必要大文件；测试：8项安全工具检查通过；初版将压缩像素误识别成邮箱，修正为文本/解码元数据检查后通过；两份真实报告均保留。
- `docs/evidence/github-sync-20261105/`：登记本地bundle备份、167个受保护文件核对、实时身份只读回读、私仓创建和安全检查结果；原因：可核对授权、历史保护与当前同步边界；测试：原Visible57/V02与V011各55文件哈希不变；已有5个Git提交保留。

## 2026-11-05 · 2026-11-05-private-github-sync-plan

只读核对Git/GitHub并形成待确认的私仓同步方案；本机idvexa认证有效，GitHub应用未安装，未创建远程或上传，胶片C1状态不变。

版本：Visible Candidate 1 / C1（实验，未验收）；产品版本不变；仅本地协作方案和记录提交。

- `docs/GITHUB_SYNC_PLAN.md`：写明认证现状、待配置事项、源码与证据范围、凭据排除、完整历史/回退和确认后的具体流程；原因：让用户与ChatGPT按同一commit读取可审查状态；测试：本机GCM现有账号经只读GET /user返回200；本地记录检查通过；没有测试仓库写入或ChatGPT私仓读取。
- `docs/evidence/github-plan-20261105/`：保存去除凭据值的环境、历史检查和源码保护事实；原因：区分本机认证、应用连接和远程读写能力；测试：4提交/88 blob的高置信规则未命中，57+55+55既有文件不变；规则检查不等同完整安全审计。
- `PROJECT_MASTER.md / PROJECT_STATUS.md / CHANGELOG.md / docs/records/`：按本轮计划任务同步，保留C1未保存未验收事实；原因：每次任务结束更新统一入口；测试：随后执行record/check；不修改胶片源码或原始工程。

## 2026-11-05 · 2026-11-05-information-system-ordering-fix

信息系统最终复核：修复追加日志排序缺陷，补充跨持久化一致性测试；产品仍是未验收C1，无算法/图片/版本变化。

版本：Visible Candidate 1 / C1（实验，未验收）；产品版本不变；仅新增项目记录/同步机制与本地版本控制起点。

- `tools/project_sync.py`：任务日志按recorded_at再按task_id稳定排序，消除新任务在保存前后顺序不同；原因：最终delivery记录的task_id排序早于已有记录，暴露CHANGELOG不同步；此前两次check通过并未覆盖该情况；测试：临时文档项目回归：先渲染再持久化与持久化后重渲染三文档完全一致。
- `PROJECT_MASTER.md / PROJECT_STATUS.md / CHANGELOG.md / docs/records/`：以修复后的生成器重建三份最终核心记录，明确早先追加检查失败及本次更正；原因：保证对ChatGPT交付的状态一致且不掩盖失败；测试：本次record后运行check核验；历史任务日志保持原样。
- `docs/evidence/information-system/ordering-regression.json`：保存真实缺陷、修复及回归证据；原因：让记录自动化本身也可审计；测试：仅文档临时目录读写，不运行像塑或图像算法。

## 2026-11-05 · 2026-11-05-information-system-delivery

统一项目信息机制交付：三份核心记录、固定同步流程、本地Git与完整审计ZIP已建立并验证；保持C1未保存、未验收状态，不改算法和图片。

版本：Visible Candidate 1 / C1（实验，未验收）；产品版本不变；仅新增项目记录/同步机制与本地版本控制起点。

- `PROJECT_MASTER.md / PROJECT_STATUS.md / CHANGELOG.md / docs/records/`：完成最终同步，补记实际审计收据和信息工具验证结果；原因：本次任务完成时统一三个记录入口；测试：record/check通过；已有源码与媒体哈希不变。
- `docs/audits/1998-Summer-InfoSystem-20261105-001.json`：登记120项完整审计ZIP的路径、SHA-256和来源Git提交61d59a9；实际ZIP放在E盘导出目录；原因：供ChatGPT离线独立核对源码、参数、原输入与既有输出；测试：ZIP CRC和118个文件的SHA-256逐一通过；未重新编码图片。
- `.git / AGENTS.md / tools/project_sync.py / docs/SYNC_WORKFLOW.md`：本地分支codex/project-records建立记录基线和后续交付约定；原因：长期追踪与交接，保持原工程和历史版本；测试：无远程；两项拒绝/防覆盖检查通过；这不是产品升级。

## 2026-11-05 · 2026-11-05-information-system-verified

信息系统已建立并完成同步和保护检查；三份核心记录统一生成，本地Git初始化；当前C1未验收状态保留，未改变胶片算法或生成图片。

版本：Visible Candidate 1 / C1（实验，未验收）；产品版本不变；仅新增项目记录/同步机制与本地版本控制起点。

- `PROJECT_MASTER.md / PROJECT_STATUS.md / CHANGELOG.md`：建立长期设计、当前事实和可追溯变更记录，采用四种验证状态；原因：消除聊天与实际工程的信息差；测试：record/check成功，三份文档由同一任务记录生成；编译与画质验收明确分开。
- `AGENTS.md / docs/MASTER_BASE.md / docs/SYNC_WORKFLOW.md / docs/TASK_RECORD_TEMPLATE.json`：规定接手、证据、每任务同步及关键节点审计流程；原因：让后续AI使用同一记录入口并遵守用户/ChatGPT决策边界；测试：文件已创建，未改运行链路。
- `tools/project_sync.py / docs/records/ / docs/evidence/`：新增任务日志生成三份核心文档、证据哈希检查和只读审计ZIP导出；原因：统一交付口径，避免只发聊天结论；测试：实际同步检查通过，两项拒绝/防覆盖检查通过；工程源与18份既有媒体哈希不变。
- `.gitignore / .gitattributes / .git`：仅本地初始化codex/project-records，排除缓存与运行日志，禁止自动换行转换；原因：保留原字节及历史，建立可回溯起点；测试：本地分支已初始化且remote为空；初始快照提交在本次复核后创建。

## 2026-11-05 · 2026-11-05-information-system-setup

建立统一记录与本地同步工具；保留当前未完成C1状态，本次不修改胶片算法、不出新图、不升级产品版本。

版本：Visible Candidate 1 / C1（实验，未验收）；产品版本不变；仅新增项目记录/同步机制与本地版本控制起点。

- `PROJECT_MASTER.md / PROJECT_STATUS.md / CHANGELOG.md`：建立长期设计、当前事实和可追溯变更记录，采用四种验证状态；原因：消除聊天与实际工程的信息差；测试：初次生成后将运行同步一致性检查；不视为画质验收。
- `AGENTS.md / docs/MASTER_BASE.md / docs/SYNC_WORKFLOW.md / docs/TASK_RECORD_TEMPLATE.json`：规定接手、证据、每任务同步及关键节点审计流程；原因：让后续AI使用同一记录入口并遵守用户/ChatGPT决策边界；测试：文件已创建，未改运行链路。
- `tools/project_sync.py / docs/records/ / docs/evidence/`：新增任务日志生成三份核心文档、证据哈希检查和只读审计ZIP导出；原因：统一交付口径，避免只发聊天结论；测试：仅代码实现，待本轮信息工具端到端检查。
- `.gitignore / .gitattributes / .git`：仅本地初始化codex/project-records，排除缓存与运行日志，禁止自动换行转换；原因：保留原字节及历史，建立可回溯起点；测试：Git已初始化，remote为空；初始提交在检查完成后执行。

## 历史回填

### V0.1 / V0.1.1（历史回填）

用户曾表示V0.1.1局部优化验收通过；本轮未重新测试。

- V0.1.1主要改善夜景暗部和室内Bloom/Halation。原V011-Test保留，本轮55受检文件不变。
- 历史证据：E:/XiangsuProjects/1998-Summer-V011-20261104/Outputs/quality-report.md。具体历史变更以该目录原报告、源码diff及材料为准，不补造当时未测数据。

### V0.2 第一阶段（历史回填）

独立明暗/色彩工程候选已编译与预览；未取得用户对Portra匹配的验收。

- 改成像响应及一条调用；当时颗粒、Bloom、Halation未改。五场景原画/V011/V02录制和PNG在V02 Outputs。
- 亮度和颜色为工程假设，无同景Portra135标定；录制有损。用户随后指出V011/V02视觉变化微弱并要求独立审计。
- 历史审查包：E:/XiangsuExports/1998-Summer-V02-Audit-20261104105118.zip；包内已披露夜景宽度变化、未导出内置LUT本体和闲置材质缺明文。

### 任务A（已取消）

从V02另存TaskA-Test，随后用户取消完整任务A；没有完成五场景五阶段矩阵。

- 不能把TaskA计划写成实际测试结果。TaskA-Test只作历史副本，当前活动工程为Visible-Test。

### Visible Candidate 1 / C1（未验收）

2026-11-04实际改动与三场景采集已完成第一轮；第二轮收敛尚未实施，且场景未保存。

- Assets/Materials/1998胶片成像.omtl：低亮度分离强度1.40/尺度.05，.18中灰归一，幂1.10，三次肩部，RGB limit=1.04/1.02/.98；耦合矩阵与肤色权重调整为.65/.55。原因：提升可见层次，避免旧版近乎旁路。
- Assets/Materials/1998胶片颗粒.omtl：三次hash求和细颗粒+.28低频value noise，混合.72/.28；彩噪.055→.025，幅度.075→.095。原因：改善末端细纹理；目前人物颗粒偏抢眼。
- Assets/Scripts/FilmProbe.ts：色彩默认.8→1、颗粒默认.45→.6，未改Bloom/Halation控制逻辑。
- 历史精确编译：成像afa8fee3518b8f381bfaccd2d47a1fc5/attempt7，颗粒e3dba73567bec81bd308aa998f73f23d/attempt2均succeeded；FilmProbe编辑器编译succeeded。当前文件MD5一致，本轮未重编译。
- 人物/室内/夜景：旧版与C1均使用同一静态输入，freezeTime=true，reset后等待1400ms录1秒，取倒数第3帧；MP4/PNG及已有diff都在Visible Outputs。不是无损GPU读回。
- 实际观察为夜景层次增加、室内亮部收敛、人物颗粒偏强；这属于执行AI观察，用户尚未验收。计划降低人物颗粒并保持肤色层次，但未执行，不得写为C2。
- VisibleExport试验：文档中的alpha saveToFile在当前项目SDK类型中不可用；试验编译失败，未绑定，移除后原脚本检查恢复。未证明所有无损导出路线都不支持。
- 当前磁盘main.scene仍为色彩.8/颗粒.45/freezeTime=false；编辑器当前为1/.6/true，scene_dirty=true。Git记录磁盘文件，不能声称候选场景已完整落盘。

