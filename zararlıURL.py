import requests
import time
import os

def download_urls():
    URL = "https://www.usom.gov.tr/url-list.txt"

    response = requests.get(URL)
    response.raise_for_status()  
    
    url_content = response.text

    urls = [line.strip() for line in url_content.split('\n') if line.strip()]
    
    existing_urls = set()
    if os.path.exists("zararlı.txt"):
        encodings_to_try = ['utf-8', 'windows-1252', 'iso-8859-1', 'cp1252']
        
        for encoding in encodings_to_try:
            try:
                with open("zararlı.txt", "r", encoding=encoding) as file:
                    for line in file:
                        existing_url = line.strip().split()[0] 
                        existing_urls.add(existing_url)
                print(f"Successfully read existing file with {encoding} encoding")
                break
            except UnicodeDecodeError:
                continue
        else:
            print("Warning: Could not read existing file with any encoding. Starting fresh.")

    new_urls = [url for url in urls if url not in existing_urls]

    with open("zararlı.txt", "a", encoding='utf-8') as file:
        for url in new_urls:
            file.write(url + "\n")

    print(f"Toplam {len(urls)} URL bulundu")
    print(f"{len(new_urls)} yeni URL eklendi")
    print(f"Zararlı URL'ler zararlı.txt dosyasına kaydedildi")

if __name__ == "__main__":
    while True:
        try:
            print(f"Starting URL download at {time.strftime('%Y-%m-%d %H:%M:%S')}")
            download_urls()
            print(f"Finished at {time.strftime('%Y-%m-%d %H:%M:%S')}")
            print("Waiting 1 hour before next run...")
            time.sleep(3600)  
        except KeyboardInterrupt:
            print("\nScript stopped by user")
            break
        except Exception as e:
            print(f"Error occurred: {e}")
            print("Waiting 1 hour before retry...")
            time.sleep(3600)