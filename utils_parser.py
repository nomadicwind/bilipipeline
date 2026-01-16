import re
import requests
from bs4 import BeautifulSoup
import wbi_helper

def extract_urls(url, sessdata=None):
    """
    Extracts video BV IDs from a Bilibili URL (Search Result or Playlist).
    Returns a list of BV IDs.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36",
        "Referer": "https://www.bilibili.com/" # Referer important for some requests
    }
    cookies = {'SESSDATA': sessdata} if sessdata else None
    
    try:
        if "space.bilibili.com" in url:
            print(f"Parsing User Space URL: {url}")
            # Extract MID
            # Pattern: space.bilibili.com/(\d+)
            mid_match = re.search(r'space\.bilibili\.com/(\d+)', url)
            if mid_match:
                mid = mid_match.group(1)
                print(f"Detected User MID: {mid}")
                # Use Wbi API
                bvs = wbi_helper.get_user_videos(mid, sessdata=sessdata)
                print(f"Found {len(bvs)} videos in space.")
                return bvs
            else:
                print("Could not extract MID from space URL.")
                return []

        if "search" in url:
            # Handle Search Result Page
            print(f"Parsing Search URL: {url}")
            # Note: Bilibili search is dynamic (Vue.js), direct requests might not get all elements.
            # But let's try regex on the source first, or fall back to known patterns.
            
            response = requests.get(url, headers=headers, cookies=cookies)
            response.raise_for_status()
            content = response.text
            
            # Use Regex to find all BV IDs in the content
            # Pattern: matches BV followed by alphanumeric characters
            bv_pattern = r'BV[a-zA-Z0-9]{10}'
            matches = list(set(re.findall(bv_pattern, content)))
            print(f"Found {len(matches)} videos.")
            return matches

        elif "bilibili.com/video/" in url and "p=" in url:
            # Handle Multi-page video (Playlist inside a single BV)
            # This is tricky without API. 
            # For this iteration, let's focus on the LIST of videos from a search or collection page.
            pass
            
        # Fallback: Just return the single video if it's a direct link
        bv_pattern = r'BV[a-zA-Z0-9]{10}'
        matches = re.findall(bv_pattern, url)
        if matches:
            return matches
            
    except Exception as e:
        print(f"Error parsing URL: {e}")
        return []
        
    return []

if __name__ == "__main__":
    # Test
    test_url = "https://search.bilibili.com/all?keyword=test"
    print(extract_urls(test_url))
