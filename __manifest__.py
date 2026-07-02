# -*- coding: utf-8 -*-
{
    'name': "Activewear Theme",
    'summary': "Premium activewear eCommerce theme for Odoo 19 Community",
    'description': """
Starter theme for a premium activewear / sportswear online store.
Gives you: brand design tokens (color + type), a full-bleed hero snippet,
a category-tiles snippet, and a product card with hover image-swap.
Built on top of the standard Odoo eCommerce backend (website_sale).
    """,
    'author': "Your Name",
    'website': "https://example.com",
    'category': 'Theme/eCommerce',
    'version': '19.0.1.0.0',
    'license': 'LGPL-3',

    # website_sale pulls in website + sale + the storefront.
    # Add 'loyalty' here later when you build the rewards club.
    'depends': ['website_sale'],

    'data': [
        'views/snippets/snippets.xml',
        'views/snippets/s_hero_fullbleed.xml',
        'views/snippets/s_category_tiles.xml',
        'views/snippets/s_marquee.xml',
        'views/snippets/s_usp.xml',
        'views/snippets/s_editorial.xml',
        'views/snippets/s_lookbook.xml',
        'views/snippets/s_newsletter.xml',
        'views/website_sale_templates.xml',
        'views/website_templates.xml',
    ],

    'assets': {
        # Design tokens MUST go in the primary-variables bundle so they are
        # available before Bootstrap/Odoo SCSS compiles.
        'web._assets_primary_variables': [
            'theme_activewear/static/src/scss/primary_variables.scss',
        ],
        # Frontend (storefront) styles.
        'web.assets_frontend': [
            'theme_activewear/static/src/scss/theme.scss',
        ],
    },

    'images': ['static/description/cover.svg'],
    'application': False,
    'installable': True,
}
