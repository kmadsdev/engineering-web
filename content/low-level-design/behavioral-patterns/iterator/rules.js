// Take Mia, Mona and Milo out of a list and a map while walking over them.
// Run: node rules.js
const names = ["Ada", "Mia", "Mona", "Nuri", "Milo", "Olga"];
const show = (what, left) => console.log(what.padEnd(38), [...left].join(" "));

let list = [...names];
for (const name of list) if (name.startsWith("M")) list.splice(list.indexOf(name), 1);
show("Array, for...of with splice", list);

list = [...names];
list.forEach(name => { if (name.startsWith("M")) list.splice(list.indexOf(name), 1); });
show("Array, forEach with splice", list);

show("Array, filter into a new one", names.filter(name => !name.startsWith("M")));

const map = new Map(names.map((name, i) => [name, i]));
for (const name of map.keys()) if (name.startsWith("M")) map.delete(name);
show("Map, for...of with delete", map.keys());
