# C1状态统一与视觉标准登记

日期：2026-11-05。基线：53d14da06830740607bf7e8cfc1013db203249d0。未开发V0.3、未调画质、未发布。

## 活动工程与备份

- 新的唯一活动工程/记录根：`E:/XiangsuProjects/1998-Summer-C1-State-20261105/C1-Saved-Test`。原生另存继承Git历史，本轮分支`codex/c1-state-unification`。
- 旧`E:/XiangsuProjects/1998-Summer-Visible-20261104/Visible-Test`冻结保留，196个原有非Git/非MCP文件最终哈希一致，原Git与历史版本未覆盖。
- 磁盘原状态备份：`E:/XiangsuBackups/1998-Summer-State-20261105-0142/Disk-Before`。
- 原编辑器状态的完整原生保存备份：同目录`Memory-Saved`；另有`Memory-Readback`完整场景、材质、输入和保存标志回读，及`git-before.bundle`。不是仅备份一张截图。

原生另存曾自动清理旧目录两个已忽略的过期临时标记；本次已从备份逐字节恢复，最终原文件核对全部通过。详情见`source-and-original-preservation.json`。

## 确认的差异与C1归属

| 项目 | 旧磁盘 | 另存前内存 | 新副本重开后 | 解释 |
|---|---:|---:|---:|---|
| colorStrength | .8 | 1 | 1 | 最新C1控制值，也与现有FilmProbe默认一致 |
| grainStrength | .45 | .6 | .6 | 最新C1控制值，也与现有FilmProbe默认一致 |
| freezeTime | false | true | true | 静态对照采集状态；非新的颗粒算法或默认动态模式 |
| 预览输入 | 官方女性人像 | 固定夜景 | 同一固定夜景 | 现有对照输入，保留，不换图 |

整个多文档YAML场景结构比较只有上述3个FilmProbe值变化。其余场景组件与开关无语义差异；完整原始内存与重开后的7对象场景数据逐项一致，两份材质全部公开属性一致。

其他由编辑器落盘的最终文件差异已全部列在`docs/evidence/state-unification-20261105/all-save-differences.json`：两份omtl的原生二进制封装、材质extra的类型/skin引用元数据、未显示的旧前景纹理的原生资源封装、Graph面板纵向视图位置，以及effect.dyehpj的时长/时间/预览ID与LastVideoInput。另存与重启后再次保存各阶段的extra差异不同，最终清单以all-save-differences.json为准；旧阶段diff作为历史证据保留。它们不代表本次人工算法变更。

## 当前编辑态参数与链路

四模块全部开启，总开关开；strength=1，colorStrength=1，exposure=.05档，grainStrength=.6，grainSize=1，bloomStrength=.22，halationStrength=.35，glowScale=1，diagnosticMode=0，freezeTime=true，profile=false。

成像材质：_ColorStrength=1、_Exposure=.05、_Halo=.35、_Radius=1、_Diagnostic=0。颗粒材质：_Strength=.6、_Size=1、_Clock=0。以上是官方MCP公开的编辑态属性，不是GPU getter。

模板Filter关闭，旧前景隐藏；原输入 → 近似sRGB解码 → Halation → 曝光 → C1明暗/颜色及色域压缩 → sRGB编码/钳位 → 原生Bloom → 自定义颗粒 → 输出。freezeTime=true使本保存基线的颗粒时钟冻结；本轮不擅自解除冻结。

Bloom公开值：intensity=.242、threshold=.88、softKnee=.15、diffuse=2.5、fastMode=true、clamp=65513、白色。脚本仍请求clamp=3；差异未修复，实际GPU域和值未确认。其他C1曲线、颗粒及Halation常数不变，详见PROJECT_MASTER参数快照及可读源档。

## 持久化验证与限制

已实际通过原生另存，随后关闭编辑器，管理器实例数归零，再从主页打开新副本；实例generation从72272-1793769966020变为119604-1793814601629，排除仅聚焦既有窗口。

重新打开后，完整公开场景、材质参数、绑定和预览输入一致；当时scene_dirty再次为true，但没有公开属性差异。随后只在新副本执行save_project，场景、两份原生材质、脚本和Graph与首次保存仍逐字节相同，最终is_saved=true、is_changed=false、scene_dirty=false。

重启后dirty标志再次出现的根因尚未确认，不能宣称已解决编辑器内部所有dirty来源。FilmProbe启动时会写材质/Bloom、每帧会写冻结时钟，这是代码事实，是否造成该标志只是待验证假设。本轮没有更改脚本来消除标志。

另存将两份文本omtl自动封装为TTEH二进制。原始可读C1源档逐字节保存在`Source/C1-AUSL/`，哈希与基线文本相同；FilmProbe.ts原字节不变。未反解封装文件，未重新取得精确Shader编译证明，没有本轮逐像素画面回归；不把保存、参数一致或重开成功当画质验收。

## 新视觉标准

用户正式确定「千禧年暖暗油画胶片」，细则已进入docs/MASTER_BASE.md和PROJECT_MASTER.md。Portra 400保留为技术参考，不再是唯一视觉目标。“油画”描述色彩厚度与柔和层次，最终仍是摄影照片。标准已确认；现有C1是否达到该标准尚未验证，本轮没有对应图像优化或新渲染。

用户已报告ChatGPT成功读取私仓的文档、源码与渲染证据，记录为用户提供的外部验收；本轮未独立重测连接器。后续停止，等待ChatGPT核查此分支的保存状态、差异、源档和视觉标准。
