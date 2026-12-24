const fps = 30;
const cuts: ReadonlyArray<readonly [frame: number, title: string]> = [
  [0, "Вадим за стеклом"], [54, "Сумка и деньги"], [174, "Разгон и погоня"],
  [240, "Москва · набережная"], [325, "Пролёт по этажам"], [455, "Два кабинета"], [511, "Директор"], [649, "Кредитный договор"],
  [765, "Посёлок"], [825, "Миша Вуду"], [945, "Строительство клуба"],
  [1084, "Картина и смета"], [1128, "Взнос партнёра"], [1170,"Вызов Вадима"], [1245, "Вадим берёт трубку"], [1375, "Выписка и смета"],
  [1487, "Химполигон"], [1635, "Приложение и подпись"], [1764, "Заявление"]
];

function element<T extends HTMLElement>(selector: string, type: new () => T): T {
  const node = document.querySelector(selector);
  if (!(node instanceof type)) throw new Error("Не найден элемент " + selector);
  return node;
}

const v = element("video", HTMLVideoElement);
const chapters = element("#chapters", HTMLDivElement);
const clock = element("#time", HTMLOutputElement);
const speed = element("#speed", HTMLSelectElement);
const problem = element("#problem", HTMLDivElement);
const facet = element("nav button", HTMLButtonElement);
const prism = element("#old", HTMLButtonElement);
const two = (n: number) => String(n).padStart(2, "0");
const stamp = (frame: number) =>
  two(Math.floor(frame / (60 * fps))) + ":" + two(Math.floor(frame / fps) % 60);
const lastFrame = () => Math.round((Number.isFinite(v.duration) ? v.duration : 60.6) * fps) - 1;
const currentFrame = () => Math.floor(v.currentTime * fps + 0.0001);
const timeAt = (frame: number) => (frame + 0.1) / fps;

type Position = { time: number; play: boolean };
let pending: Position | undefined;
function go(position: Position) {
  if (v.readyState < HTMLMediaElement.HAVE_METADATA) {
    pending = position;
    return;
  }
  pending = undefined;
  v.playbackRate = Number(speed.value);
  v.currentTime = Math.min(position.time, timeAt(lastFrame()));
  if (position.play) {
    void v.play().catch((err: unknown) => {
      if (err instanceof DOMException && err.name === "AbortError") return;
      if (!v.error) problem.textContent = "Для запуска нажми ▶ на видео.";
    });
  } else v.pause();
}

const markers = cuts.map(([frame, title]) => {
  const button = document.createElement("button");
  const label = document.createElement("b");
  label.textContent = stamp(frame);
  button.append(label, title);
  const time = timeAt(frame);
  button.dataset.t = String(time);
  button.onclick = () => { go({ time, play: true }); };
  chapters.append(button);
  return { frame, button };
});
function update() {
  const frame = Math.min(lastFrame(), currentFrame());
  clock.value = stamp(frame) + ":" + two(frame % fps);
  markers.forEach(({ frame: start, button }, i) => {
    const active = frame >= start && frame < (markers[i + 1]?.frame ?? Infinity);
    button.classList.toggle("on", active);
  });
}
function step(change: number) {
  const frame = pending ? Math.floor(pending.time * fps) : currentFrame();
  go({ time: timeAt(Math.max(0, Math.min(lastFrame(), frame + change))), play: false });
}
element("#prev", HTMLButtonElement).onclick = () => step(-1);
element("#next", HTMLButtonElement).onclick = () => step(1);
speed.onchange = () => { v.playbackRate = Number(speed.value); };
function switchVideo(active: HTMLButtonElement, file: string) {
  if (active.classList.contains("current") && !v.error) return;
  pending ??= { time: v.currentTime, play: !v.paused };
  for (const button of [facet, prism]) {
    button.classList.toggle("current", button === active);
    button.setAttribute("aria-pressed", String(button === active));
  }
  problem.textContent = "";
  v.src = file;
}
facet.onclick = () => switchVideo(facet, "Zavtra-Facet.mp4");
prism.onclick = () => switchVideo(prism, location.pathname.endsWith("/facet/Watch.html")
  ? "../prism/Zavtra-Prism.mp4" : "Zavtra-Prism.mp4");
v.onloadedmetadata = () => { if (pending) go(pending); };
v.onerror = () => {
  problem.textContent = "Не удалось открыть " + v.getAttribute("src") + ". Проверь расположение MP4.";
};
v.onplaying = () => { problem.textContent = ""; };
v.ontimeupdate = v.onseeked = update;
let refreshId = 0;
function tick() {
  update();
  if (!v.paused && !v.ended) refreshId = requestAnimationFrame(tick);
}
document.addEventListener("keydown", (e) => {
  if (e.target instanceof HTMLSelectElement || e.target === v || e.altKey || e.ctrlKey || e.metaKey) return;
  if (e.key === "," || e.key === ".") {
    e.preventDefault();
    step(e.key === "." ? 1 : -1);
  }
  if (e.code === "KeyV" && !e.repeat) (facet.classList.contains("current") ? prism : facet).click();
});
v.onplay = () => { cancelAnimationFrame(refreshId); tick(); };
update();
