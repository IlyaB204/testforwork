from django import template
from ..models import Menu
from django.urls import reverse

register = template.Library()


@register.inclusion_tag('tags/menu.html', takes_context=True)
def draw_menu(context, menu_name):
    request = context['request']
    current_url = request.path

    items = Menu.objects.filter(menu_name=menu_name).select_related('parent')

    items_dict = {item.id: item for item in items}
    for item in items_dict.values():
        item.children = []
        item.is_active = False
        item.should_expand = False

    # Строим иерархию
    for item in items:
        if item.parent_id:
            items_dict[item.parent_id].children.append(item)

    # Находим активный элемент
    active_item = None
    for item in items:
        url = reverse(item.named_url) if item.named_url else item.url
        if url == current_url:
            active_item = item
            break

    # Разворачиваем нужные элементы
    if active_item:
        # Помечаем активный элемент
        active_item.is_active = True

        # Разворачиваем всех родителей активного элемента
        parent = active_item.parent
        while parent:
            parent.should_expand = True
            parent = parent.parent

        # Разворачиваем только первый уровень детей активного элемента
        # (но не помечаем их детей как should_expand)
        for child in active_item.children:
            child.should_expand = True

    # Разворачиваем корневые элементы
    for item in items_dict.values():
        if not item.parent:
            item.should_expand = True

    menu_tree = [item for item in items_dict.values() if not item.parent]

    return {
        'menu_tree': menu_tree,
        'current_url': current_url,
    }