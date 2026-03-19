# Data Pipeline

Bu proje icin guvenli veri guncelleme akisi:

1. `python tools/extract_albums_json.py`  
   `albumData.js` -> `data/albums.json`
2. `python tools/validate_data.py`  
   zorunlu alanlar, duplicate, kapak dosyasi, youtube id, lyrics placeholder kontrolu
3. `python tools/generate_candidates.py`  
   sadece oneri uretir, ana veriyi degistirmez (`data/candidates.json`)
4. `data/approved.json` dosyasina manuel onaylari yaz
5. `python tools/apply_approved.py`  
   sadece onayli degisiklikleri `data/albums.json` icine uygular
6. `python tools/build_album_data.py`  
   `data/albums.json` -> `albumData.js`

## Neden daha guvenli?

- Otomatik scriptler ana dosyayi dogrudan ezmez.
- Her degisiklik once `candidate`, sonra `approved` asamasindan gecer.
- Validate adimi bozuk veya supheli veriyi erken yakalar.
