from collections import defaultdict

from django import template
from django.utils.translation import gettext_lazy as _

register = template.Library()


@register.filter
def format_number(value):
    """Format a number with K/M suffixes for compact display."""
    try:
        value = int(value)
    except (ValueError, TypeError):
        return value

    if value >= 1_000_000:
        return f"{value / 1_000_000:.1f}M"
    if value >= 1_000:
        return f"{value / 1_000:.1f}K"
    return str(value)


# Sunday-first display order: model uses 0=Mon..6=Sun
_DISPLAY_ORDER = [6, 0, 1, 2, 3, 4, 5]
_DAY_NAMES = {
    0: (_("Monday"), _("Mon")),
    1: (_("Tuesday"), _("Tue")),
    2: (_("Wednesday"), _("Wed")),
    3: (_("Thursday"), _("Thu")),
    4: (_("Friday"), _("Fri")),
    5: (_("Saturday"), _("Sat")),
    6: (_("Sunday"), _("Sun")),
}


@register.simple_tag
def get_posting_slots_display(account):
    """Build a Sunday-first list of day dicts with grouped posting slots.

    Each entry: {value, name, short_name, slots, is_active, has_slots}.
    Expects account.posting_slots to be prefetched.
    """
    slots_by_day = defaultdict(list)
    for slot in account.posting_slots.all():
        slots_by_day[slot.day_of_week].append(slot)

    days = []
    for day_val in _DISPLAY_ORDER:
        day_slots = sorted(slots_by_day.get(day_val, []), key=lambda s: s.time)
        all_active = all(s.is_active for s in day_slots) if day_slots else True
        full_name, short_name = _DAY_NAMES[day_val]
        days.append(
            {
                "value": day_val,
                "name": full_name,
                "short_name": short_name,
                "slots": day_slots,
                "is_active": all_active,
                "has_slots": len(day_slots) > 0,
            }
        )
    return days
