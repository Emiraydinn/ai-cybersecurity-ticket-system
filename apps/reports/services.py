from apps.tickets.models import Ticket


def get_dashboard_statistics():
    """
    Dashboard için temel istatistikleri hesaplar.
    Bu hesaplamalar views.py yerine service katmanında tutulur.
    """

    total_tickets = Ticket.objects.count()

    open_tickets = Ticket.objects.exclude(
        status__in=["resolved", "closed"]
    ).count()

    resolved_tickets = Ticket.objects.filter(
        status="resolved"
    ).count()

    closed_tickets = Ticket.objects.filter(
        status="closed"
    ).count()

    critical_tickets = Ticket.objects.filter(
        severity="critical"
    ).count()

    status_distribution = {}
    for value, label in Ticket.STATUS_CHOICES:
        status_distribution[label] = Ticket.objects.filter(status=value).count()

    severity_distribution = {}
    for value, label in Ticket.SEVERITY_CHOICES:
        severity_distribution[label] = Ticket.objects.filter(severity=value).count()

    category_distribution = {}
    tickets_with_manual_category = Ticket.objects.exclude(manual_category__isnull=True)

    for ticket in tickets_with_manual_category:
        category_name = ticket.manual_category.name
        category_distribution[category_name] = category_distribution.get(category_name, 0) + 1

    manual_decision_tickets = Ticket.objects.exclude(manual_severity="")

    ai_match_count = 0
    for ticket in manual_decision_tickets:
        if ticket.ai_matches_manual_decision():
            ai_match_count += 1

    manual_decision_count = manual_decision_tickets.count()

    if manual_decision_count > 0:
        ai_match_rate = round((ai_match_count / manual_decision_count) * 100, 2)
    else:
        ai_match_rate = 0

    return {
        "total_tickets": total_tickets,
        "open_tickets": open_tickets,
        "resolved_tickets": resolved_tickets,
        "closed_tickets": closed_tickets,
        "critical_tickets": critical_tickets,
        "status_distribution": status_distribution,
        "severity_distribution": severity_distribution,
        "category_distribution": category_distribution,
        "ai_match_count": ai_match_count,
        "manual_decision_count": manual_decision_count,
        "ai_match_rate": ai_match_rate,
    }