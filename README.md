# Favorite Recipes

A hand-painted archive of recipes and the menus they were cooked for, built with Jekyll and served by GitHub Pages.

## Add or fill in a recipe

One file per recipe in `_recipes/`, for example `_recipes/potato-gratin.md`:

```markdown
---
title: Potato gratin
painting: potato-gratin   # optional, a picture in assets/art
serves: 6
time: 1 hour 30 minutes
ingredients:
  - First ingredient
  - "Second ingredient: quote any line that contains a colon"
---
1. First step.
2. Second step.
```

To credit a recipe, add `source: Alice Waters`. To split the ingredients into parts, group them:

```yaml
ingredients:
  - group: For the topping
    items:
      - 4 tablespoons unsalted butter
```

It joins the A to Z index automatically. Until it has ingredients or a method, its page shows a blank recipe card.

## Add a menu

One file per menu in `_menus/`, for example `_menus/christmas-2027.md`:

```markdown
---
title: Christmas 2027
date: 2027-12-25
recipes:
  - potato-gratin         # the recipe's file name, without .md
  - Good bread and butter # anything not in the archive is shown as plain text
---
An optional note about the day.
```

Menus are listed by `date`, newest first. For a menu that isn't tied to a day, such as "Favorite repeats", write `undated: true` instead of a date; those come last. Each recipe page links back to the menus it appears on.

## Paintings

The artwork is painted by the Python scripts in `_art/`. Add a function to `_art/produce.py`, list its name under `DISHES` in `_art/paint.py`, then:

```bash
pip install numpy scipy pillow
python3 _art/paint.py potato_gratin
```

To use a photo or scan instead, save it as `assets/art/NAME.webp` (about 1200px wide) and `assets/art/NAME-small.webp` (about 400px).

## Preview locally

```bash
bundle install
bundle exec jekyll serve
```

The site's name, address and description are in `_config.yml`.
