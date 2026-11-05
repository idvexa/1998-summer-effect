# LUT、动态颗粒与 Bloom 实际运行测试

日期：2026-11-05  
测试分支起点：`chatgpt/lut-optics-test` / `f38ddbc0ca519d6df3cdb32a74346d212cbf3ee3`  
独立工程：`E:/XiangsuProjects/1998-Summer-LUT-Optics-Test-20261105/LUT-Optics-Test`

## 结论

- **LUT 已实际运行。** 原图与仅 LUT 帧的 RGB MAD 为 17.355，99.14% 像素的通道差超过 2 级；变化清晰且可测。
- **动态颗粒已实际运行。** 保存、关闭并重开工程后，运行时颗粒时钟从 0.825 增至 1.389。完整效果连续帧亮度 MAD 为 0.1241，高于仅 LUT 的 0.0452；颗粒隔离测试为 0.0859。
- **Bloom 已实际运行。** Bloom 隔离画面相对仅 LUT 的 RGB MAD 为 2.321，50.27% 像素的通道差超过 2 级；运行时 getter 同时回读到启用状态和实际参数。
- **原生保存后的材质可运行。** 工程经像塑原生保存、关闭、最近项目重开后，两个材质编译状态仍为 `succeeded`，OTSC 退出码为 0，并再次取得上述运行时参数和动态时钟。
- 本轮没有重写 Shader、没有调整审美算法，也没有增加功能；只执行现有配置的兼容与运行测试。

## 三态同源对照

三张 PNG 均取自同一张真实静态街景输入、各自像塑原生录制的第 15 帧；输出为 720×1280，未缩放、未裁剪、未离线套 LUT。

1. `docs/evidence/lut-optics-test-20261105/renders/00-original-frame15.png`
2. `docs/evidence/lut-optics-test-20261105/renders/01-lut-only-frame15.png`
3. `docs/evidence/lut-optics-test-20261105/renders/02-lut-grain-bloom-frame15.png`
4. 三联图：`docs/evidence/lut-optics-test-20261105/renders/comparison-original-lut-full.png`

动态预览：`docs/evidence/lut-optics-test-20261105/video/02-lut-grain-bloom-3s.mp4`，720×1280、30 fps、91 帧、3.033 秒。

输入为真实街景照片 `shinkoiwa-original.jpg`，测试时 SHA-256 为 `6d618f94999b42de72aa90ad693ca9601598ee6e849da912302c0e7231dcf098`，未使用 AI 生成图。

## 保存后的实际配置

执行顺序：真实照片 → 原生 Filter 暖暗 LUT → 原生 Bloom → 自定义动态颗粒 → 像塑预览。

- 原生 Filter：启用；LUT `1998_summer_warmdark_512`；`intensity=1`、`externalIntensity=1`；额外色彩校正关闭。
- 旧自定义成像 PostProcess：关闭，防止与 LUT 重复调色。
- FilmProbe：启用；`colorOn=false`、`grainOn=true`、`bloomOn=true`、`halationOn=false`；`grainStrength=0.20`、`grainSize=0.90`、`bloomStrength=0.10`、`freezeTime=false`。
- 运行时 Bloom：`enabled=true`、`intensity=0.11`、`threshold=0.72`、`softKnee=0.10`、`diffuse=2.2`、`clamp=3`、`fastMode=true`。
- RenderChainProbe：最终关闭，仅在隔离诊断时临时启用。

完整数据见 `docs/evidence/lut-optics-test-20261105/metrics.json`。

## 限制与未验证项

- PNG 是像塑原生有损 MP4 的无损解码帧，不是无损 GPU 截图。
- 本轮按用户当前指令使用一张真实照片；没有执行人物、室内等多场景画质验收。
- 未连接手机；手机端性能、资源消耗和显示一致性均未测试。
- 模块生效不等于最终「千禧年暖暗油画胶片」画质已获用户验收。
