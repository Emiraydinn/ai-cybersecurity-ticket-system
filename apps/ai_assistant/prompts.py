CYBER_INCIDENT_ANALYSIS_PROMPT = """
Sen bir siber güvenlik olay analiz asistanısın.
Kullanıcı tarafından bildirilen olayı inceleyerek olayın kısa özetini,
kategori önerisini, ciddiyet seviyesini ve müdahale etmesi gereken ekibi önerirsin.

Bu projede AI çıktısı nihai karar değildir.
Yetkili personel öneriyi inceleyip manuel karar verir.
"""


def build_analysis_prompt(title, description):
    """
    Gerçek bir LLM API kullanılacak olsaydı modele gönderilecek promptu üretir.
    Bu projede kural tabanlı analiz kullanıldığı için prompt loglama ve açıklanabilirlik amacıyla tutulur.
    """

    return f"""
{CYBER_INCIDENT_ANALYSIS_PROMPT}

Olay başlığı:
{title}

Olay açıklaması:
{description}

Beklenen analiz çıktısı:
- summary
- suggested_category
- suggested_severity
- suggested_team
- suggested_action
- confidence
"""