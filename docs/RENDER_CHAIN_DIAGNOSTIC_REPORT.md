# C1 实际渲染链路诊断 · 2026-11-05

## 结论与范围

**已实际验证：现有原生保存的 C1 材质能够在像塑中运行；明暗/颜色、颗粒、Bloom、Halation 均对最终画面有可测贡献。** 本轮固定室内实拍输入中，主要变化来自明暗/颜色，Bloom 和 Halation 的全画面平均贡献较小。临时强化组明显改变画面，未发现“算法完全没有作用”的证据。

这不是新画质验收，不证明已经达到暖暗油画胶片目标，也不解释历史 V0.1.1→V0.2 差异小的全部原因。**逐级 GPU 纹理依赖、端到端颜色域及手机性能仍未确认。** 本轮未修复或重新设计算法。

- 保护基线：`d7bea3572ae5c1572de8b3f1736d5387dd842383`，原 `E:/XiangsuProjects/1998-Summer-C1-State-20261105/C1-Saved-Test`。
- 唯一诊断工程/记录根：`E:/XiangsuProjects/1998-Summer-RenderDiag-20261105/RenderDiag-Test`。
- 独立分支：`codex/render-chain-diagnostic`；原 C1 的 200 个跟踪文件最终哈希不变。
- 备份：`E:/XiangsuBackups/1998-Summer-RenderDiag-20261105-001`。
- 新副本未复制 Library，从原生二进制材质冷打开；最初完整 C1 录制发生在添加诊断探针之前。

## 先看实际图片和视频

以下均为像塑 VESDK 实际录制，未用 AI 生成图片替代。单图 1080×1920；拼图只按原尺寸并排粘贴，没有缩放、裁剪、额外调色或重新编码视频。

- [三组原尺寸并排图 3240×1920](evidence/render-chain-diagnostic-20261105/renders/comparison_threeway_native.png)：左=完全旁路，中=正常 C1，右=临时强化诊断。
- 单图：[完全旁路](evidence/render-chain-diagnostic-20261105/renders/00_hard_bypass.png) / [正常 C1](evidence/render-chain-diagnostic-20261105/renders/01_full_native.png) / [临时强化](evidence/render-chain-diagnostic-20261105/renders/02_boost.png)。
- [模块对照 5400×1920](evidence/render-chain-diagnostic-20261105/renders/comparison_modules_native.png)：从左到右为完整、关颜色/明暗、关颗粒、关 Bloom、关 Halation。
- [动态颗粒原录制短片](evidence/render-chain-diagnostic-20261105/renders/09_dynamic_grain.mp4)，[冻结对照](evidence/render-chain-diagnostic-20261105/renders/08_frozen_control.mp4)，[动态但关颗粒](evidence/render-chain-diagnostic-20261105/renders/10_dynamic_no_grain.mp4)。
- 全部录制、PNG、机器指标及来源见[证据导航](evidence/render-chain-diagnostic-20261105/README.md)。

**导出限制：** MCP screenshot 仅返回约320×569的内嵌JPEG，所传落盘路径未生效。因此使用原生 MP4 的第25帧（从0计数）无缩放解码为PNG。PNG保留输出分辨率，但上游视频有损，不能称为无损GPU读回。MP4原件一并保留，未再压缩。

## 输入与可复核测量

使用[同一固定实拍室内帧](evidence/shared/inputs/interior.png)，1080×1920，来自既有官方 `sofa1.mp4` 第30帧，SHA-256 `7869c741f9356cc987c4624d9973b0320134b6e209867298072d9d6296b0d5a0`。通过官方本地媒体预览输入；没有添加全屏图片对象覆盖相机。用户四宫格只作为概念参考归档，没有作为输入或成果。

这证明的是摄像头图像处理通路对固定真实摄影输入的响应；本轮未测试实时物理摄像头或运动场景。静态组每轮重置，稳定约1400ms后原生录制2秒，颗粒时钟为0；动态组录制3秒。文件元数据、逐文件哈希和确切帧号见 `image-metrics-and-manifest.json`。

采用8位RGB全图平均绝对差（MAE，单位DN），衡量编码输出变化，不是胶片还原分数。模块关闭测试比较其余模块保持开启的完整链路，包含非线性交互和编码差，不能相加。

| 实际输出对比 | RGB MAE / DN | 结论 |
| --- | ---: | --- |
| 重复完全旁路 vs 完全旁路 | 0.00000 | 此固定帧静态旁路可重复 |
| 正常原生C1 vs 完全旁路 | 7.38764 | 原生C1确实改变最终画面 |
| 加只读探针 vs 探针前正常C1 | 0.00000 | 只读探针未改变此帧 |
| 临时强化 vs 正常C1 | 16.89567 | 现有明暗/色彩输入有明确响应 |
| 临时强化 vs 完全旁路 | 20.51905 | 三组有明确、可测差异 |
| 关明暗/颜色 vs 完整 | 7.27381 | 本素材主要变化来源 |
| 关颗粒 vs 完整 | 1.35794 | 颗粒参与末端输出 |
| 关Bloom vs 完整 | 0.68175 | Bloom参与输出，平均贡献较小 |
| 关Halation vs 完整 | 0.45539 | Halation参与输出，平均贡献较小 |
| 总开关关闭 vs 完全旁路 | 0.00000 | 此帧逻辑旁路与硬旁路一致 |

视觉观察：正常C1的暗处较原画抬起、颜色有所收敛，颗粒可见；强化组更暗且颜色变化更强。强化组仅为诊断压力输入，**不是候选画质、更不是用户目标的达成示例**。全图MAE不能单独判断局部光晕质量、肤色、细节或整体美感。

## 实际参数与诊断改动

原 `FilmProbe.ts`、两份活动原生omtl及 `Source/C1-AUSL` 可读源档均未改动。仅添加 `Assets/Scripts/RenderChainProbe.ts`，通过官方MCP注册、绑定；它以getFloat/API getter记录运行值，强化时临时输入既有uniform，不改公式。MCP add_script返回compile_state=succeeded；独立OTSC检查exit_code=0（745ms）。没有把脚本编译成功写成精确Shader编译或画质通过。

| 项目 | 正常C1运行值 | 临时强化/消融 |
| --- | --- | --- |
| 总强度/五个开关 | strength=1；全部开启 | 硬旁路禁用3个PostProcess；逻辑旁路effectOn=false |
| 色彩与曝光 | `_ColorStrength=1`；`_Exposure=.05`档 | 强化=3 / -.65档；关颜色=0 / 0 |
| Halation | `_Halo=.35`，`_Radius=1` | 关闭时_Halo=0 |
| 颗粒 | `_Strength=.6`，`_Size=1` | 关闭时_Strength=0 |
| 颗粒时钟 | 静态freezeTime=true，_Clock=0 | 动态freezeTime=false，实际时钟递增 |
| 原生Bloom | enabled=true，intensity=.242，threshold=.88 | 关闭时enabled=false，intensity=0 |
| 原生Bloom其余 | softKnee=.15，diffuse=2.5，clamp=3，fastMode=true | 运行API读回；不是GPU内存读回 |
| 其他 | diagnosticMode=0，profile=false，glowScale=1 | 未启用内置测试色条 |

FilmProbe的colorStrength控制夹在[0,1]，直接把该控件设为3不会传入3。独立探针在强化组临时写入_ColorStrength=3、_Exposure=-.65，运行getter记录为3及-.649999976。强化同时改变两参数，不能分离各自贡献。名义Range以外的3只是压力测试，不是建议默认值。

**保存时已恢复：** 全部模块开启、正常上述参数、freezeTime=true；探针boost=false、report=false。编辑器回读is_saved=true、is_changed=false、scene_dirty=false。颗粒冻结是原C1静态基线；本轮动态能力另有实际解除冻结的视频证明。

## 材质、顺序、输入输出

- 成像PostProcess绑定原生活动`1998胶片成像.omtl`，颗粒PostProcess绑定`1998胶片颗粒.omtl`；控制器和探针引用相同材质资源、相同Bloom宿主。
- 配置渲染顺序：成像10001 → 原生Bloom10002 → 颗粒10003；3个PostEffect组启用，共同目标为FollowScreen的`SceneOutputRT`（最终渲染纹理）。模板Filter组件关闭、旧前景隐藏。
- 成像可读源码顺序：`_MainTex`采样 → 近似sRGB解码 → 高亮提取/暖色Halation → 曝光 → C1明暗/色彩/色域 → sRGB编码及[0,1]钳位。颗粒源码采样`_MainTex`后在编码RGB末端叠加，最后钳位。
- 序列化EffectNode均记录`share://input.texture`及同一最终输出标识。它证明配置引用和排序，**不能单独证明GPU逐级采样的实际中间纹理**。各模块消融证明最终贡献；尚未抓取pass间纹理，不能据此完全排除错误的中间依赖或颜色域。
- `Material.getTexture("_MainTex")`的存储属性映射读回null，两个材质均如此。这不等于缺少输入：渲染器每次绘制自动绑定未由该getter暴露。正常实际图像和参数响应证明存在有效图像输入；自动绑定的精确纹理身份仍未直接读回。
- Bloom静态编辑器属性clamp=65513与脚本请求3的历史差异，现已通过**运行SDK getter=3**部分澄清；其GPU实际限幅、输入是否按编码/线性处理及内部转换仍未直接验证。不能把SDK读值写成GPU域验证通过。

原生二进制材质没有人工改写；冷打开后的正常输出、消融和强化响应证明其当前能运行。未独立反解二进制证明与存档文本数学等价，也未新增精确文件哈希对应的Shader编译证书；这两项与实际可运行结论区分。

## 连续帧与动态颗粒

运行时钟实测按时间顺序为1.345、1.962、2.583、3.188、3.750、4.315秒。视频解码后跳过前10帧，比较连续帧；冻结及颗粒关闭控制保留相同实拍固定输入。

| 原生短片 | 总帧/不同解码帧 | 平均相邻帧MAE / DN | 时间标准差RMS / DN |
| --- | --- | ---: | ---: |
| 冻结完整处理 | 91 / 56 | .064253 | .811758 |
| 动态颗粒开启 | 92 / 92 | .392462 | 1.673108 |
| 动态但关闭颗粒 | 91 / 85 | .051215 | .730805 |

动态组较两控制有更明显的时域变化，结合实际递增时钟支持动态颗粒已作用。控制组仍有压缩/采集波动，不能把全部帧差都归因颗粒。30fps只是视频流元数据，不是测出的GPU渲染帧率。CPU/GPU耗时、内存/显存及手机实时性能均尚未测试。

## 复核和重现

1. 只打开独立RenderDiag-Test；核对路径。若缺本机预览路径，通过官方本地媒体导入仓库的`docs/evidence/shared/inputs/interior.png`，核对尺寸和哈希，不用概念参考替代。
2. 正常参数见本报告。FilmProbe绑定成像/颗粒材质和Bloom宿主，RenderChainProbe绑定同一资源。正常时boost=false；静态freezeTime=true。每组重置预览，稳定1400ms再录制2秒。
3. 关闭三处PostProcess得硬旁路；恢复后录正常完整。逐个关闭FilmProbe对应模块得消融。boost=true仅用于强化；使用前开启report记录实际getter。**结束强化须boost=false后重置预览**，让原控制器重传正常uniform，不能只依赖一次关boost。
4. 动态测试先解除freezeTime并重置，稳定后录3秒；另录冻结及关颗粒控制。保存前恢复正常C1静态基线和关闭探针日志。
5. `python -X utf8 tools/analyze_render_chain.py`复算已有原视频、校验第25帧PNG、输出静态/时域指标；不重新渲染，不改图片内容。需已有OpenCV、NumPy、Pillow；不自动安装。
6. `python -X utf8 tools/project_sync.py check`与`python -X utf8 tools/repo_guard.py`检查记录一致性及有限上传规则。逐个证据的参数、返回值和日志保留在机器文件中。

## 尚未确认与停止点

- 中间GPU纹理的确切身份、各pass实际输入输出颜色域、Bloom内部GPU计算；需后续单独诊断授权，不在本轮大修。
- 真实物理摄像头与手机动态场景、真实GPU帧率/资源、肤色与五场景画质回归；本轮仅一张实拍室内固定帧的链路诊断。
- 既存夜景尺寸映射问题未重测；不得用本次1080×1920一致推断夜景同样逐像素一致。
- 新标准画质尚未验收，人物颗粒偏强等历史观感问题未修复；不把“模块生效”当成“效果已像真实胶片”。

停止等待ChatGPT检查此独立分支。保留C1及所有历史版本；不开发V0.3、不自动合并main、不发布。
