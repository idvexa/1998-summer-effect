# 《1998年的夏天》项目核心记录

本段保存长期设计依据；核心记录由本段与最近任务事实共同生成。任何目标变更须有用户/ChatGPT 的明确决定，不从算法参数反推设计共识。

## 定位与视觉目标

正式视觉方向：**「千禧年暖暗油画胶片」**。目标是模拟2000年前后老式彩色胶卷冲印照片的温润质感，保留真实摄影成像。此标准由用户于2026-11-05明确确认，授权原文摘录见docs/evidence/state-unification-20261105/user-confirmations.json。

- 整体偏暗，但不阴沉。
- 暖光自然柔和，主要集中在真实受光区域。
- 色彩厚实、沉稳，具有类似油画的柔和层次。
- 阴影浓郁，但保留真实细节。
- 人物肤色自然，不泛黄、不假白。
- 具有自然、细腻的动态胶片颗粒。
- 高光柔和，避免大面积泛白。
- 保留真实摄影质感，不将照片转换为油画。
- 不添加日期、胶卷边框、水印等装饰。

原创图像处理、35mm彩色负片成像研究和真实纹理保留原则继续适用。“油画”描述色彩厚度及柔和层次，不授权绘画化、全局柔焦或丢失人脸细节。禁止用整体黄偏、统一降饱和、固定噪点或预设滤镜冒充胶片。

Kodak Portra 400研究保留为明暗、色彩、肤色与胶片成像的技术参考，**不再作为唯一视觉目标或唯一验收依据**。作品名称不表示复刻某年乳剂；冲印、扫描和后期造成的视觉变化要与乳剂特性区分。当前C1尚未按新标准验收；本轮只做渲染诊断和参考归档，未实施对应画质优化。

用户随后正式确认[四宫格视觉参考](visual-standards/millennium-warm-dark-AI-concept-reference.png)，归档目录为`docs/visual-standards/`，必须标注 **「AI 概念参考，非像塑实际渲染成果」**。确认的八项要求为：

1. 整体偏暗，具有温暖、柔软的氛围。
2. 光线自然，亮部柔和，暗部浓郁且保留细节。
3. 色彩厚实、沉稳，具有油画般层次，但不能变成真正的油画。
4. 人物肤色自然，避免泛黄和过度美颜。
5. 真实胶片的细腻颗粒与柔和光学质感。
6. 不依赖特定场景，普通环境也有统一摄影风格。
7. 不添加日期、边框、水印或装饰。
8. 保持真实摄影感，禁止AI重新生成画面冒充滤镜效果。

参考中的人物、房屋、街道、光源属于拍摄内容，不是滤镜生成元素；只研究色彩、明暗、颗粒和光学质感。概念图不是实际胶片型号证据或像塑验收成果，不可混入渲染证据。本轮归档原字节及SHA-256，不调整算法。优先完成当前诊断，停止等待ChatGPT检查；画质开发须另有明确任务。

真实胶片与扫描输出必须区分。Kodak密度/曝光曲线不是屏幕RGB曲线；当前没有同景数字输入与标准Portra135扫描配对。参数属于工程假设，禁止宣称还原百分比或未经标定的胶片匹配成功。

## 技术架构与模块

- 平台：像塑9.7.6（既存开发证据），官方MCP，AUSL全屏自定义材质与FilmProbe控制脚本。
- 成像pass：sourceAt → 近似sRGB解码 → Halation → 曝光 → 明暗/色彩及色域处理 → sRGB编码与钳位。
- 后续pass：像塑原生Bloom → 自定义动态颗粒（编码RGB末端叠加）。颜色域是代码假设，完整相机/ISP及原生Bloom内部处理域尚未标定。
- 模板Filter关闭，旧前景Image隐藏。模板Filter有内置高光LUT引用，但不参与启用的胶片链路；此前其缓存文件不存在、资产预览不支持。没有使用原创胶片LUT或现成胶片预设。
- 明暗/色彩/肤色：原创响应曲线、通道耦合、亮度色度重建及软肤色选择。肤色选择是颜色范围，不是已验证的肤色分割或人脸识别。
- Halation：原始输入高亮提取及5×5暖色邻域扩散；Bloom为引擎内置实现，不能冒充已导出其原创源码。
- 颗粒：时钟驱动的程序噪声及亮度调制。Candidate 1的具体噪声与曲线参数见当前事实，不把其名称视作物理染料云模型。
- 细节：现有输入已受ISP、磨皮、降噪或锐化影响，不能声称恢复原本不存在的信息。
- 当前可读AUSL源档为`Source/C1-AUSL/1998胶片成像.omtl.txt`和`1998胶片颗粒.omtl.txt`，均为另存前C1文本材质的原字节副本；控制脚本仍为`Assets/Scripts/FilmProbe.ts`。像塑另存时自动将Assets下两份活动omtl改为原生TTEH二进制封装；没有人工改写算法。封装后的独立源码等价性未反解证明，不能沿用原文本哈希宣称新文件精确编译已通过。2026-11-05诊断副本不复制Library冷打开，原生二进制材质实际输出及参数响应已验证；这与二进制反解或精确编译证书分别记录。`开发资料`为早期稿，不得覆盖C1。

## 协作与开发原则

用户和ChatGPT负责产品目标、视觉标准、验收要求、优先级；执行AI负责范围内技术实现、修改及测试。出现设计冲突、技术限制、重大架构调整时先报告。

独立测试版本开发、原工程及历史证据保留；未经授权不升级软件、不安装第三方插件、不发布。只在有证据时声明接口可用；编译通过不等于画质验收通过。电脑预览不能代替手机性能验收。

后续任务结束必须同步三份核心文件、代码差异、实际控制参数、模块关系、编译/运行记录、原始输入与结果、未解决问题及建议。执行流程见 docs/SYNC_WORKFLOW.md。源事实为官方MCP回读、实际文件和明确用户验收，聊天摘要只作线索。

## 文档权威位置

本轮唯一活动诊断工程/记录根：`E:/XiangsuProjects/1998-Summer-RenderDiag-20261105/RenderDiag-Test`，分支`codex/render-chain-diagnostic`。它从`d7bea3572ae5c1572de8b3f1736d5387dd842383`的C1-Saved-Test建立独立副本，没有复制Library。产品基线仍为只读保留的`E:/XiangsuProjects/1998-Summer-C1-State-20261105/C1-Saved-Test`，原C1及Visible-Test、V011/V02均不回写。

本轮只做现有算法实际渲染诊断、临时输入强化及参考归档，不构成新产品版本或新画质候选。详见`docs/RENDER_CHAIN_DIAGNOSTIC_REPORT.md`。各模块最终贡献已证明；逐级GPU纹理依赖、颜色域、手机性能与新标准画质仍未确认。后续任务按docs/SYNC_WORKFLOW.md同步，不自动合并main、不开发V0.3、不发布。


## 最新候选开发中断（2026-11-05）

当前权威工作根为`E:/XiangsuProjects/1998-Summer-ReleaseCandidate-20261105/Summer-Test`，分支`codex/warm-dark-release-candidate`。用户新授权三个阶段连续开发，覆盖此前诊断后停止限制；保留C1和9252fac诊断快照。当前因桌面Esc中止而保留中断状态，非最终交付。

当前最新源码在Assets/Materials文本omtl，Source/C1-AUSL仅为原C1存档。暗部/颜色/局部Halation/颗粒和Bloom已修改；最新toe精确编译但未重渲染。首轮五项包含额外日光，不含真正夕阳；候选动态和手机性能待完成。编辑器有未保存场景参数，必须读取PROJECT_STATUS及docs/evidence/release-candidate-20261105/README.md，不得将磁盘或首轮结果当最终状态。

## 当前实现快照

同步任务：2026-11-05-lut-optics-runtime-test · 2026-11-05（Asia/Singapore）

实现版本：LUT + 光学模块独立运行测试（不构成V0.3或最终画质版本）。活动测试工程E:/XiangsuProjects/1998-Summer-LUT-Optics-Test-20261105/LUT-Optics-Test，分支codex/lut-optics-test-run；像塑原生保存并关闭重开后is_saved=true、is_changed=false、scene_dirty=false。LUT、颗粒、Bloom启用，旧自定义成像与Halation关闭。

执行顺序：

- 三态共用同一张真实静态街景输入和同一预览取景；原图状态关闭Filter、Bloom和颗粒。
- 仅LUT：真实输入→原生Filter(暖暗LUT 100%，无额外色彩校正)→像塑预览。
- 完整：真实输入→原生Filter暖暗LUT→原生Bloom→自定义动态颗粒→像塑预览；旧自定义成像、Halation和RenderChainProbe关闭。
- 静态图取各自像塑原生MP4第15帧；动态完整预览为3.033秒/91帧/720x1280/30fps。

参数事实：

- 原生Filter保存值：enabled=true、lutEnabled=true、LUT=1998_summer_warmdark_512、intensity=1、externalIntensity=1、colorCorrEnabled=false。
- FilmProbe保存值：enabled/effectOn/grainOn/bloomOn=true，colorOn/halationOn=false；grainStrength=.20、grainSize=.90、bloomStrength=.10、freezeTime=false。
- 运行时颗粒：strength=.200000003、size=.899999976，Clock .825→1.389。
- 运行时Bloom：enabled=true、intensity=.11、threshold=.72、softKnee=.10、diffuse=2.2、clamp=3、fastMode=true。
- 成像材质MD5 deb3d1fa2200383b71eba748349acf4a；颗粒材质MD5 bfb2f3756ce7fb9f45e83deb56624b40；两者compile_state=succeeded，OTSC exit0。
