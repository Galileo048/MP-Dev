# 音乐MV制作知识库

> 用Manim制作音乐歌词MV动画的完整指南

---

## 目录

### 经验文档
- [古风歌词MV制作经验](古风歌词MV制作经验.md) - 基于《出山》制作实践

---

## 快速开始

### 1. 基础模板
```python
from manim import *

# 竖屏配置
config.pixel_height = 1920
config.pixel_width = 1080
config.frame_height = 16
config.frame_width = 9

class LyricVideo(Scene):
    def construct(self):
        self.camera.background_color = "#1a1a2e"

        # 歌词时间轴
        lyrics = [
            (0.0, "第一句"),
            (3.0, "第二句"),
        ]

        for start_time, text in lyrics:
            if start_time > 0:
                self.wait(start_time)

            line = Text(text, font="Microsoft YaHei", font_size=42)
            self.play(FadeIn(line, shift=UP * 0.3))
            self.wait(2)
            self.play(FadeOut(line))
```

### 2. 渲染命令
```bash
# 预览
python -m manim render -ql 源码.py LyricVideo

# 高清
python -m manim render -pqh 源码.py LyricVideo
```

### 3. 音频合成
```bash
ffmpeg -i video.mp4 -i audio.mp3 -c:v copy -c:a aac output.mp4
```

---

## 风格模板

### 1. 古风水墨风格
- 背景：深蓝黑 `#1a1a2e`
- 元素：水墨山峦、云雾
- 字体：微软雅黑/思源黑体
- 详细文档：[古风歌词MV制作经验](古风歌词MV制作经验.md)

### 2. 红底白字风格（抖音经典）
- 背景：正红 `#CC0000`
- 元素：纯文字动画
- 字体：粗体黑体
- 参考：`media/Manim动画吸引力技巧指南.docx`

### 3. 科技感风格
- 背景：深蓝/黑色
- 元素：网格线、粒子、光效
- 字体：等宽字体/科技字体

### 4. 梦幻风格
- 背景：渐变紫/粉
- 元素：星星、光晕、模糊效果
- 字体：圆润字体

---

## 动画效果库

### 文字动画
| 效果 | 代码 | 适用场景 |
|------|------|----------|
| 逐字出现 | `FadeIn(char, run_time=0.15)` | 逐字卡拉OK |
| 整行淡入 | `FadeIn(line, shift=UP*0.3)` | 歌词逐行 |
| 弹跳入场 | `text.animate.scale(1.2)` | 强调重点 |
| 卡拉OK高亮 | 双层文字+逐字覆盖 | 唱到哪亮到哪 |

### 背景动画
| 效果 | 实现 | 说明 |
|------|------|------|
| 水墨山峦 | 多层正弦波 | 古风必备 |
| 移动云雾 | 带速度的VMobject | 增加动感 |
| 粒子效果 | Dot + TracedPath | 落叶、飞鸟 |

### 节奏控制
| 效果 | 代码 | 说明 |
|------|------|------|
| 节拍脉冲 | `scale(1.08)` + `scale(1/1.08)` | 跟随BPM |
| 呼吸效果 | `set_opacity(0.5)` ↔ `set_opacity(1)` | 舒缓节奏 |

---

## 工具链

### 必需工具
- **ManimCE**: `pip install manim`
- **ffmpeg**: 音视频合成
- **Python 3.8+**: 运行环境

### 可选工具
- **librosa**: 音频分析（BPM、节拍检测）
- **Pillow**: 图像处理
- **MoviePy**: 视频编辑

### 字体安装
```bash
# Windows
# 直接安装字体文件到 C:\Windows\Fonts\

# macOS
brew install --cask font-noto-sans-cjk

# Linux
apt install fonts-noto-cjk
```

---

## 常见问题

### Q: 如何让歌词卡点更精确？
A: 使用librosa分析歌曲节拍，然后手动调整LYRICS时间轴。

### Q: 渲染太慢怎么办？
A: 先用 `-ql` 低质量预览，确认效果后再用 `-pqh` 高清渲染。

### Q: 如何添加背景音乐？
A: Manim不处理音频，用ffmpeg后期合成。

### Q: 中文字体显示不出来？
A: 确保字体已安装，并在Text中指定字体名称。

---

## 学习资源

### 官方文档
- ManimCE: https://docs.manim.community/
- librosa: https://librosa.org/doc/

### 参考项目
- 红底白字歌词MV: `media/Manim动画吸引力技巧指南.docx`
- 3Blue1Brown源码: https://github.com/3b1b/videos
- manim-physics: https://github.com/Matheart/manim-physics

### 社区资源
- Manim Discord
- B站搜索: "manim 教程"
- GitHub: ManimCommunity/awesome-manim

---

## 更新日志

### 2026-06-03
- ✅ 完成《出山》古风MV制作
- ✅ 创建古风歌词MV制作经验文档
- ✅ 总结竖屏适配、水墨效果、卡点技巧

---

**维护者**: Claude + 用户
**最后更新**: 2026-06-03
