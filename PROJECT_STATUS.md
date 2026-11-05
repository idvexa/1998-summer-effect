# 《1998年的夏天》项目状态

同步任务：2026-11-05-lut-optics-runtime-test · 2026-11-05（Asia/Singapore）

当前版本：LUT + 光学模块独立运行测试（不构成V0.3或最终画质版本）

当前状态：活动测试工程E:/XiangsuProjects/1998-Summer-LUT-Optics-Test-20261105/LUT-Optics-Test，分支codex/lut-optics-test-run；像塑原生保存并关闭重开后is_saved=true、is_changed=false、scene_dirty=false。LUT、颗粒、Bloom启用，旧自定义成像与Halation关闭。

本次范围：仅验证提交f38ddbc0的LUT+颗粒+Bloom配置，保存独立副本并同步证据；不重新设计胶片算法、不增加功能、不覆盖原工程、不发布。

## 已实际验证

- [LUT实际渲染] 同一真实街景输入中，原图与仅LUT存在清晰且可测差异；没有使用AI图片或离线LUT脚本代替像塑输出。；证据：docs/evidence/lut-optics-test-20261105/renders/00-original-frame15.png, docs/evidence/lut-optics-test-20261105/renders/01-lut-only-frame15.png, docs/evidence/lut-optics-test-20261105/metrics.json
- [动态颗粒实际运行] freezeTime=false；保存关闭重开后颗粒时钟递增，3秒完整预览和颗粒隔离录制的连续帧变化高于仅LUT控制。；证据：docs/evidence/lut-optics-test-20261105/video/02-lut-grain-bloom-3s.mp4, docs/evidence/lut-optics-test-20261105/analysis/grain-only.mp4, docs/evidence/lut-optics-test-20261105/metrics.json
- [Bloom实际运行] 运行时Bloom getter回读启用和实际参数；Bloom隔离画面相对仅LUT存在非零可测差异。；证据：docs/evidence/lut-optics-test-20261105/analysis/bloom-only-frame15.png, docs/evidence/lut-optics-test-20261105/analysis/bloom-only.mp4, docs/evidence/lut-optics-test-20261105/metrics.json
- [原生保存关闭重开和编译运行] 独立工程经像塑原生保存、关闭、最近项目重开后状态干净；两份材质编译succeeded，OTSC退出码0，并再次取得运行时值。；证据：docs/evidence/lut-optics-test-20261105/metrics.json, docs/LUT_OPTICS_TEST_RESULT_20261105.md

## 仅代码实现

- 无新增记录。

## 尚未验证

- [手机端性能与资源] 未连接测试手机；桌面720x1280、30fps录制信息不能证明手机实时性能、资源消耗或显示一致性。

## 存在问题

- [证据采集格式与验收范围] PNG来自像塑原生有损MP4的无损解码帧，不是无损GPU读回；本轮单街景运行测试不等于多场景或最终视觉验收。；证据：docs/evidence/lut-optics-test-20261105/metrics.json

## 未解决问题

- 没有手机设备，不能报告手机端性能通过。
- PNG上游为有损录制，不是无损GPU读回。
- 本轮只按当前指令测试一张真实街景；人物肤色、室内和其他场景画质未复测。
- 模块实际生效不代表最终千禧年暖暗油画胶片画质已获用户验收。

## 下一步与优先级

- 等待ChatGPT和用户核查GitHub分支中的实际图像、视频和参数；不自动合并主分支、不继续算法开发、不发布。

## 同步与审计

本地任务日志：`docs/records/tasks/`。原始事实及媒体索引见本条任务的evidence和audit_sources。审计索引：`docs/audits/`。Git保存磁盘文件，不代表像塑未保存场景已落盘。
