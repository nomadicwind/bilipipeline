import argparse
import sys
from utils_parser import extract_urls
from batch_manager import BatchManager

def main():
    parser = argparse.ArgumentParser(description="Bili2Text CLI - Download and Transcribe Bilibili Videos")
    parser.add_argument("url", help="Bilibili Video URL (BV), Search URL, Playlist URL, or User Space URL")
    parser.add_argument("--model", default="small", choices=["tiny", "small", "medium", "large"], help="Whisper model size (default: small)")
    parser.add_argument("--cookie", help="SESSDATA cookie (required for User Space URLs)", default=None)
    
    args = parser.parse_args()
    
    print(f"Bili2Text CLI | Model: {args.model}")
    print(f"URL: {args.url}")
    
    # Extract URLs
    print("Parsing URL...")
    try:
        bvs = extract_urls(args.url, sessdata=args.cookie)
    except Exception as e:
        print(f"Error parsing URL: {e}")
        sys.exit(1)
        
    if not bvs:
        print("No videos found. Please check your URL or Cookie.")
        sys.exit(1)
        
    print(f"Found {len(bvs)} videos.")
    
    # Initialize Batch Manager
    manager = BatchManager()
    
    # Run processing
    try:
        manager.process_batch(bvs, model_name=args.model)
    except KeyboardInterrupt:
        print("\nProcess interrupted by user.")
        sys.exit(130)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
