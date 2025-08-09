#!/bin/bash
cd "/c/Users/bayef/Documents/Dev/USOMzararlı"

while true; do
    echo "İndirme başlatılıyor $(date '+%Y-%m-%d %H:%M:%S')"

    if curl -s -o zararli_temp.txt "https://www.usom.gov.tr/url-list.txt"; then
        echo "URL listesi başarıyla indirildi."
        
        size=$(stat -f%z zararli_temp.txt 2>/dev/null || stat -c%s zararli_temp.txt 2>/dev/null || echo "unknown")
        echo "Dosya boyutu: $size bytes"
        cat zararli_temp.txt >> zararli.txt
        rm zararli_temp.txt
        echo "URL eklendi zararli.txt"
    else
        echo "URL listesi indirilemedi. Lütfen bağlantınızı kontrol edin veya daha sonra tekrar deneyin."
    fi
    
    echo "Bitti $(date '+%Y-%m-%d %H:%M:%S')"
    echo "1 saat bekleniyor..."
    sleep 3600
done