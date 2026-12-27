const shapes={
 search:'<circle cx="10.5" cy="10.5" r="7.5"/><path d="m16 16 5 5"/>',
 menu:'<path d="M2 5h20M2 12h20M2 19h20"/>',
 close:'<path d="m5 5 14 14M5 19 19 5"/>',
 sliders:'<path d="M3 7h4m5 0h9M3 17h9m5 0h4"/><circle cx="9.5" cy="7" r="2.5"/><circle cx="14.5" cy="17" r="2.5"/>',
 plus:'<path d="M4 12h16M12 4v16"/>',minus:'<path d="M4 12h16"/>',
 reset:'<path d="M3 4v6h6M3.3 10A9 9 0 1 1 5 17"/>',
 expand:'<path d="M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6"/>',
 tag:'<path d="M3 4h9l9 9-8 8-10-10Z"/><circle cx="8" cy="9" r="1.25"/>',
 orbit:'<path d="M6 17c-6-2-7-7 0-9m12 0c7 2 7 8-4 9H9m2-3-3 3 3 3"/><circle cx="12" cy="8" r="4"/>',
 under:'<path d="M2 17h20M12 14V5M2 11l10 1 10-1M8 6h8"/><circle cx="12" cy="11.5" r="2.5"/>',
 paint:'<path d="m4 10 8-8 9 9-8 8a3 3 0 0 1-4 0l-5-5a3 3 0 0 1 0-4ZM4 11h16M5 2l7 7"/><path d="M20 15q-4 6 0 6t0-6Z" fill="currentColor"/>',
 draft:'<path d="M3 20V4h3m12 0h3v16H3Zm4-4 5-13 5 13m-11-3q6 4 12 0"/><circle cx="12" cy="4" r="1.7" fill="currentColor"/>',
 cut:'<path d="M11 3H4v18h7M15 3h6v18h-6M13 1v22M5 10l5-5m-5 11 5-5m-3 9 3-3"/>',
 xray:'<path d="M8 3H3v5m13-5h5v5M3 16v5h5m8 0h5v-5M2 12h20M7 9a5 5 0 0 1 10 0M7 15a5 5 0 0 0 10 0"/>',
 parts:'<path d="m2 7 10-5 10 5-10 5ZM2 12l10 5 10-5M2 17l10 5 10-5"/>'
};
function ic(n){return '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+shapes[n]+'</svg>'}
document.querySelectorAll('[data-icon]').forEach(o=>{o.insertAdjacentHTML('afterbegin',ic(o.dataset.icon));if(o.ariaLabel)o.title=o.ariaLabel});
