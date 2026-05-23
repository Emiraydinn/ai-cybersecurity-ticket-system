from .models import AIAnalysisLog
from .prompts import build_analysis_prompt


def generate_summary(description):
    """
    Olay açıklamasından basit bir özet üretir.
    Çok uzun metinlerde ilk 140 karakteri kullanır.
    """
    description = description.strip()

    if len(description) <= 140:
        return description

    return description[:140] + "..."


def analyze_cyber_incident(title, description):
    """
    Kural tabanlı AI analiz fonksiyonu.

    Girdi:
        title: Olay başlığı
        description: Olay açıklaması

    Çıktı:
        summary, suggested_category, suggested_severity,
        suggested_team, suggested_action, confidence alanlarını içeren dict.
    """

    text = f"{title} {description}".lower()

    result = {
        "summary": generate_summary(description),
        "suggested_category": "Other",
        "suggested_severity": "low",
        "suggested_team": "General IT Security",
        "suggested_action": "Olay güvenlik ekibi tarafından incelenmelidir.",
        "confidence": 0.50,
    }

    if any(keyword in text for keyword in [
        "ransomware", "fidye", "dosyalar kilitlendi", "dosyalar şifrelendi",
        "şifrelenmiş", "fidye notu", "kilitlendi"
    ]):
        result.update({
            "suggested_category": "Ransomware",
            "suggested_severity": "critical",
            "suggested_team": "Malware Response Team",
            "suggested_action": "Cihaz ağdan izole edilmeli ve acil müdahale başlatılmalıdır.",
            "confidence": 0.92,
        })

    elif any(keyword in text for keyword in [
        "phishing", "oltalama", "şüpheli mail", "suspicious email",
        "linke tıkladım", "sahte mail", "mail linki"
    ]):
        result.update({
            "suggested_category": "Phishing",
            "suggested_severity": "high",
            "suggested_team": "SOC Team",
            "suggested_action": "Mail başlıkları incelenmeli, kullanıcının hesabı kontrol edilmeli ve parola sıfırlama önerilmelidir.",
            "confidence": 0.86,
        })

    elif any(keyword in text for keyword in [
        "malware", "virüs", "virus", "trojan", "zararlı yazılım",
        "antivirüs uyarısı", "bilgisayar yavaşladı"
    ]):
        result.update({
            "suggested_category": "Malware",
            "suggested_severity": "high",
            "suggested_team": "Malware Response Team",
            "suggested_action": "Cihaz taranmalı, şüpheli dosyalar izole edilmeli ve log kayıtları incelenmelidir.",
            "confidence": 0.84,
        })

    elif any(keyword in text for keyword in [
        "yetkisiz giriş", "hesabım ele geçirildi", "şüpheli giriş",
        "unauthorized access", "parolam değişti", "hesabıma girilmiş"
    ]):
        result.update({
            "suggested_category": "Unauthorized Access",
            "suggested_severity": "high",
            "suggested_team": "Identity and Access Team",
            "suggested_action": "Hesap erişimleri incelenmeli, oturumlar sonlandırılmalı ve parola sıfırlanmalıdır.",
            "confidence": 0.87,
        })

    elif any(keyword in text for keyword in [
        "veri sızıntısı", "data leak", "kişisel veri", "müşteri verisi",
        "dosya dışarı aktarıldı", "hassas veri"
    ]):
        result.update({
            "suggested_category": "Data Leak",
            "suggested_severity": "critical",
            "suggested_team": "Data Protection Team",
            "suggested_action": "Veri kapsamı belirlenmeli, erişim kayıtları incelenmeli ve gerekli bildirim süreçleri başlatılmalıdır.",
            "confidence": 0.90,
        })

    elif any(keyword in text for keyword in [
        "ddos", "yoğun trafik", "port tarama", "network attack",
        "ağ saldırısı", "sunucuya saldırı", "olağandışı trafik"
    ]):
        result.update({
            "suggested_category": "Network Attack",
            "suggested_severity": "high",
            "suggested_team": "Network Security Team",
            "suggested_action": "Ağ trafiği incelenmeli, kaynak IP adresleri analiz edilmeli ve gerekli filtreleme uygulanmalıdır.",
            "confidence": 0.83,
        })

    elif any(keyword in text for keyword in [
        "şüpheli aktivite", "anormal davranış", "bilinmeyen işlem",
        "garip hareket", "suspicious activity"
    ]):
        result.update({
            "suggested_category": "Suspicious Activity",
            "suggested_severity": "medium",
            "suggested_team": "SOC Team",
            "suggested_action": "Olay logları incelenmeli ve şüpheli davranışın kaynağı araştırılmalıdır.",
            "confidence": 0.72,
        })

    return result


def analyze_and_log_ticket(ticket):
    """
    Ticket nesnesini analiz eder, AI sonucunu ticket üzerine yazar
    ve AIAnalysisLog tablosuna log kaydı oluşturur.
    """

    input_text = build_analysis_prompt(ticket.title, ticket.description)

    try:
        result = analyze_cyber_incident(ticket.title, ticket.description)

        ticket.ai_summary = result["summary"]
        ticket.ai_suggested_category = result["suggested_category"]
        ticket.ai_suggested_severity = result["suggested_severity"]
        ticket.ai_suggested_team = result["suggested_team"]
        ticket.ai_suggested_action = result["suggested_action"]
        ticket.ai_confidence = result["confidence"]
        ticket.save()

        AIAnalysisLog.objects.create(
            ticket=ticket,
            input_text=input_text,
            output_json=result,
            success=True,
        )

        return result

    except Exception as error:
        fallback_result = {
            "summary": generate_summary(ticket.description),
            "suggested_category": "Other",
            "suggested_severity": "low",
            "suggested_team": "General IT Security",
            "suggested_action": "AI analizi sırasında hata oluştu. Olay manuel incelenmelidir.",
            "confidence": 0.0,
        }

        AIAnalysisLog.objects.create(
            ticket=ticket,
            input_text=input_text,
            output_json=fallback_result,
            success=False,
            error_message=str(error),
        )

        return fallback_result