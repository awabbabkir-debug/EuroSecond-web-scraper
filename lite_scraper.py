import urllib.request
import re
import csv

def scrape_lightweight(url, output_file):
    # إعداد الترويسة لمحاكاة المتصفح
    req = urllib.request.Request(
        url,
        headers={
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36' })
  
    
    try:
        # جلب محتوى الصفحة
        with urllib.request.urlopen(req, timeout=20) as response:
            html = response.read().decode('utf-8')
    except Exception as e:
        print("Error fetching data:", e)
        return

    records = []
    
    # استخراج العناوين (h1, h2, h3)
    headings = re.findall(r'<(h[1-3])[^>]*>(.*?)</\1>', html, re.IGNORECASE | re.DOTALL)
    for tag, content in headings:
        # تنظيف النص من أي وسوم HTML داخلية
        clean_text = re.sub(r'<[^>]+>', '', content).strip()
        if clean_text:
            records.append([tag.upper(), clean_text, "Header"])

    # استخراج الروابط
    links = re.findall(r'<a\s+(?:[^>]*?\s+)?href="([^"]*)"[^>]*>(.*?)</a>', html, re.IGNORECASE | re.DOTALL)
    for href, content in links:
        clean_text = re.sub(r'<[^>]+>', '', content).strip()
        if clean_text and href:
            records.append(["LINK", clean_text, href])

    # حفظ البيانات في ملف CSV خفيف
    try:
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Type", "Text", "Source"])
            writer.writerows(records)
        print(f"Success! Data saved to {output_file}")
    except Exception as e:
        print("Error saving file:", e)

if __name__ == "__main__":
    target = "https://eurosecond.eu/ar/"
    filename = "eurosecond_data.csv"
    scrape_lightweight(target, filename)