from django import template
from ..models import Menu

register = template.Library()

@register.inclusion_tag('tags/menu.html', takes_context=True)
def draw_menu(context, menu_name):
    request = context['request']
    current_url = request.path
    
    # Получаем все пункты меню за один запрос
    items = Menu.objects.filter(named_url=menu_name).select_related('parent')
    
    print(f"Все элементы: {items.values()}")
    active_id = None

    for item in items:
        if item.url == current_url:
            active_id = item.id

    print(items.values())


    
    return {
        'items': items,
    }