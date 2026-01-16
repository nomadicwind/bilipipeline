import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import webbrowser
import re
import sys
import threading
from utils import download_video
from exAudio import convert_flv_to_mp3, split_mp3, process_audio_split
from utils_parser import extract_urls
from batch_manager import BatchManager

speech_to_text = None  # 模型实例
batch_manager = BatchManager()

def is_cuda_available(whisper):
    return whisper.torch.cuda.is_available()

def open_popup(text, title="提示"):

    popup = ttk.Toplevel()
    popup.title(title)
    popup.geometry("300x150")
    popup.update_idletasks()
    x = (popup.winfo_screenwidth() - popup.winfo_reqwidth()) // 2
    y = (popup.winfo_screenheight() - popup.winfo_reqheight()) // 2
    popup.geometry("+%d+%d" % (x, y))
    label = ttk.Label(popup, text=text)
    label.pack(pady=10)
    user_choice = ttk.StringVar()

    def on_confirm():
        user_choice.set("confirmed")
        popup.destroy()
    confirm_button = ttk.Button(popup, text="确定", style="primary.TButton", command=on_confirm)
    confirm_button.pack(side=LEFT, padx=10, pady=10)

    def on_cancel():
        user_choice.set("cancelled")
        popup.destroy()
    cancel_button = ttk.Button(popup, text="取消", style="outline-danger.TButton", command=on_cancel)
    cancel_button.pack(side=RIGHT, padx=10, pady=10)
    popup.wait_window()
    return user_choice.get()

def show_log(text, state="INFO"):

    log_text.config(state="normal")
    log_text.insert(END, f"[LOG][{state}] {text}\n")
    log_text.config(state="disabled")

def on_submit_click():
    global speech_to_text, batch_manager
    if speech_to_text is None:
        print("Whisper未加载！请点击加载Whisper按钮。")
        return
    
    url = video_link_entry.get()
    if not url:
        print("链接不能为空！")
        return

    print("正在解析链接...", url)
    sessdata = cookie_var.get()
    bvs = extract_urls(url, sessdata=sessdata)
    
    if not bvs:
        print("未找到有效视频链接。")
        return
        
    if len(bvs) == 1:
        # Single Video Mode
        bv = bvs[0]
        print(f"检测到单视频: {bv}")
        if open_popup(f"确定开始处理视频 {bv} 吗？", title="确认") == "cancelled":
            return
        # process_video expects the ID, clean it up if needed or pass as is
        # download_video handles "BV" prefix check, so passing full BV string is fine.
        # But wait, original code passed `bv_number[2:]` (stripping BV). 
        # utils.py adds it back if missing. Let's pass the full string, download_video handles it.
        # BUT process_video passes it to `download_video`.
        # Let's verify `download_video` in utils.py
        # It says: if not bv_number.startswith("BV"): bv_number = "BV" + bv_number
        # So passing "BV..." is fine.
        thread = threading.Thread(target=process_video, args=(bv,))
        thread.start()
        
    else:
        # Batch Mode
        print(f"检测到批量任务: {len(bvs)} 个视频")
        if open_popup(f"检测到 {len(bvs)} 个视频。\n确定开始批量处理吗？", title="批量确认") == "cancelled":
            return
        thread = threading.Thread(target=process_batch_video, args=(bvs,))
        thread.start()

# on_batch_submit_click removed (merged into on_submit_click)

def process_batch_video(bvs):
    # Setup logging redirect to GUI if needed, currently batch_manager prints which is redirected.
    print("=" * 10)
    print(f"开始批量处理任务: {len(bvs)} 个")
    
    # Use selected model
    model = model_var.get()
    
    try:
        output_dir = batch_manager.process_batch(bvs, model_name=model)
        print("=" * 10)
        print(f"批量处理全部完成！结果目录: {output_dir}")
        webbrowser.open(output_dir)
    except Exception as e:
        print(f"批量处理发生错误: {e}")

def process_video(av_number):
    print("=" * 10)
    print("正在下载视频...")
    file_identifier = download_video(str(av_number))
    print("=" * 10)
    print("正在分割音频...")
    # 使用音频模块处理
    folder_name = process_audio_split(file_identifier)
    print("=" * 10)
    print("正在转换文本（可能耗时较长）...")
    speech_to_text.run_analysis(folder_name, 
        prompt="以下是普通话的句子。这是一个关于{}的视频。".format(file_identifier))
    output_path = f"outputs/{folder_name}.txt"
    print("转换完成！", output_path)

def on_generate_again_click():
    print("再次生成...")
    print(open_popup("是否再次生成？"))

def on_clear_log_click():
    # 临时恢复原始 stdout/stderr，避免清空期间的输出被重定向回 log_text
    try:
        sys.stdout = _orig_stdout
        sys.stderr = _orig_stderr
    except NameError:
        # 如果还没初始化原始对象，跳过
        pass
    try:
        log_text.config(state="normal")
        log_text.delete('1.0', END)
        log_text.config(state="disabled")
    finally:
        # 重新启用重定向（如果之前启用了）
        try:
            redirect_system_io()
        except Exception:
            # 避免在清空日志时抛出异常导致界面卡住
            pass

def on_show_result_click():
    print("这里是结果...")

def on_select_model():
    selected_model = model_var.get()
    print(f"选中的模型: {selected_model}")
    print("请点击加载Whisper按钮加载模型！")

def on_confirm_model_click():
    selected_model = model_var.get()
    print(f"确认的模型: {selected_model}")
    print("请点击加载Whisper按钮加载模型！")

def load_whisper_model():
    global speech_to_text
    import speech2text
    speech_to_text = speech2text
    speech_to_text.load_whisper(model=model_var.get())
    msg = "CUDA加速已启用" if is_cuda_available(speech_to_text.whisper) else "使用CPU计算"
    print("加载Whisper成功！", msg)

def open_github_link(event=None):
    webbrowser.open_new("https://github.com/lanbinshijie/bili2text")

def redirect_system_io():
    global _orig_stdout, _orig_stderr
    # 仅在首次调用时保存原始 stdout/stderr
    if '_orig_stdout' not in globals():
        _orig_stdout = sys.stdout
        _orig_stderr = sys.stderr

    class StdoutRedirector:
        def __init__(self):
            self._buffer = ""
        def write(self, message, state="INFO"):
            if not message:
                return
            # 跳过进度信息
            if "Speed" in message:
                return
            self._buffer += message
            # 只在遇到换行时写入完整行，避免把片段拆成多行日志
            while "\n" in self._buffer:
                line, self._buffer = self._buffer.split("\n", 1)
                if line.strip():
                    try:
                        log_text.config(state="normal")
                        log_text.insert(END, f"[LOG][{state}] {line}\n")
                        log_text.config(state="disabled")
                        log_text.see(END)
                    except Exception:
                        # 如果 UI 还没准备好，回退写到原始 stdout，避免丢失日志或递归
                        try:
                            _orig_stdout.write(line + "\n")
                        except Exception:
                            pass
        def flush(self):
            if self._buffer.strip():
                try:
                    log_text.config(state="normal")
                    log_text.insert(END, f"[LOG][INFO] {self._buffer}\n")
                    log_text.config(state="disabled")
                    log_text.see(END)
                except Exception:
                    try:
                        _orig_stdout.write(self._buffer + "\n")
                    except Exception:
                        pass
            self._buffer = ""

    # 安装重定向器
    sys.stdout = StdoutRedirector()
    sys.stderr = StdoutRedirector()

def main():
    global video_link_entry, log_text, model_var, cookie_var
    app = ttk.Window("Bili2Text - By Lanbin | www.lanbin.top", themename="litera")
    app.geometry("820x540")
    app.iconbitmap("favicon.ico")
    ttk.Label(app, text="Bilibili To Text", font=("Helvetica", 16)).pack(pady=10)
    
    # --- Global Settings ---
    settings_frame = ttk.Frame(app)
    settings_frame.pack(fill=X, padx=20, pady=5)
    
    ttk.Label(settings_frame, text="Whisper模型:").pack(side=LEFT, padx=5)
    
    model_var = ttk.StringVar(value="medium")
    model_combobox = ttk.Combobox(settings_frame, textvariable=model_var, values=["tiny", "small", "medium", "large"], state="readonly", width=10)
    model_combobox.pack(side=LEFT, padx=5)
    model_combobox.set("small")
    
    # Cookie Input
    ttk.Label(settings_frame, text="SESSDATA (Cookie):").pack(side=LEFT, padx=5)
    cookie_var = ttk.StringVar()
    cookie_entry = ttk.Entry(settings_frame, textvariable=cookie_var, width=15, show="*")
    cookie_entry.pack(side=LEFT, padx=5)

    load_whisper_button = ttk.Button(settings_frame, text="加载/重载模型", command=load_whisper_model, bootstyle="success")
    load_whisper_button.pack(side=LEFT, padx=10)

    # --- Unified Main Frame ---
    main_frame = ttk.Frame(app)
    main_frame.pack(fill=X, padx=20, pady=10)
    
    ttk.Label(main_frame, text="视频链接 / 搜索页 / 播放列表:").pack(anchor=W)
    
    input_frame = ttk.Frame(main_frame)
    input_frame.pack(fill=X, pady=5)
    
    video_link_entry = ttk.Entry(input_frame)
    video_link_entry.pack(side=LEFT, expand=YES, fill=X)
    
    submit_button = ttk.Button(input_frame, text="开始处理", command=on_submit_click)
    submit_button.pack(side=RIGHT, padx=5)
    
    ttk.Label(main_frame, text="支持输入单视频BV号、搜索结果页URL、播放列表URL或用户主页URL", font=("Helvetica", 10), foreground="gray").pack(anchor=W)
    
    log_text = ttk.ScrolledText(app, height=10, state="disabled")
    log_text.pack(padx=20, pady=10, fill=BOTH, expand=YES)
    
    controls_frame = ttk.Frame(app)
    controls_frame.pack(fill=X, padx=20)
    generate_button = ttk.Button(controls_frame, text="再次生成", command=on_generate_again_click)
    generate_button.pack(side=LEFT, padx=10, pady=10)
    show_result_button = ttk.Button(controls_frame, text="展示结果", command=on_show_result_click, bootstyle="success-outline")
    show_result_button.pack(side=LEFT, padx=10, pady=10)
    
    # Model controls moved to top
    
    # clear_log_button
    
    clear_log_button = ttk.Button(controls_frame, text="清空日志", command=on_clear_log_click, bootstyle=DANGER)
    clear_log_button.pack(side=LEFT, padx=10, pady=10)
    
    footer_frame = ttk.Frame(app)
    footer_frame.pack(side=BOTTOM, fill=X)
    author_label = ttk.Label(footer_frame, text="作者：Lanbin")
    author_label.pack(side=LEFT, padx=10, pady=10)
    version_var = ttk.StringVar(value="2.0.0")
    version_label = ttk.Label(footer_frame, text="版本 " + version_var.get(), foreground="gray")
    version_label.pack(side=LEFT, padx=10, pady=10)
    github_link = ttk.Label(footer_frame, text="开源仓库", cursor="hand2", bootstyle=PRIMARY)
    github_link.pack(side=LEFT, padx=10, pady=10)
    github_link.bind("<Button-1>", open_github_link)
    
    redirect_system_io()
    app.mainloop()

if __name__ == "__main__":
    main()
