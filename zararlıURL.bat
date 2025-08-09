@echo off
cd /d "C:\Users\bayef\Documents\Dev\USOMzararlı"

:loop
echo indirme baslatiliyor %date% %time%
curl -o zararli_temp.txt "https://www.usom.gov.tr/url-list.txt"
if exist zararli_temp.txt (
    echo URL listesi basariyla indirildi.
    type zararli_temp.txt >> zararli.txt
    del zararli_temp.txt
    echo URL eklendi zararli.txt
) else (
    echo URL listesi indirilemedi. Lutfen baglantinizi kontrol edin veya daha sonra tekrar deneyin.
)
echo Bitti %date% %time%
echo 1 saat bekleniyor...
timeout /t 3600 /nobreak
goto loop

