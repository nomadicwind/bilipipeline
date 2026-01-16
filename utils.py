import os
import re
import subprocess
import glob  # 新增导入

def ensure_folders_exist(output_dir):
    if not os.path.exists("bilibili_video"):
        os.makedirs("bilibili_video")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    if not os.path.exists("outputs"):
        os.makedirs("outputs")

def download_video(bv_number):
    """
    使用you-get下载B站视频。
    参数:
        bv_number: 字符串形式的BV号（不含"BV"前缀）或完整BV号
    返回:
        文件路径
    """
    if not bv_number.startswith("BV"):
        bv_number = "BV" + bv_number
    video_url = f"https://www.bilibili.com/video/{bv_number}"
    output_dir = f"bilibili_video/{bv_number}" # 下载视频到 bilibili_video/{bv_number} 目录
    ensure_folders_exist(output_dir)
    print(f"使用you-get下载视频: {video_url}")
    try:
        result = subprocess.run(["you-get", "-o", output_dir, video_url], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"下载失败: {result.stderr.strip()}")
        print(result.stdout)
        print(f"视频已成功下载到目录: {output_dir}")
        video_files = []
        for ext in ("*.mp4", "*.flv", "*.mkv", "*.avi"):
            video_files.extend(glob.glob(os.path.join(output_dir, ext)))
        if not video_files:
            raise FileNotFoundError(f"未在目录中找到视频文件: {output_dir}")
        # 删除xml文件
        xml_files = glob.glob(os.path.join(output_dir, "*.xml"))
        for xml_file in xml_files:
            os.remove(xml_file)
    except Exception as e:
        print("发生错误:", str(e))
        raise
    return bv_number

def clean_transcript(text):
    """
    Cleans the transcript text by removing known noise patterns.
    Currently removes: "BV...的视频"
    """
    if not text:
        return text
    # Pattern to match "BV...的视频"
    pattern = r"BV[a-zA-Z0-9]+的视频"
    cleaned_text = re.sub(pattern, "", text)
    return cleaned_text
