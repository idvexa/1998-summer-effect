# 实际渲染证据导航

本目录为2026-11-05独立C1渲染链路诊断，入口报告：`docs/RENDER_CHAIN_DIAGNOSTIC_REPORT.md`。所有renders中的画面来自像塑实际VESDK录制，没有AI生成输出。

## 媒体

每个编号同时保留原生MP4及其第25帧（0起算）1080×1920 PNG：

| 文件前缀 | 条件 |
| --- | --- |
| 00_hard_bypass | 三处PostProcess全部禁用 |
| 00_hard_bypass_repeat | 重复旁路控制 |
| 01_full_native | 冷打开原生C1，添加探针之前 |
| 01_full_probe_readonly | 添加只读诊断探针，正常C1 |
| 02_boost | 临时_ColorStrength=3、_Exposure=-.65；其余正常 |
| 03_no_color | 关闭colorOn（明暗/颜色/曝光一起关闭） |
| 04_no_grain | 关闭grainOn |
| 05_no_bloom | 关闭bloomOn |
| 06_no_halation | 关闭halationOn |
| 07_master_off | effectOn=false，PostProcess仍挂载 |
| 08_frozen_control | 完整处理，冻结颗粒 |
| 09_dynamic_grain | 完整处理，解除颗粒冻结 |
| 10_dynamic_no_grain | 解除冻结但关闭颗粒 |

前三组主对照见`renders/comparison_threeway_native.png`（左旁路、中正常、右强化，3240×1920）；模块对照见`comparison_modules_native.png`（完整/关颜色/关颗粒/关Bloom/关Halation，5400×1920）。拼接没有缩放。动态短片为最后三组，其余静态组冻结颗粒0。

**限制：PNG由有损MP4解码，保留原输出像素尺寸，但不是无损GPU读回。** 未裁剪、缩放、额外调色或二次编码视频。流帧率不是性能测量。

## 参数、绑定与完整性

- `input.json`：真实输入来源/哈希，文件在`../shared/inputs/interior.png`。
- `baseline.json`：d7bea357基线、原C1 200项跟踪文件清单、备份、未复制Library。
- `tool-and-runtime-evidence.json`：真实编辑/录制工具结果、探针脚本编译结果、截图接口限制、独立OTSC观察记录。
- `runtime-values-by-case.json`及`all-runtime-probe-logs.json`：按组整理和完整运行getter日志。
- `image-metrics-and-manifest.json`：每个MP4/PNG哈希、尺寸、帧号、静态MAE。
- `temporal-metrics.json`：三组短片连续帧指标与完整相邻差序列。
- `final-scene.json`、`final-*-material.json`、`final-output-rt.json`、`native-render-order.json`：绑定、静态参数、目标与序列化排序。不是GPU捕获。
- `final-saved-status.json`：正常参数恢复后的保存状态。
- `final-source-preservation.json`：原C1 200文件不变及活动材质/源码哈希。诊断探针是唯一新增运行脚本，不改变原Shader/FilmProbe。

核心事实与未验证项由三份项目记录同步；远端验证收据在任务推送后追加。四宫格概念参考单列在`docs/visual-standards/`，不是本次测试素材。
