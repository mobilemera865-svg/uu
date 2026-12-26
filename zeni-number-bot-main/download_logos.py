"""
Download official logos for all services
Run this to download high-quality logos from official CDN

Usage: python download_logos.py
"""

import os
import requests
from pathlib import Path

# Create assets directory
assets_dir = Path("assets/logos")
assets_dir.mkdir(parents=True, exist_ok=True)

# Logo URLs from official CDN (high quality)
LOGO_URLS = {
    "whatsapp": "https://www.gstatic.com/images/branding/product/1x/whatsapp_2020q4_192.png",
    "facebook": "https://www.facebook.com/images/fb_icon_325x325.png",
    "telegram": "https://web.telegram.org/icon-192x192.png",
    "tiktok": "https://www.tiktok.com/favicon.ico",
    "imo": "https://www.imo.im/static/images/logo_256x256.png",
}

def download_logos():
    """Download all service logos"""
    print("\n🚀 ZENI NUMBER BOT - Logo Downloader")
    print("=" * 60)
    print("📥 Downloading premium logos for all services...\n")
    
    successful = 0
    failed = 0
    
    for service, url in LOGO_URLS.items():
        try:
            file_path = assets_dir / f"{service}.png"
            
            if file_path.exists():
                file_size = os.path.getsize(file_path)
                print(f"✅ {service.upper():12} | Already exists ({file_size:,} bytes)")
                successful += 1
                continue
            
            print(f"⏳ {service.upper():12} | Downloading...", end="", flush=True)
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                with open(file_path, 'wb') as f:
                    f.write(response.content)
                file_size = len(response.content)
                print(f" ✅ Downloaded ({file_size:,} bytes)")
                successful += 1
            else:
                print(f" ❌ Failed (HTTP {response.status_code})")
                failed += 1
                
        except requests.exceptions.Timeout:
            print(f" ❌ Timeout")
            failed += 1
        except Exception as e:
            print(f" ❌ Error: {str(e)}")
            failed += 1
    
    print("\n" + "=" * 60)
    print(f"📊 Results: ✅ {successful} successful, ❌ {failed} failed")
    print("\n✨ Logo setup complete! Ready to use.\n")

if __name__ == "__main__":
    download_logos()
