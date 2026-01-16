import os
import time
import shutil
from utils import download_video
from exAudio import process_audio_split
import speech2text

class BatchManager:
    def __init__(self, log_callback=None):
        self.log_callback = log_callback if log_callback else print
        self.should_stop = False

    def log(self, message):
        self.log_callback(message)

    def process_batch(self, bvs, model_name="small"):
        """
        Process a list of BV numbers.
        """
        batch_id = time.strftime('%Y%m%d_%H%M%S')
        batch_dir = f"outputs/batch_{batch_id}"
        os.makedirs(batch_dir, exist_ok=True)
        
        self.log(f"Starting batch processing: {len(bvs)} videos.")
        self.log(f"Batch Output Directory: {batch_dir}")
        
        # Load model once
        self.log("Loading Whisper model...")
        speech2text.load_whisper(model_name)
        
        for index, bv in enumerate(bvs):
            if self.should_stop:
                self.log("Batch processing stopped by user.")
                break
                
            self.log(f"[{index+1}/{len(bvs)}] Processing {bv}...")
            try:
                # 1. Download
                # Note: download_video returns the BV or filename, but utils.py logic is a bit rigid on paths.
                # We might need to move the downloaded file to a temp location or just track it.
                # utils.download_video downloads to bilibili_video/{bv}/
                self.log(f"Downloading {bv}...")
                video_id = download_video(bv) # returns bv_number usually
                
                # 2. Extract & Split Audio
                # exAudio.process_audio_split expects just the name/id and looks in specific folders.
                # It returns the folder_name (timestamp) of the slices.
                self.log(f"Processing audio for {bv}...")
                slice_folder = process_audio_split(video_id)
                
                # 3. Transcribe
                self.log(f"Transcribing {bv}...")
                # speech2text.run_analysis writes to outputs/{slice_folder}.txt
                speech2text.run_analysis(slice_folder, prompt=f"关于{bv}的视频")
                
                # 4. Move output to batch folder
                src_txt = f"outputs/{slice_folder}.txt"
                dst_txt = os.path.join(batch_dir, f"{bv}_{slice_folder}.txt")
                if os.path.exists(src_txt):
                    shutil.move(src_txt, dst_txt)
                    self.log(f"Finished {bv}. Result: {dst_txt}")
                else:
                    self.log(f"Warning: Output file not found for {bv}")
                    
            except Exception as e:
                self.log(f"Error processing {bv}: {str(e)}")
                continue
                
        self.log("Batch processing completed.")
        return batch_dir

    def stop(self):
        self.should_stop = True
