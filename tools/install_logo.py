#!/usr/bin/env python3
"""Install the approved KÜN logo, either from a supplied file or the official source."""
from pathlib import Path
from urllib.request import urlopen, Request
import sys
root=Path(__file__).resolve().parents[1]
url='https://www.kapadokya.edu.tr/MediaUploader/Documents/kun-turkce-2.png'
try:
 if len(sys.argv)>1: data=Path(sys.argv[1]).expanduser().read_bytes()
 else:
  with urlopen(Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=25) as response:data=response.read(12_000_001)
 if not data.startswith(b'\x89PNG\r\n\x1a\n') or len(data)>12_000_000:raise ValueError('Geçerli, en fazla 12 MB PNG dosyası gerekli.')
 (root/'assets/kun-official.png').write_bytes(data)
 (root/'assets/brand-config.js').write_text('window.KUN_LOCAL_LOGO = "assets/kun-official.png";\n')
 print('Logo yerelleştirildi. Dört tasarım ve seçim merkezi yeni dosyayı kullanacak.')
except Exception as e:
 print(f'Logo kurulamadı: {e}\nResmî PNG dosyasını indirip python3 tools/install_logo.py /dosya/yolu.png komutuyla tekrar deneyin.');sys.exit(1)
