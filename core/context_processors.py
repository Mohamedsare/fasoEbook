"""
Context processors pour rendre certaines données disponibles dans tous les templates.
"""


def cart_context(request):
    """
    Ajoute le nombre d'items du panier au contexte global.
    """
    cart = request.session.get('cart', {})
    cart_count = sum(item.get('quantity', 1) for item in cart.values())
    return {
        'cart_count': cart_count,
    }
