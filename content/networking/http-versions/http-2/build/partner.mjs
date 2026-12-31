// Node's own HTTP/2 client asks our server. Started by: python3 step5.py node
import http2 from 'node:http2';

const session = http2.connect(process.argv[2]);
const get = (path) => new Promise((ok, no) => {
  let status, size = 0;
  session.request({ ':path': path }).on('response', (h) => { status = h[':status']; }).on('data', (d) => { size += d.length; })
    .on('end', () => ok(`${path}: ${status}, ${size.toLocaleString('en')} bytes`)).on('error', no).end();
});
for (const line of await Promise.all(['/catalog', '/photos/42', '/photos/13', '/nothing'].map(get))) console.log(line);
session.close();
