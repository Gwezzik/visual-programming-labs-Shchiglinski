const fs = require("fs");
const path = require("path");
const dir = path.join(__dirname, "..", "flows");
const files = fs.readdirSync(dir).filter((f) => f.endsWith(".json")).sort();
let totalNodes = 0;
let totalFunctions = 0;

function assert(condition, message) {
    if (!condition) throw new Error(message);
}

for (const file of files) {
    const data = JSON.parse(fs.readFileSync(path.join(dir, file), "utf8"));
    assert(Array.isArray(data), `${file}: top-level JSON must be an array`);
    const ids = new Set(data.map((n) => n.id));
    assert(ids.size === data.length, `${file}: duplicate node IDs`);
    totalNodes += data.length;

    const subflowIds = new Set(data.filter((n) => n.type === "subflow").map((n) => n.id));
    const tabIds = new Set(data.filter((n) => n.type === "tab").map((n) => n.id));

    for (const n of data) {
        if (n.z) assert(tabIds.has(n.z) || subflowIds.has(n.z), `${file}: unknown z=${n.z}`);
        for (const output of n.wires || []) {
            for (const target of output) assert(ids.has(target), `${file}: missing wire target ${target}`);
        }
        if (n.type === "function") {
            totalFunctions += 1;
            try {
                new Function("msg", "flow", "global", "node", "env", n.func);
            } catch (e) {
                throw new Error(`${file}: invalid Function "${n.name}": ${e.message}`);
            }
        }
        if (n.type === "subflow") {
            for (const port of [...(n.in || []), ...(n.out || [])]) {
                for (const wire of port.wires || []) assert(ids.has(wire.id), `${file}: missing subflow port node ${wire.id}`);
            }
        }
    }
    console.log(`OK ${file}: ${data.length} nodes`);
}
assert(files.length === 13, `Expected 13 flow JSON files, found ${files.length}`);
console.log(`Validated ${files.length} flow files, ${totalNodes} nodes, ${totalFunctions} Function nodes.`);
