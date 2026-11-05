# 《1998年的夏天》

像塑实时彩色负片实验特效。正式视觉方向为 **「千禧年暖暗油画胶片」**，模拟2000年前后老式彩色胶卷冲印照片的温润质感，保留摄影细节。Portra 400保留为技术参考，不再是唯一目标。当前实现仍为 **C1，已统一保存状态、未按新视觉标准验收**；本次没有画质优化或V0.3开发。

先读[当前状态](PROJECT_STATUS.md)，再读[设计与架构](PROJECT_MASTER.md)、[变更历史](CHANGELOG.md)和[交付同步流程](docs/SYNC_WORKFLOW.md)。请以同一个commit查看全部资料。

## 源码与实际参数

- 当前可读原创成像、Halation与颗粒源码：[Source/C1-AUSL](Source/C1-AUSL/)。像塑另存将Assets中的对应omtl自动打包成原生二进制；可读源档与另存前C1文本原字节一致，本轮未改算法。
- 控制脚本：`Assets/Scripts/FilmProbe.ts`。Bloom使用像塑内置实现，未宣称导出其内部源码。
- 保存的场景：`Assets/main.scene`。最新任务的pipeline/parameters在PROJECT_MASTER及`docs/records/current.json`。
- V0.1.1/V0.2源文件的只读证据副本：[历史源码](docs/evidence/shared/baselines/)。它们不构成可直接重新打开的完整历史工程。

当前唯一活动工程/记录根：`E:/XiangsuProjects/1998-Summer-C1-State-20261105/C1-Saved-Test`，分支`codex/c1-state-unification`。旧Visible-Test及其Git历史冻结保留。新副本已实际关闭并重新打开验证，色彩1、颗粒.6、freezeTime=true与落盘一致；最后保存标志干净。freezeTime=true是保留的静态对照状态，动态颗粒当前冻结。

重启曾再次触发dirty标志，但完整公开参数无差异；新副本再次保存后scene_dirty=false，其根因尚未确认。详细差异、双版本备份、源码格式变化及验证限制见[状态统一报告](docs/STATE_UNIFICATION_REPORT.md)。这不等于画质、精确Shader编译或手机性能通过。

## 原素材与测试证据

[证据导航](docs/evidence/shared/README.md)提供五场景原输入、V011/V02旁路与完整效果、三场景C1对照和采集元数据。[manifest](docs/evidence/shared/manifest.json)记录每项SHA-256、尺寸、字节数与来源；文件均由现有证据逐字节复制，本轮不生成新图片。

PNG由已有有损预览MP4解码，不能称为无损GPU读回。夜景原JPEG2304×3636，编辑器媒体转换曾记录1298×2048，预览输出1152×2048；不保证输入到输出的逐像素映射。无Portra同景标定，无手机性能验证。

## 本地检查与同步

```powershell
python -X utf8 tools/project_sync.py check
python -X utf8 tools/repo_guard.py
git config core.hooksPath .githooks
```

本地检查需Python 3.11及Pillow；不自动安装依赖。先更新任务记录和证据，再提交与普通推送；禁止强推、上传凭据或未经授权公开仓库。没有后台同步服务。ChatGPT私仓读取由ChatGPT独立验证。
