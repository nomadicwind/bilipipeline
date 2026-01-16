import hashlib
import requests
import time
from urllib.parse import urlencode

# Mixin Key encoding table
mixinKeyEncTab = [
    46, 47, 18, 2, 53, 8, 23, 32, 15, 50, 10, 31, 58, 3, 45, 35, 27, 43, 5, 49,
    33, 9, 42, 19, 29, 28, 14, 39, 12, 38, 41, 13, 37, 48, 7, 16, 24, 55, 40,
    61, 26, 17, 0, 1, 60, 51, 30, 4, 22, 25, 54, 21, 56, 59, 6, 63, 57, 62, 11,
    36, 20, 34, 44, 52
]

def getMixinKey(orig: str):
    """Encoding function"""
    return ''.join([orig[i] for i in mixinKeyEncTab])[:32]

def encWbi(params: dict, img_key: str, sub_key: str):
    """Sign parameters"""
    mixin_key = getMixinKey(img_key + sub_key)
    curr_time = round(time.time())
    params['wts'] = curr_time
    # sort params
    params = dict(sorted(params.items()))
    # remove special chars in filter
    query = urlencode(params)
    # create query string
    params_str = "&".join([f"{k}={v}" for k, v in params.items()])
    # hash
    wbi_sign = hashlib.md5((query + mixin_key).encode()).hexdigest()
    params['w_rid'] = wbi_sign
    return params

def getWbiKeys(sessdata=None):
    """Fetch img_key and sub_key"""
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36",
        "Referer": "https://www.bilibili.com/"
    }
    cookies = {'SESSDATA': sessdata} if sessdata else None
    resp = requests.get('https://api.bilibili.com/x/web-interface/nav', headers=headers, cookies=cookies)
    resp.raise_for_status()
    json_content = resp.json()
    img_url = json_content['data']['wbi_img']['img_url']
    sub_url = json_content['data']['wbi_img']['sub_url']
    img_key = img_url.rsplit('/', 1)[1].split('.')[0]
    sub_key = sub_url.rsplit('/', 1)[1].split('.')[0]
    return img_key, sub_key

def get_user_videos(mid, sessdata=None, limit=30):
    try:
        img_key, sub_key = getWbiKeys(sessdata)
    except Exception as e:
        print(f"Failed to get Wbi keys: {e}")
        return []

    signed_params = encWbi(
        params={
            'mid': mid,
            'ps': limit,
            'tid': 0,
            'pn': 1,
            'keyword': '',
            'order': 'pubdate',
            'order_avoided': 'true'
        },
        img_key=img_key,
        sub_key=sub_key
    )
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36",
        "Referer": "https://www.bilibili.com/"
    }
    cookies = {'SESSDATA': sessdata} if sessdata else None

    url = "https://api.bilibili.com/x/space/wbi/arc/search"
    resp = requests.get(url, params=signed_params, headers=headers, cookies=cookies)
    
    if resp.status_code == 200:
        data = resp.json()
        if data['code'] == 0:
            vlist = data['data']['list']['vlist']
            bvs = [v['bvid'] for v in vlist]
            return bvs
        else:
            print(f"API Error code: {data['code']}, message: {data['message']}")
            return []
    return []

if __name__ == "__main__":
    # Test
    mid = "8621400"
    bvs = get_user_videos(mid)
    print(f"Found {len(bvs)} videos for mid {mid}:")
    print(bvs[:5])
