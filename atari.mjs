// 式が、どの文字に当たるかを見せる: node atari.mjs '式' '文章'
//   node atari.mjs '\d+(?=円)' 'りんご120円、3個で350円'
export function show(pattern, text, flags = "") {
  let n = 0;
  for (const m of text.matchAll(new RegExp(pattern, "g" + flags))) {
    n += 1;
    console.log(n, m.index, m.index + m[0].length, JSON.stringify(m[0]));
  }
  if (!n) console.log("当たりなし");
}

const [pattern, text] = process.argv.slice(2);
if (text === undefined) console.log("使い方：node atari.mjs '式' '文章'");
else show(pattern, text.replaceAll("\\n", "\n"), "m");
