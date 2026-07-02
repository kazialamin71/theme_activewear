# Activewear Theme — Odoo 19 Community starter

A scaffold for a premium activewear / sportswear storefront. It styles the
standard Odoo eCommerce (`website_sale`) rather than replacing it, so cart,
checkout, variants, inventory and payments all keep working.

## What's inside
- `static/src/scss/primary_variables.scss` — brand colors + button radius (design tokens)
- `static/src/scss/theme.scss` — typography, nav, buttons, product card, snippets
- `views/snippets/s_hero_fullbleed.xml` — full-bleed hero block
- `views/snippets/s_category_tiles.xml` — edge-to-edge category image grid
- `views/snippets/snippets.xml` — registers the two blocks in the builder
- `views/website_sale_templates.xml` — hover image-swap + color swatch row on product cards

## Install
1. Copy the `theme_activewear` folder into your Odoo addons path
   (e.g. `~/odoo/custom_addons/`).
2. Restart Odoo with that path:
   `./odoo-bin -c odoo.conf -u theme_activewear` (or `-i` for first install).
3. Turn on developer mode, then **Apps → Update Apps List → search "Activewear"**
   and install. (You may need to remove the "Apps" filter to see it.)
4. Open the website editor; the two custom blocks appear under **Structure**.

## Customize first
- **Colors**: edit the five `$o-color-*` values in `primary_variables.scss`.
- **Font**: change the Google Fonts `@import` and `font-family` in `theme.scss`.
- **Hover image**: works automatically once products have a second image
  (Product → Extra Media). The first extra image is used as the hover state.
- **Swatches**: create a product attribute with display type **Color**, set the
  HTML color on each value, and assign it to products.

## Version-sensitive spots (most likely to need a tweak on your build)
Odoo's internal storefront templates change between versions. If something
doesn't appear, check these three hooks against your installed source:

1. **Snippet panel id** in `snippets.xml` — target is `#snippet_structure`.
   Confirm in `website/.../snippets/snippets.xml`.
2. **Product image container class** in `website_sale_templates.xml` —
   targets `oe_product_image`. Confirm in `website_sale.products_item`.
3. **Product info container** for swatches — targets `o_wsale_product_information`.

## Next build steps (not yet scaffolded)
- Image mega-menu (header template override)
- Announcement bar wired to the `.o_aw_announcement` style
- Lookbook / editorial page snippet
- Rewards club: install the `loyalty` module and add it to `depends`
- "Shop by color" filtered collection pages
