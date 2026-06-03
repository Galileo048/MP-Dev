# 古风歌词MV制作经验

> 基于《出山》(花粥/王胜娚) 制作实践总结
> 制作日期：2026-06-03

---

## 一、项目概述

### 1.1 目标
制作抖音风格的音乐歌词MV视频，使用Manim程序化动画引擎。

### 1.2 成果
- ✅ 竖屏9:16格式 (1080x1920)
- ✅ 古风水墨风格
- ✅ 歌词逐行动画
- ✅ 背景装饰元素
- ✅ 完整的后期合成流程

---

## 二、核心技术要点

### 2.1 竖屏适配（重要！）

抖音/B站竖屏要求：
```python
config.pixel_height = 1920
config.pixel_width = 1080
config.frame_height = 16   # Manim坐标系高度
config.frame_width = 9     # Manim坐标系宽度
```

**踩坑记录**：
- ❌ 错误：直接用默认横屏渲染
- ✅ 正确：在文件开头设置config

### 2.2 水墨山峦生成

使用多层正弦波叠加模拟自然山峦轮廓：

```python
class MountainBase(VMobject):
    def __init__(self, width=12, height=3, color=INK_COLOR, opacity=0.6):
        points = []
        for i in range(num_points + 1):
            x = x_start + (x_end - x_start) * i / num_points
            # 多层正弦波叠加
            y = (height * 0.3 * np.sin(x * 0.8 + 1) +
                 height * 0.2 * np.sin(x * 1.5 + 2) +
                 height * 0.1 * np.sin(x * 2.5))
            points.append([x, y, 0])
```

**效果**：
- 3层山峦（远、中、近），透明度递增
- 模拟水墨画的层次感

### 2.3 歌词动画节奏

#### 时间轴设计
```python
LYRICS = [
    (0.0,  "【前奏】"),
    (3.0,  "在山间"),
    (5.0,  "山间云雾绕"),
    # ... 时间戳对应歌曲实际节奏
]
```

#### 动画参数
| 动作 | run_time | 说明 |
|------|----------|------|
| 歌词出现 | 0.5s | FadeIn + shift |
| 上一行淡出 | 0.5s | 移动 + 缩小 + 透明度 |
| 间奏停留 | 1s | self.wait() |

### 2.4 配色方案

古风配色：
```python
BG_COLOR = "#1a1a2e"           # 深蓝黑背景
MOUNTAIN_COLOR = "#2d3436"     # 远山深灰
TEXT_COLOR = "#f5f6fa"         # 米白文字
HIGHLIGHT_COLOR = "#ffeaa7"    # 淡金高亮
```

---

## 三、完整工作流程

### 3.1 前期准备
1. ✅ 确定歌曲和歌词
2. ✅ 分析歌曲节奏（BPM、节拍点）
3. ✅ 设计视觉风格（配色、字体、排版）
4. ✅ 规划动画效果

### 3.2 动画制作
1. ✅ 编写Manim代码
2. ✅ 低质量预览测试
3. ✅ 调整动画节奏和卡点
4. ✅ 高清渲染

### 3.3 后期处理
1. ✅ 获取歌曲音频文件
2. ✅ 使用ffmpeg合成视频+音频
3. ✅ 检查卡点效果
4. ✅ 导出最终版本

---

## 四、常用命令速查

### 渲染命令
```bash
# 低质量预览（快速测试）
python -m manim render -ql 源码.py SceneName

# 高清渲染（发布用）
python -m manim render -pqh 源码.py SceneName

# 4K渲染
python -m manim render -pqk 源码.py SceneName

# 指定帧率（快节奏歌曲）
python -m manim render -pqh --fps 60 源码.py SceneName
```

### 音频合成
```bash
ffmpeg -i video.mp4 -i audio.mp3 \
    -map 0:v:0 -map 1:a:0 \
    -c:v copy -c:a aac -shortest \
    output.mp4
```

### 音频分析（Python）
```python
import librosa
y, sr = librosa.load('song.mp3')
tempo, beats = librosa.beat.beat_track(y=y, sr=sr)
print(f"BPM: {tempo}")
```

---

## 五、进阶技巧

### 5.1 逐字卡拉OK效果
```python
def karaoke_reveal(text, char_durations, scene):
    """逐字从左到右显现"""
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

### 5.2 节拍脉冲效果
```python
def beat_pulse(text_obj, scene, bpm=120):
    """跟随节拍的缩放脉冲"""
    interval = 60.0 / bpm
    for _ in range(4):  # 4拍
        scene.play(
            text_obj.animate.scale(1.08).set_opacity(1),
            run_time=interval * 0.3,
        )
        scene.play(
            text_obj.animate.scale(1 / 1.08).set_opacity(0.85),
            run_time=interval * 0.7,
        )
```

### 5.3 动态云雾效果
```python
class MovingCloud(VMobject):
    """缓慢移动的云雾"""
    def __init__(self, width=4, height=0.8, speed=0.1):
        super().__init__()
        self.set_stroke(width=0)
        self.set_fill(WHITE, opacity=0.15)
        self.speed = speed

    def update(self, dt):
        self.shift(RIGHT * self.speed * dt)
        # 边界检测，循环回来
        if self.get_center()[0] > 6:
            self.move_to(LEFT * 6 + UP * self.get_center()[1])
```

---

## 六、踩坑记录

### ❌ 坑1：中文字体问题
**问题**：Manim默认不支持中文
**解决**：
```python
# 必须指定系统已安装的中文字体
text = Text("歌词", font="Microsoft YaHei")
```

### ❌ 坑2：渲染时间过长
**问题**：高清渲染很慢
**解决**：
```bash
# 先用低质量预览
python -m manim render -ql 源码.py SceneName

# 确认效果后再高清渲染
python -m manim render -pqh 源码.py SceneName
```

### ❌ 坑3：卡点不准
**问题**：歌词和音乐不同步
**解决**：
1. 使用librosa分析歌曲节拍
2. 手动调整LYRICS时间轴
3. 逐句测试，反复微调

### ❌ 坑4：FadeOut不干净
**问题**：嵌套VGroup的FadeOut有残留
**解决**：
```python
# 使用self.remove强制清除
self.play(FadeOut(group))
self.remove(group)  # 强制清除
```

---

## 七、资源汇总

### 字体资源
- 思源黑体：https://github.com/adobe-fonts/source-han-sans
- 阿里巴巴普惠体：https://www.alibabafonts.com/
- 站酷高端黑：https://www.zcool.com.cn/special/zcoolfonts/

### 音频分析
- librosa文档：https://librosa.org/doc/
- 音频节拍检测教程

### 参考项目
- 红底白字歌词MV：`manim-lyric-style-guide.md`
- 3Blue1Brown源码：`3b1b/videos`
- manim-physics：物理动画插件

---

## 八、后续优化方向

### 短期优化
1. 🔧 添加更多水墨效果（晕染、扩散）
2. 🔧 制作横屏版本（B站专栏）
3. 🔧 优化卡点精确度

### 中期扩展
1. 🎨 添加人物剪影动画
2. 🎨 制作动态云雾效果
3. 🎨 添加粒子效果（落叶、飞鸟）

### 长期规划
1. 🚀 开发模板系统（一键生成古风MV）
2. 🚀 集成AI辅助歌词分析
3. 🚀 支持多种风格切换

---

## 九、制作心得

### 核心原则
1. **节奏感**：有快有慢，有张有驰
2. **简洁性**：每帧只传达一个核心信息
3. **统一性**：风格、颜色、节奏保持一致

### 制作流程
1. 先做框架，再填细节
2. 先预览，再高清
3. 先单句测试，再完整渲染

### 调试技巧
1. 用QuickTest快速测试基础设置
2. 用-lq低质量预览动画节奏
3. 用ffmpeg合成后检查卡点

---

**制作日期**: 2026-06-03
**适用版本**: ManimCE v0.20.1
**作者**: Claude + 用户协作
