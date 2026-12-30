// The same request in two framings, as bytes. Run: node frames.mjs
const m = JSON.stringify({ jsonrpc: '2.0', id: 7, method: 'order.get', params: { id: 'ord_7Q2M9KX4' } });
const order = '{"id":"ord_7Q2M9KX4","status":"paid","currency":"EUR","total":12990,"items":[{"sku":"MUG-01","quantity":2,"unit_price":2495},'
  + '{"sku":"TEAPOT-03","quantity":1,"unit_price":6500},{"sku":"TEA-12","quantity":1,"unit_price":1500}],"created_at":"2026-03-14T09:26:53Z"}';
const n = s => Buffer.byteLength(s), lsp = s => `Content-Length: ${n(s)}\r\n\r\n${s}`, r = `{"jsonrpc":"2.0","id":7,"result":${order}}`;
const dump = (b, from, to) => { for (let i = from; i < to; i += 16) { const c = b.subarray(i, Math.min(i + 16, to));
  console.log(i.toString(16).padStart(4, '0'), c.toString('hex').replace(/../g, '$& ').padEnd(48), c.toString('latin1').replace(/[^ -~]/g, '.')); } };
console.log('Content-Length:', n(lsp(m)), 'bytes'); dump(Buffer.from(lsp(m)), 0, 48);
console.log('One line:', n(m) + 1, 'bytes'); dump(Buffer.from(m + '\n'), 0, 16); dump(Buffer.from(m + '\n'), 64, n(m) + 1);
console.log('body', n(m), 'answer', n(r), '| both ways: line', n(m) + n(r) + 2, ' header', n(lsp(m)) + n(lsp(r)));
const tea = '{"jsonrpc":"2.0","id":8,"method":"order.note","params":{"text":"Grüner Tee"}}';
console.log('"Grüner Tee" message:', tea.length, 'characters,', n(tea), 'bytes');
console.log('JSON.stringify of a text with a line break:', JSON.stringify('two\nlines'));
// One log line before three messages. How many does each reader still see?
const stream = f => [Buffer.from('order service ready\n'), ...[1, 2, 3].map(id => Buffer.from(f(`{"jsonrpc":"2.0","id":${id},"result":"paid"}`)))];
const framed = find => chunks => { let buf = '', ids = [], errors = 0;              // find: header text -> length or undefined
  for (const c of chunks) { buf += c.toString('latin1');
    for (;;) { const end = buf.indexOf('\r\n\r\n'); if (end < 0) break;
      const len = find(buf.slice(0, end)); if (len === undefined) { buf = buf.slice(end + 4); errors++; break; }
      if (buf.length < end + 4 + len) break;
      ids.push(JSON.parse(buf.slice(end + 4, end + 4 + len)).id); buf = buf.slice(end + 4 + len); } }
  return `messages read: ${ids.join(', ') || 'none'}, errors: ${errors}`; };
const strict = h => { const i = h.indexOf(':'); return h.slice(0, i).toLowerCase() === 'content-length' ? +h.slice(i + 1) : undefined; };
const search = h => { const x = /^content-length:\s*(\d+)/im.exec(h); return x ? +x[1] : undefined; };
const lines = chunks => { const ids = []; let errors = 0;
  for (const l of Buffer.concat(chunks).toString().split('\n').filter(Boolean)) try { ids.push(JSON.parse(l).id); } catch { errors++; }
  return `messages read: ${ids.join(', ')}, errors: ${errors}`; };
console.log('header, name = all before the first colon :', framed(strict)(stream(lsp)));
console.log('header, searched line by line             :', framed(search)(stream(lsp)));
console.log('one message per line                      :', lines(stream(s => s + '\n')));
