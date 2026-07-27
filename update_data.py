import csv
import requests
from bs4 import BeautifulSoup

# 1. فتح الملف القديم لقراءة الروابط، وإنشاء ملف جديد نظيف للنتائج
with open('eurosecond_data.csv', 'r', encoding='utf-8') as infile, \
     open('cleaned_products.csv', 'w', encoding='utf-8', newline='') as outfile:
    
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    
    # كتابة عناوين الأعمدة في الملف الجديد
    writer.writerow(['Name', 'Price', 'Description', 'URL'])
    
    for row in reader:
        # التأكد من أن السطر يحتوي على رابط منتج حقيقي وتخطي الروابط العامة
        if len(row) >= 3 and 'LINK' in row[0] and '/product/' in row[2]:
            url = row[2]
            print(f"جاري سحب بيانات: {url}")
            
            try:
                # 2. الدخول لصفحة المنتج وقراءة محتواها
                response = requests.get(url, timeout=10)
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # 3. استخراج الاسم، السعر، والوصف (تغيير الأوسمة حسب بنية الموقع)
                name = soup.find('h1').text.strip() if soup.find('h1') else "بدون اسم"
                price = soup.find(class_='price').text.strip() if soup.find(class_='price') else "غير معلن"
                desc = soup.find(class_='description').text.strip() if soup.find(class_='description') else "لا يوجد وصف"
                
                # 4. حفظ السطر النظيف في الملف الجديد فوراً
                writer.writerow([name, price, desc, url])
            except:
                print("فشل الاتصال بهذا الرابط، جاري التخطي...")

print("✓ اكتمل التعديل بنجاح! تم إنشاء ملف ذهبي نظيف باسم:")
