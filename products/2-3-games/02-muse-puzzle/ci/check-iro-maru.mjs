// 『いろまる』検品CI: 仕様（spec.md）の機械的に判定できる項目をチェックする。
// 使い方: node check-iro-maru.mjs [対象HTMLのパス]
// 終了コード: 違反があれば 1、なければ 0。
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const path = process.argv[2] ?? new URL('../iro-maru.html', import.meta.url).pathname;
const html = readFileSync(path, 'utf8');

let failures = 0;
const fail = (msg) => { failures++; console.log('NG: ' + msg); };
const ok = (msg) => console.log('OK: ' + msg);

// 1. 外部参照がないこと（単一HTMLで完結）
const externalPatterns = [
  [/<script[^>]+src\s*=/i, '外部スクリプト (script src)'],
  [/<link[^>]+href\s*=/i, '外部スタイルシート (link href)'],
  [/<img[^>]+src\s*=\s*["']https?:/i, '外部画像 (img src http)'],
  [/@import/i, 'CSS @import'],
  [/url\(\s*["']?https?:/i, 'CSS url(http...)'],
];
let extFound = false;
for (const [re, label] of externalPatterns) {
  if (re.test(html)) { fail('外部参照があります: ' + label); extFound = true; }
}
if (!extFound) ok('外部参照なし（単一HTMLで完結）');

// 2. 色相は6状態（25/85/145/205/265/325）のみ
const huesBlock = html.match(/var HUES = \[([\s\S]*?)\];/);
if (!huesBlock) {
  fail('HUES 定義が見つかりません');
} else {
  const hues = [...huesBlock[1].matchAll(/h:\s*(\d+)/g)].map((m) => Number(m[1]));
  const expected = [25, 85, 145, 205, 265, 325];
  if (JSON.stringify(hues) === JSON.stringify(expected)) ok('色相は6状態 ' + expected.join('/') + '°');
  else fail('HUES が仕様と違います: ' + JSON.stringify(hues));
}

// 3. ステージ構成
const stagesBlock = html.match(/var STAGES = \[([\s\S]*?)\n\];/);
if (!stagesBlock) {
  fail('STAGES 定義が見つかりません');
} else {
  const body = stagesBlock[1];
  const stageChunks = body.split(/\n\s*\{\s*lv:/).slice(1);
  if (stageChunks.length === 10) ok('ステージ数は10');
  else fail('ステージ数が10ではありません: ' + stageChunks.length);

  stageChunks.forEach((chunk, idx) => {
    const lv = idx + 1;
    const lvMatch = chunk.match(/^\s*(\d+)/);
    if (!lvMatch || Number(lvMatch[1]) !== lv) fail(`Lv.${lv}: lv 番号が順番どおりではありません`);
    const par = chunk.match(/par:\s*(\d+)/);
    if (!par || Number(par[1]) <= 0) fail(`Lv.${lv}: par が未設定です`);
    for (const key of ['startHue', 'goalHue']) {
      const m = chunk.match(new RegExp(key + ':\\s*(\\d+)'));
      if (!m || Number(m[1]) < 0 || Number(m[1]) > 5) fail(`Lv.${lv}: ${key} が色相の範囲（0〜5）外です`);
    }
    const gridMatch = chunk.match(/grid:\s*\[([\s\S]*?)\]/);
    if (!gridMatch) { fail(`Lv.${lv}: grid が見つかりません`); return; }
    const rows = [...gridMatch[1].matchAll(/'([^']*)'/g)].map((m) => m[1]);
    const size = lv <= 3 ? 5 : 6;
    if (rows.length !== size) fail(`Lv.${lv}: 盤面の行数が ${size} ではありません（${rows.length}行）`);
    for (const row of rows) {
      if (row.length !== size) fail(`Lv.${lv}: 盤面の行の長さが ${size} ではありません: "${row}"`);
    }
    const flat = rows.join('');
    if ((flat.match(/S/g) || []).length !== 1) fail(`Lv.${lv}: スタート S が1つではありません`);
    if ((flat.match(/G/g) || []).length !== 1) fail(`Lv.${lv}: ゴール G が1つではありません`);
  });
  if (failures === 0) ok('全ステージの盤面・パー・色相指定が仕様どおり');
}

// 4. 操作ボタンと凡例
for (const label of ['もどる', 'はじめから', 'つぎへ']) {
  if (html.includes(label)) ok('ボタン「' + label + '」あり');
  else fail('ボタン「' + label + '」が見つかりません');
}
if (/legend|凡例/.test(html)) ok('凡例バーあり');
else fail('凡例バーが見つかりません');

// 5. JavaScript の構文チェック
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1]);
if (scripts.length === 0) fail('script ブロックが見つかりません');
for (const [i, s] of scripts.entries()) {
  try { new vm.Script(s); } catch (e) { fail(`script #${i + 1} に構文エラー: ${e.message}`); }
}
if (scripts.length > 0) ok('JavaScript 構文エラーなし');

console.log(failures === 0 ? '\n検品CI: すべて合格' : `\n検品CI: ${failures} 件の違反`);
process.exit(failures === 0 ? 0 : 1);
