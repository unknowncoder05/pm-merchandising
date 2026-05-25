"""Merchandising hooks for queryset refinement."""


def apply_featured_first(*, queryset, featured_field='is_featured'):
    if hasattr(queryset.model, featured_field):
        return queryset.order_by(f'-{featured_field}', '-created_at')
    return queryset
