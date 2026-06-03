#!/bin/bash
# 《出山》MV合成脚本
# 用法：将歌曲MP3放到当前目录，命名为"出山.mp3"，然后运行此脚本

echo "========================================="
echo "《出山》MV合成脚本"
echo "========================================="

# 检查依赖
if ! command -v ffmpeg &> /dev/null; then
    echo "❌ 请先安装 ffmpeg"
    echo "   Windows: https://ffmpeg.org/download.html"
    echo "   或使用: winget install ffmpeg"
    exit 1
fi

# 检查歌曲文件
if [ ! -f "出山.mp3" ]; then
    echo "⚠️  未找到歌曲文件"
    echo ""
    echo "请将歌曲《出山》的MP3文件放到当前目录"
    echo "并命名为: 出山.mp3"
    echo ""
    echo "获取歌曲的方式："
    echo "  1. 网易云音乐/QQ音乐下载"
    echo "  2. 使用其他合法来源"
    echo ""
    echo "或者，你可以先预览无声版本："
    echo "  视频文件位置: media/videos/出山_古风MV/1920p15/"
    exit 1
fi

# 合成选项
echo ""
echo "请选择要合成的版本："
echo "1. 基础版 (ChushanMV.mp4)"
echo "2. 增强版 - 带水墨山水背景 (ChushanMV_Enhanced.mp4)"
echo "3. 退出"
echo ""
read -p "请输入选项 (1-3): " choice

case $choice in
    1)
        VIDEO="media/videos/出山_古风MV/1920p15/ChushanMV.mp4"
        OUTPUT="出山_MV_基础版.mp4"
        ;;
    2)
        VIDEO="media/videos/出山_古风MV/1920p15/ChushanMV_Enhanced.mp4"
        OUTPUT="出山_MV_增强版.mp4"
        ;;
    3)
        echo "已退出"
        exit 0
        ;;
    *)
        echo "无效选项"
        exit 1
        ;;
esac

# 检查视频文件
if [ ! -f "$VIDEO" ]; then
    echo "❌ 未找到视频文件: $VIDEO"
    echo "请先运行渲染命令"
    exit 1
fi

echo ""
echo "正在合成..."
echo "  视频: $VIDEO"
echo "  音乐: 出山.mp3"
echo "  输出: $OUTPUT"
echo ""

# ffmpeg 合成命令
# -map 0:v:0 -map 1:a:0 选择视频流和音频流
# -c:v copy 视频直接复制（不重编码，速度快）
# -c:a aac 音频编码为AAC
# -shortest 以较短的流为准
ffmpeg -i "$VIDEO" -i "出山.mp3" \
    -map 0:v:0 -map 1:a:0 \
    -c:v copy -c:a aac \
    -shortest \
    "$OUTPUT" -y

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 合成完成！"
    echo "   输出文件: $OUTPUT"
    echo ""
    echo "文件信息："
    ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 "$OUTPUT"
else
    echo ""
    echo "❌ 合成失败，请检查 ffmpeg 是否正确安装"
fi
