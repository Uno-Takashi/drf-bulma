// What is particular to Bulma: where its rules go, its stylesheet and licence.
export const NOTICES = [{ name: 'Bulma', dir: 'bulma', used: 'The stylesheet' }];

const SELECT = ':has(> .-select)';

export const map = {
  light: ['[data-theme=light]', '.theme-light'],
  dark: ['[data-theme=dark]', '.theme-dark'],
  map: {
    '.button': '.btn',
    '.is-primary': '.btn-primary',
    '.is-danger': ['.btn-danger', '.-invalid', '.-login-error'],
    '.input': '.-input',
    '.textarea': '.-textarea',
    '.select': SELECT,
    '.control': SELECT,
    select: '.-select',
    '[multiple]': '.-select[multiple]',
    '.label': ['.-label', '.-side-label', 'form.form label'],
    '.table': '.table',
    '.box': ['.-card', '.modal-content', '.tab-content'],
    '.notification': '.-login-error',
    '.pagination': ['.pagination', '.pager'],
    '.pagination-link': '.-page',
    '.is-current': '.-page-active',
    '.dropdown': ':has(> .dropdown-menu)',
    '.dropdown-content': '.dropdown-menu',
    '.dropdown-item': '.-menu-item',
    '.breadcrumb': '.breadcrumb',
    td: '.table td',
    th: '.table th',
  },
  skip: /:not\(:last-child\)|\.select(:[^ ]*)?$|\.field|\.buttons|\.control\.|\.is-light|\.tags|\.breadcrumb (li|ul|a|span)/,
};

export function sheets(read) {
  const { version } = JSON.parse(read('bulma/package.json'));
  return [{ name: 'bulma', title: `Bulma ${version}`, source: read('bulma/css/bulma.css') }];
}
