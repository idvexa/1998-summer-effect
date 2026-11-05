# 中断开发快照，非最终成果

人物、室内、街道路面、夜景和额外日光的首轮实际像塑录制在renders；*_compare.png左旁路、右首轮候选。静态颗粒冻结0；每组reset→1400ms稳定→录2秒→第25帧PNG。原始输入在docs/evidence/shared/inputs；PNG保留原生视频尺寸，未缩放/裁剪/额外调色，但视频有损。

首轮成像源码MD5为45d4d7cfaa937f171592c29313ef6fd1。iteration-01-imaging.omtl.txt由当前代码仅还原toe行并恢复原CRLF，哈希与该实际编译输入一致；粒子源是实际字节副本。最新暗部toe修订源码MD5为9d0f897cdc271f274b17b9294d2496b3，精确编译通过，但尚未重渲染，不能用首轮图证明最新代码画质。

桌面控制收到Esc中止信号后停止桌面输入/场景编辑。工程有未保存内存参数（is_changed=true、scene_dirty=true）；磁盘工程不能称为最终统一状态。当前内存静态冻结true、日志探针report=true/boost=false，产品默认动态false冻结另列。

夕阳未导入/测试；已取得本地原JPEG，元数据尚未审查，未上传。来源https://commons.wikimedia.org/wiki/File:Sunset_by_myself.jpg，Oo Uui，CC0 1.0，3060×4080摄影，不是AI。日光不能代替夕阳验收。

候选动态视频、物理摄像头、手机预览/性能、真实GPU资源/帧率、最终保存重开均未完成。旧C1动态诊断不能替代候选。保留原C1 200跟踪文件不变；未发布。后续继续同一三阶段任务，先核对路径与未保存状态。
