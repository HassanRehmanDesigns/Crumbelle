<div align="center">

<p>
  <a href="https://crumbelle.ca/"><img src="./docs/crumbelle-logo.svg" width="240" alt="Crumbelle Artisan Baking"></a>
</p>

### Artisan baking. A thoughtfully crafted storefront.

Shopify storefront design and theme customization for Crumbelle.

<p>
  <img src="https://img.shields.io/badge/Shopify-Storefront-7AB55C?style=flat-square&amp;logo=shopify&amp;logoColor=white" alt="Shopify storefront">
  <img src="https://img.shields.io/badge/Theme-Horizon-382B29?style=flat-square" alt="Built on Horizon">
  <img src="https://img.shields.io/badge/Source-Liquid_%2B_CSS-C45B36?style=flat-square" alt="Liquid and CSS source">
</p>

<p align="center">
<a href="https://crumbelle.ca/"><img src="./docs/visit-site.svg" width="164" height="40" alt="Visit Crumbelle"></a> <a href="./design-source/"><img src="./docs/explore-code.svg" width="164" height="40" alt="Explore the code"></a>
</p>

</div>

---

## The Project

Crumbelle brings an artisan bakery's identity into a Shopify shopping experience. Warm cream backgrounds, burgundy accents, expressive typography, and seasonal product imagery carry the brand from the homepage through product browsing and ordering.

The storefront builds on Shopify's **Horizon** theme with custom Liquid sections and dedicated styling for desktop and mobile.

## Storefront Highlights

<table width="100%">
<thead>
<tr>
<th align="left" width="220">Experience</th>
<th align="left" width="1000">Design focus</th>
</tr>
</thead>
<tbody>
<tr><td><strong>First impression</strong></td><td>Seasonal hero, custom navigation, and clear calls to action</td></tr>
<tr><td><strong>Product discovery</strong></td><td>Menu banners, product presentation, and related products</td></tr>
<tr><td><strong>Brand storytelling</strong></td><td>Bakery content, kitchen section, and benefits</td></tr>
<tr><td><strong>Shopping flow</strong></td><td>Styling for cart, order, and order-review pages</td></tr>
<tr><td><strong>Across screens</strong></td><td>Responsive layouts and mobile-specific presentation</td></tr>
</tbody>
</table>

## Technology

<p>
  <img src="https://cdn.simpleicons.org/shopify/7AB55C" width="36" height="36" alt="Shopify" title="Shopify"> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/html5/html5-original.svg" width="36" height="36" alt="HTML5" title="HTML5"> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/css3/css3-original.svg" width="36" height="36" alt="CSS3" title="CSS3"> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/javascript/javascript-original.svg" width="36" height="36" alt="JavaScript" title="JavaScript"> &nbsp;
  <img src="https://cdn.simpleicons.org/json/E6DCD5" width="36" height="36" alt="JSON" title="JSON">
</p>

**Shopify / Liquid / HTML5 / CSS3 / JavaScript / JSON**

<table width="100%">
<thead>
<tr>
<th align="left" width="220">Technology</th>
<th align="left" width="1000">Used for</th>
</tr>
</thead>
<tbody>
<tr><td><strong>Shopify</strong></td><td>Storefront platform and theme integration</td></tr>
<tr><td><strong>Liquid</strong></td><td>Dynamic theme markup and reusable sections</td></tr>
<tr><td><strong>HTML5</strong></td><td>Semantic page structure</td></tr>
<tr><td><strong>CSS3</strong></td><td>Layout, responsive styling, typography, and visual effects</td></tr>
<tr><td><strong>JavaScript</strong></td><td>Interactive storefront behaviour</td></tr>
<tr><td><strong>JSON</strong></td><td>Page templates and theme configuration</td></tr>
</tbody>
</table>

**Theme foundation:** Shopify Horizon.

The live storefront uses this stack. Published source in this repository is limited to selected Liquid sections and CSS files.

## Explore the Source

<table width="100%">
<tr>
<td align="center" width="400"><strong>8</strong><br>Liquid sections</td>
<td align="center" width="400"><strong>19</strong><br>CSS files</td>
<td align="center" width="400"><strong>27</strong><br>Design source files</td>
</tr>
</table>

<table width="100%">
<thead>
<tr>
<th align="left" width="600">Start here</th>
<th align="left" width="600">Source</th>
</tr>
</thead>
<tbody>
<tr><td>Homepage hero</td><td><a href="./design-source/sections/crumbelle-hero.liquid">Liquid</a> / <a href="./design-source/assets/crumbelle-hero.css">CSS</a></td></tr>
<tr><td>Header and navigation</td><td><a href="./design-source/sections/crumbelle-header.liquid">Liquid</a> / <a href="./design-source/assets/crumbelle-header.css">CSS</a></td></tr>
<tr><td>Homepage content</td><td><a href="./design-source/sections/crumbelle-home-content.liquid">Liquid</a> / <a href="./design-source/assets/crumbelle-home-content.css">CSS</a></td></tr>
<tr><td>Related products</td><td><a href="./design-source/sections/crumbelle-related-products.liquid">Liquid</a> / <a href="./design-source/assets/crumbelle-related-products.css">CSS</a></td></tr>
<tr><td>Cart presentation</td><td><a href="./design-source/assets/crumbelle-cart.css">CSS</a></td></tr>
</tbody>
</table>

<details>
<summary>Repository structure</summary>

```text
crumbelle/
|-- README.md
|-- docs/            # README button assets
|-- design-source/
    |-- README.md
    |-- sections/     # Selected visual Liquid sections
    |-- assets/       # Custom storefront CSS
```

</details>

## Using This Repository

Browse the linked source to review the section structure and styling. For the working storefront, visit **[crumbelle.ca](https://crumbelle.ca/)**.

This is a curated source showcase, not an installable Shopify theme. Referenced images, snippets, blocks, scripts, and store settings are not included, so these files do not run as a standalone website.

## Source Validation

GitHub Actions validates section schema JSON, SVG markup, and local documentation links on pushes to main and pull requests.

Run the same checks locally with Python 3.12 or later.

```sh
python scripts/validate_source.py
```

These checks verify the published source structure. They do not render the storefront or replace a complete Shopify theme check.

## Credits

The underlying **Horizon** theme is by **Shopify**. Crumbelle branding and storefront assets belong to their respective owners. No reuse license is granted by this repository.

---

<p align="center">
<a href="https://crumbelle.ca/"><img src="./docs/storefront-button.svg" width="190" height="40" alt="Explore the storefront"></a> <a href="https://wa.me/923190117360"><img src="./docs/whatsapp-button.svg" width="130" height="40" alt="WhatsApp Hassan"></a>
</p>
