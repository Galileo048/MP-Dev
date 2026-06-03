# 《出山》古风MV制作说明

## 项目信息
- **歌曲**: 《出山》- 花粥 / 王胜娚
- **风格**: 水墨山水 + 古风歌词动画
- **格式**: 竖屏 9:16 (1080x1920) - 抖音/B站适配
- **制作日期**: 2026-06-03

---

## 文件结构

```
动画源码/
└── 出山_古风MV.py          # Manim动画源码

动画视频/
├── 合成脚本.sh              # 视频+音频合成脚本
└── 《出山》MV制作说明.md     # 本文件

media/videos/出山_古风MV/1920p15/
├── ChushanMV.mp4           # 基础版（纯歌词动画）
├── ChushanMV_Enhanced.mp4  # 增强版（带水墨山水背景）
└── QuickTest.mp4           # 测试版本
```

---

## 渲染命令

### 1. 预览版（快速测试）
```bash
python -m manim render -ql 动画源码/出山_古风MV.py QuickTest
```

### 2. 基础版MV
```bash
python -m manim render -ql 动画源码/出山_古风MV.py ChushanMV
```

### 3. 增强版MV（推荐）
```bash
python -m manim render -ql 动画源码/出山_古风MV.py ChushanMV_Enhanced
```

### 4. 高清版（发布用）
```bash
python -m manim render -pqh 动画源码/出山_古风MV.py ChushanMV_Enhanced
```

---

## 后期合成

### 准备工作
1. 获取歌曲《出山》的MP3文件
2. 将MP3文件命名为 `出山.mp3`
3. 放到 `动画视频/` 目录下

### 合成步骤

#### 方法一：使用合成脚本（推荐）
```bash
cd 动画视频/
bash 合成脚本.sh
```

#### 方法二：手动使用ffmpeg
```bash
# 合成基础版
ffmpeg -i media/videos/出山_古风MV/1920p15/ChushanMV.mp4 \
    -i 动画视频/出山.mp3 \
    -map 0:v:0 -map 1:a:0 \
    -c:v copy -c:a aac -shortest \
    出山_MV_基础版.mp4

# 合成增强版（推荐）
ffmpeg -i media/videos/出山_古风MV/1920p15/ChushanMV_Enhanced.mp4 \
    -i 动画视频/出山.mp3 \
    -map 0:v:0 -map 1:a:0 \
    -c:v copy -c:a aac -shortest \
    出山_MV_增强版.mp4
```

---

## 卡点调优指南

### 1. 分析歌曲节奏
```python
# 使用librosa分析BPM
import librosa
y, sr = librosa.load('出山.mp3')
tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
print(f"BPM: {tempo}")
print(f"节拍时间点: {librosa.frames_to_time(beats, sr=sr)}")
```

### 2. 调整歌词时间轴
编辑 `动画源码/出山_古风MV.py` 中的 `LYRICS` 列表：
```python
LYRICS = [
    (0.0,  "【前奏】"),      # 前奏开始时间
    (3.0,  "在山间"),        # 第一句歌词开始时间
    (5.0,  "山间云雾绕"),    # 第二句歌词开始时间
    # ... 根据实际歌曲节奏调整
]
```

### 3. 精确到字的卡点（高级）
```python
# 每个字的精确时长
CHAR_DURATIONS = [0.18, 0.15, 0.20, 0.12, 0.15, 0.22, 0.18]

def karaoke_reveal(text, char_durations, scene):
    """逐字卡拉OK效果"""
    base = Text(text, font=FONT_CN, font_size=56, color=TEXT_COLOR)
    base.set_opacity(0.3).move_to(ORIGIN)
    scene.add(base)

    chars = VGroup(*[
        Text(c, font=FONT_CN, font_size=56, color=HIGHLIGHT_COLOR)
        for c in text
    ]).arrange(RIGHT, buff=0.08).move_to(ORIGIN)

    for char, dur in zip(chars, char_durations):
        scene.play(FadeIn(char), run_time=dur)
```

---

## 可视化效果说明

### 基础版 (ChushanMV)
- ✅ 深蓝黑背景
- ✅ 歌词逐行出现
- ✅ 当前行居中高亮
- ✅ 上一行上移淡出
- ✅ 间奏提示
- ✅ 标题和结尾

### 增强版 (ChushanMV_Enhanced) ⭐推荐
- ✅ 包含基础版所有效果
- ✅ 添加三层水墨山峦
- ✅ 远山到近山的层次感
- ✅ 水墨云雾装饰
- ✅ 更有古风意境

---

## 配色方案

| 元素 | 颜色 | 说明 |
|------|------|------|
| 背景 | `#1a1a2e` | 深蓝黑（夜空感） |
| 远山 | `#4a4a5a` | 淡灰（最远） |
| 中山 | `#3d3d4a` | 中灰 |
| 近山 | `#2d2d3a` | 深灰（最近） |
| 文字 | `#f5f6fa` | 米白 |
| 高亮 | `#ffeaa7` | 淡金 |
| 点缀 | `#dfe6e9` | 浅灰 |

---

## 字体说明

- **主字体**: Microsoft YaHei (微软雅黑)
- **备选字体**: 思源黑体、阿里巴巴普惠体
- **字号**: 标题72pt，歌词42pt，辅助28pt

---

## 技术要点

### 1. 竖屏适配
```python
config.pixel_height = 1920
config.pixel_width = 1080
config.frame_height = 16
config.frame_width = 9
```

### 2. 水墨山峦生成
使用多层正弦波叠加模拟自然山峦轮廓：
```python
y = (height * 0.3 * np.sin(x * 0.8 + 1) +
     height * 0.2 * np.sin(x * 1.5 + 2) +
     height * 0.1 * np.sin(x * 2.5))
```

### 3. 动画节奏控制
- 歌词出现：`run_time=0.5`
- 上一行淡出：`run_time=0.5`
- 间奏停留：`self.wait(1)`

---

## 常见问题

### Q: 如何调整歌词时间？
A: 编辑 `LYRICS` 列表中的时间戳（秒数）

### Q: 如何更换字体？
A: 修改 `FONT_CN` 变量，确保系统已安装该字体

### Q: 渲染太慢怎么办？
A: 使用 `-ql` 低质量预览，确认效果后再用 `-pqh` 高清渲染

### Q: 如何添加更多装饰效果？
A: 参考 `ChushanMV_Enhanced` 类中的 `add_background_elements` 方法

---

## 后续优化建议

1. **添加粒子效果**: 模拟落叶、飞鸟
2. **动态云雾**: 让云雾缓慢移动
3. **水墨晕染**: 每句歌词出现时带水墨扩散效果
4. **场景切换**: 不同段落使用不同的背景元素
5. **人物剪影**: 添加古风人物轮廓

---

## 制作经验总结

### 成功经验
1. ✅ 竖屏格式适配抖音/B站
2. ✅ 古风配色符合歌曲意境
3. ✅ 水墨山峦增加层次感
4. ✅ 歌词动画节奏清晰

### 踩坑记录
1. ⚠️ 中文字体需要确保系统已安装
2. ⚠️ 渲染时间较长，先用低质量预览
3. ⚠️ 卡点需要根据实际歌曲调整时间轴

### 下次改进
1. 🔧 使用librosa自动分析歌曲BPM
2. 🔧 添加更多水墨效果
3. 🔧 制作横屏版本（B站专栏）

---

**制作完成！** 🎉

如有问题，请参考上方的常见问题或联系制作者。
