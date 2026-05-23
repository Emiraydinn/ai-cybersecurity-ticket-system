# AI Destekli Siber Güvenlik Olay Bildirim Sistemi

## Projenin Amacı ve Senaryo

Bu proje, Django kullanılarak geliştirilmiş modüler monolit yapıda bir siber güvenlik olay bildirim sistemidir.

Seçilen senaryo **Siber Güvenlik Olay Bildirim Sistemi**dir. Kullanıcılar phishing, ransomware, malware, yetkisiz erişim, veri sızıntısı veya ağ saldırısı gibi olayları sisteme bildirebilir. Sistem, bildirilen olay metnini AI destekli olarak analiz eder ve olay ciddiyeti ile müdahale ekibi önerisi üretir.

AI çıktısı nihai karar olarak uygulanmaz. Yetkili personel AI önerisini görür ve manuel olarak son kararı verir.

## Kurulum ve Çalıştırma

Proje klasörüne girilir:

```bash
cd siber_ticket_sistemi
Sanal ortam aktif edilir:

venv\Scripts\activate

Gerekli paketler yüklenir:

pip install -r requirements.txt

Veritabanı tabloları oluşturulur:

python manage.py makemigrations
python manage.py migrate

Admin kullanıcısı oluşturulur:

python manage.py createsuperuser

Proje çalıştırılır:

python manage.py runserver

Tarayıcıdan şu adrese gidilir:

http://127.0.0.1:8000/

Admin paneli:

http://127.0.0.1:8000/admin/
Kullanılan Teknolojiler
Python
Django
SQLite
HTML
CSS
Django Template sistemi
Django ORM
Django Admin Panel
Kural tabanlı AI analiz yaklaşımı

Temel Python paketi:

Django
Test Kullanıcıları ve Rolleri
Kullanıcı	        Rol	                                    Açıklama
admin	            Admin	                Tüm olayları görebilir, güncelleyebilir, admin panelini ve dashboard ekranını kullanabilir.
student1	    Normal Kullanıcı	        Yeni olay bildirimi oluşturabilir ve sadece kendi olaylarını görebilir.
soc_staff	    Yetkili Personel	        Yeni olayları ve SOC Team’e atanmış olayları görebilir.
malware_staff	Yetkili Personel	        Yeni olayları ve Malware Response Team’e atanmış olayları görebilir.
network_staff	Yetkili Personel	        Yeni olayları ve Network Security Team’e atanmış olayları görebilir.
identity_staff	Yetkili Personel	        Yeni olayları ve Identity and Access Team’e atanmış olayları görebilir.
data_staff	    Yetkili Personel	        Yeni olayları ve Data Protection Team’e atanmış olayları görebilir.

Kullanıcı rolleri Profile modeli üzerinden tutulur. Staff kullanıcıların hangi ekibe bağlı olduğu da bu modeldeki team alanı ile belirlenir.

Modüllerin Görevleri
accounts

Kullanıcı işlemlerinden sorumludur.

Kayıt
Giriş
Çıkış
Profil
Rol bilgisi
Kullanıcının bağlı olduğu ekip
tickets

Siber güvenlik olay bildirimlerinden sorumludur.

Olay oluşturma
Olay listeleme
Olay detay görüntüleme
Olay güncelleme
Yorum ekleme
Durum geçmişi tutma
Rol bazlı erişim kontrolü
categories

Kategori ve müdahale ekibi yönetiminden sorumludur.

Olay kategorileri
Müdahale ekipleri
Kategorilerin varsayılan ekipleri
ai_assistant

AI destekli analiz işlemlerinden sorumludur.

Olay metnini analiz eder
Kategori önerisi üretir
Ciddiyet önerisi üretir
Müdahale ekibi önerisi üretir
Önerilen aksiyon üretir
AI analiz sonucunu loglar
reports

Dashboard ve raporlama işlemlerinden sorumludur.

Toplam olay sayısı
Açık olay sayısı
Çözülen olay sayısı
Kritik olay sayısı
Durum dağılımı
Ciddiyet dağılımı
Kategori dağılımı
AI önerisi ile manuel karar uyum oranı
Veritabanı Modeli ve Temel Tablolar

Projede SQLite veritabanı kullanılmaktadır. Veritabanı dosyası proje klasöründe bulunan db.sqlite3 dosyasıdır.

Temel modeller:

Model           	                    Açıklama
User	                    Django’nun hazır kullanıcı modelidir.
Profile	                    Kullanıcı rolünü ve bağlı olduğu ekibi tutar.
ResponseTeam	            Müdahale ekiplerini tutar.
IncidentCategory	        Siber olay kategorilerini tutar.
Ticket	                    Ana olay bildirimlerini tutar.
TicketComment	            Olaylara eklenen yorumları tutar.
TicketHistory	            Olay durum değişikliklerini tutar.
AIAnalysisLog	            AI analiz istek ve cevaplarını loglar.

Temel ilişkiler:

User 1-1 Profile
User 1-N Ticket
ResponseTeam 1-N Profile
ResponseTeam 1-N Ticket
IncidentCategory 1-N Ticket
Ticket 1-N TicketComment
Ticket 1-N TicketHistory
Ticket 1-N AIAnalysisLog
Önemli Ekranlar ve URL Adresleri
URL	Açıklama
/	Ana sayfa
/accounts/register/	Kayıt ekranı
/accounts/login/	Giriş ekranı
/accounts/logout/	Çıkış işlemi
/accounts/profile/	Profil ekranı
/tickets/	Olay listesi
/tickets/create/	Yeni olay bildirimi oluşturma
/tickets/<id>/	Olay detay ekranı
/tickets/<id>/update/	Yetkili personel olay güncelleme işlemi
/tickets/<id>/comment/	Olay yorum ekleme işlemi
/reports/	Dashboard ve rapor ekranı
/admin/	Django admin paneli
AI Entegrasyonu

Projede ücretli bir LLM API kullanılmamıştır. Bunun yerine kural tabanlı AI yaklaşımı kullanılmıştır.

Olay oluşturulduğunda sistem başlık ve açıklamayı analiz eder. Belirli anahtar kelimelere göre kategori, ciddiyet, müdahale ekibi, önerilen aksiyon ve güven skoru üretir.

Örnek:

"fidye", "dosyalar kilitlendi", "dosyalar şifrelendi"
=> Ransomware / critical / Malware Response Team

Başka bir örnek:

"şüpheli mail", "sahte mail", "linke tıkladım"
=> Phishing / high / SOC Team

AI analiz mantığı şu dosyada bulunur:

apps/ai_assistant/services.py

Prompt yapısı şu dosyada tutulur:

apps/ai_assistant/prompts.py

AI analiz sonuçları şu model ile loglanır:

AIAnalysisLog

AI önerisi doğrudan nihai karar olarak uygulanmaz. Yetkili personel olay detay ekranında manuel kategori, manuel ciddiyet ve manuel müdahale ekibi seçebilir.

Bilinen Eksikler ve Geliştirme Önerileri
Gerçek LLM API entegrasyonu eklenebilir.
AI çıktısı JSON doğrulama yapısıyla daha güvenli hale getirilebilir.
Daha gelişmiş grafikler içeren dashboard hazırlanabilir.
Olaylara dosya eki yükleme özelliği eklenebilir.
E-posta bildirimi eklenebilir.
Arama ve gelişmiş filtreleme özellikleri eklenebilir.
Başlangıç kategori ve ekip verileri için otomatik seed komutu eklenebilir.

Bir de `requirements.txt` için terminalde şunu çalıştırmayı unutma:

```bash
pip freeze > requirements.txt
## Screenshots

### Login
![Login](screenshots/login.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Ticket Creation
![Ticket Creation](screenshots/ticket-create.png)

### AI Analysis
![AI Analysis](screenshots/ai-analysis.png)
