# 《1998年的夏天》

像塑实时35mm彩色负片实验特效。当前为 **Visible Candidate 1 / C1，未验收**。本仓库为私有开发与审查资料库，未发布特效。

先读[当前状态](PROJECT_STATUS.md)，再读[设计与架构](PROJECT_MASTER.md)、[变更历史](CHANGELOG.md)和[交付同步流程](docs/SYNC_WORKFLOW.md)。请以同一个commit查看全部资料。

## 源码与实际参数

- 当前原创成像、Halation与颗粒：`Assets/Materials/1998胶片成像.omtl`、`Assets/Materials/1998胶片颗粒.omtl`。
- 控制脚本：`Assets/Scripts/FilmProbe.ts`。Bloom使用像塑内置实现，未宣称导出其内部源码。
- 保存的场景：`Assets/main.scene`。最新任务的pipeline/parameters在PROJECT_MASTER及`docs/records/current.json`。
- V0.1.1/V0.2源文件的只读证据副本：[历史源码](docs/evidence/shared/baselines/)。它们不构成可直接重新打开的完整历史工程。

**重要限制：** 最后完整编辑器回读显示C1控制值为色彩1/颗粒.6/时钟冻结，磁盘场景保存的是.8/.45/未冻结。同步任务不会擅自保存场景，当前Git快照不能保证重开后直接复现那次C1画面。编译、运行、画质验收和真机性能分开记录。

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
