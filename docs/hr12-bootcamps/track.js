const header = document.querySelector('#page-header');
const progress = document.querySelector('#progress');
let frame;
function update() {
  frame = 0;
  const scroll = document.scrollingElement;
  const range = scroll.scrollHeight - scroll.clientHeight;
  const fraction = range > 0 ? Math.max(0, Math.min(1, scroll.scrollTop / range)) : 0;
  progress.style.transform = 'scaleX(' + fraction + ')';
  document.documentElement.style.setProperty('--header-height', (header.offsetHeight + 8) + 'px');
}
function refresh() {
  if (!frame) frame = requestAnimationFrame(update);
}
addEventListener('scroll', refresh, {passive:true});
addEventListener('resize', refresh);
addEventListener('pageshow', refresh);
const observer = new ResizeObserver(refresh);
observer.observe(header);
observer.observe(document.body);
refresh();
