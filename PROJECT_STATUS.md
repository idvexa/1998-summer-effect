# 《1998年的夏天》项目状态

同步任务：2026-11-05-c1-unification-delivery · 2026-11-05（Asia/Singapore）

当前版本：Visible Candidate 1 / C1（状态已保存统一，仍未画质验收）

当前状态：唯一活动根为E:/XiangsuProjects/1998-Summer-C1-State-20261105/C1-Saved-Test，分支codex/c1-state-unification。C1参数1/.6/true已落盘且实际重启读回；最终is_saved=true、is_changed=false、scene_dirty=false。重启曾再触发dirty但全部公开属性无差异，根因未确认。原Visible-Test冻结保留。

本次范围：仅完成本次已授权整理的远端验证与交付记录；不再操作场景、不改算法、不开发V0.3、不发布。

## 已实际验证

- [独立副本持久化与实际重启] C1原生另存到新路径，关闭后实例数0，再打开取得新generation；公开场景7对象全部数据、两材质公开属性及输入与保存前内存一致。；证据：docs/evidence/state-unification-20261105/reopened-identity.json, docs/evidence/state-unification-20261105/persistence-comparison.json, docs/evidence/state-unification-20261105/reopened-scene.json, docs/evidence/state-unification-20261105/reopened-preview.json
- [最终保存标志与重复保存内容] 重启dirty再次出现时无公开参数差异；仅保存新副本后is_saved=true、is_changed=false、scene_dirty=false。所列5个场景/材质/脚本/Graph文件与首次原生保存逐字节相同；effect跟踪时间单列。；证据：docs/evidence/state-unification-20261105/final-saved-status.json, docs/evidence/state-unification-20261105/second-save-comparison.json
- [双备份与原工程保护] 原磁盘完整文件副本、C1内存的完整原生保存副本和结构化回读分别保留，Git bundle已验证；旧工程196文件最终哈希一致，2个被原生另存清理的忽略临时标记已恢复。；证据：docs/evidence/state-unification-20261105/backup-manifest.json, docs/evidence/state-unification-20261105/memory-saved-manifest.json, docs/evidence/state-unification-20261105/source-and-original-preservation.json
- [可读源档与控制脚本完整性] 两份可读C1源档与基线文本字节相同，FilmProbe.ts原字节不变；活动omtl的二进制字节变化由编辑器原生保存产生，未人工改写算法。；证据：docs/evidence/state-unification-20261105/source-and-original-preservation.json, docs/evidence/state-unification-20261105/all-save-differences.json
- [视觉标准确认（用户要求）] 用户正式确认千禧年暖暗油画胶片及九项细则，Portra 400调整为技术参考；只确认设计要求，不宣称C1已达到该要求。；证据：docs/evidence/state-unification-20261105/user-confirmations.json
- [ChatGPT读取验收（用户提供）] 用户明确报告ChatGPT已读取私仓文档、Shader、脚本和渲染证据；接受外部验收结果，执行AI本轮未独立重测该连接器。；证据：docs/evidence/state-unification-20261105/user-confirmations.json
- [GitHub远端同步与可移植性] 状态/标准源提交37e2e722已普通推送codex/c1-state-unification，195跟踪文件与远端新克隆逐项SHA-256一致，克隆中三核心文档check及46项证据检查通过；本条后续只追加交付记录。；证据：docs/evidence/state-unification-20261105/remote-roundtrip.json
- [交付时的原版本与保存状态] 用户继续后再次读取，新活动C1路径不变且is_saved=true、is_changed=false、scene_dirty=false；旧工程196文件最终复核仍不变。；证据：docs/evidence/state-unification-20261105/delivery-live-status.json, docs/evidence/state-unification-20261105/original-final-hashes.json
- [完整审计导出] C1状态审计ZIP已生成，201项约52MB，CRC/逐文件SHA-256通过，ZIP留E盘，收据入库；其manifest记录基线commit及当时工作区diff，不把该基线SHA冒充最终交付SHA。；证据：docs/audits/1998-Summer-C1-State-Unification-20261105-001.json

## 仅代码实现

- 无新增记录。

## 尚未验证

- [新标准画质与本轮编译/性能] 没有对应新标准的算法优化、重新渲染、逐像素回归、新的精确Shader编译结果或真机测试；二进制封装未独立反解验证源码等价。

## 存在问题

- [启动dirty标志与冻结颗粒] 重启曾再次触发dirty，公开属性无差异；根因尚未确认。当前保存freezeTime=true用于静态对照，不是动态颗粒播放状态。；证据：docs/evidence/state-unification-20261105/reopened-status.json, docs/evidence/state-unification-20261105/persistence-comparison.json
- [既存成像与证据限制] C1人物颗粒偏强尚未验收；Bloom脚本clamp3与公开值65513、端到端颜色域、夜景尺寸映射和有损采集限制仍保留。；证据：docs/evidence/shared/c1/capture-observations.json, docs/evidence/state-unification-20261105/reopened-scene.json

## 未解决问题

- C1尚未按千禧年暖暗油画胶片标准画质验收；本轮无算法优化或V0.3。
- 重启dirty标志根因未知，最后保存标志干净；不能保证以后启动不再标记修改。
- freezeTime=true为保留的静态对照状态；后续动态验收应在授权副本中明确解除并记录。
- 原生omtl自动封装后不可直接文本审查；Source/C1-AUSL保留原C1文本，未独立反解证明封装源码等价。
- Bloom实际GPUclamp、颜色域、手机性能、Portra同景标定及既存夜景尺寸/有损录制限制仍未验证。
- 保存的预览引用本机QA路径/媒体缓存，换机器需选择同一仓库内原输入文件；未擅自更换当前输入。

## 下一步与优先级

- P0：停止，等待ChatGPT按codex/c1-state-unification最终commit核查PROJECT_MASTER、PROJECT_STATUS、状态报告、参数差异和Source/C1-AUSL。
- 本轮不自动合并main、不开发V0.3、不优化算法、不发布。后续任务由用户/ChatGPT明确分派。

## 同步与审计

本地任务日志：`docs/records/tasks/`。原始事实及媒体索引见本条任务的evidence和audit_sources。审计索引：`docs/audits/`。Git保存磁盘文件，不代表像塑未保存场景已落盘。
