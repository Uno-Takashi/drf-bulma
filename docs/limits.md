# Limits

- **The HTML is that of REST framework.** That includes what it lacks: labels are not connected with their fields, and
  some icons have no text for screen readers. A stylesheet cannot change that.
- **Errors at choices.** REST framework up to 3.18 does not mark a list of radio buttons or checkboxes with an error,
  so the text below it is grey. In other fields it does not tell errors from help texts, and both are red.
- **Errors on admin pages.** The box that shows them can stay closed in Chrome and Safari, with and without the theme:
  the script of REST framework may start too late for it. The browsable API shows the same errors below its fields.
- **No switch between light and dark on the page.** `COLOR_SCHEME` sets one look for all visitors.
- **The pages of `include_docs_urls` and Swagger UI** have stylesheets of their own and stay as they are.
- **`BrowsableAPIRenderer.code_style`** (Pygments) has the colours that you choose there, in light and dark.
- **Content Security Policy.** REST framework itself has inline scripts and styles. The theme adds none.
- **Checkboxes and radio buttons** are those of the browser in the colour of links. Bulma has none of its own.
- **The arrow of a select** is a picture, because Bulma draws it on an element that REST framework does not have.

Some colours differ from Bulma, because text needs a contrast of 4.5 to be read easily:

- Quiet text is a little darker than Bulma's weakest, and lighter in dark mode.
- So are hints in empty fields.

Tested are the engines of Chrome, Firefox and Safari in their current versions on Linux. The stylesheets use
`color-mix()`, `:has()` and cascade layers, which browsers have since December 2023.
