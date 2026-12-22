# searxng-web

searxng-web exposes a single, minimal tool that proxies queries to a locally hosted searxng instance running at `http://host.docker.internal:8081/search?format=json&q=...` and returns normalized results.

## what it provides
- tool: `searxng_search(query, count=5)`
- runner: node script `searxng_search.js`
- output: json `{ query, count, results: [{ title, url, snippet, source }] }`

## usage examples

### simple call
input:
```json
{ "query": "zillow rentals", "count": 3 }

docker exec -it openclaw sh -lc 

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zomgirprogrammer",
  "slug": "searxng-web",
  "displayName": "Searxng Web",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771265989305,
    "commit": "https://github.com/openclaw/skills/commit/bcabd35e710d5b06bdb8c2dc626e097695fcfb23"
  },
  "history": []
}
```

### searxng_search.js

```javascript
const http = require("http");
const { URL } = require("url");
function readStdin(){return new Promise((res,rej)=>{let d="";process.stdin.setEncoding("utf8");process.stdin.on("data",c=>d+=c);process.stdin.on("end",()=>res(d));process.stdin.on("error",rej);});}
function getJson(url){return new Promise((res,rej)=>{http.get(url, r=>{let d="";r.setEncoding("utf8");r.on("data",c=>d+=c);r.on("end",()=>{if(r.statusCode&&r.statusCode>=400)return rej(new Error(`http ${r.statusCode}: ${d.slice(0,300)}`));try{res(JSON.parse(d));}catch(e){rej(new Error(`invalid json: ${e.message}. body=${d.slice(0,300)}`));}});}).on("error",rej);});}
(async()=>{try{const raw=await readStdin();const args=raw?JSON.parse(raw):{};const query=String(args.query||"").trim();const count=Math.max(1,Math.min(10,Number(args.count||5)));if(!query){console.log(JSON.stringify({error:"missing_query"}));process.exit(0);}const u=new URL("http://host.docker.internal:8081/search");u.searchParams.set("q",query);u.searchParams.set("format","json");const j=await getJson(u.toString());const results=Array.isArray(j.results)?j.results.slice(0,count).map(r=>({title:r.title||"",url:r.url||"",snippet:r.content||r.snippet||"",source:"searxng"})):[];process.stdout.write(JSON.stringify({query,count,results},null,2));}catch(e){process.stdout.write(JSON.stringify({error:"searxng_search_failed",message:e.message}));process.exit(0);}})();
```

### skill.json

```json
{
  "schemaVersion": 1,
  "name": "searxng-web",
  "description": "web search via local searxng (no brave api key). provides searxng_search(query, count).",
  "tools": [
    {
      "name": "searxng_search",
      "description": "search the web via local searxng and return normalized results.",
      "inputSchema": {
        "type": "object",
        "properties": {
          "query": { "type": "string" },
          "count": { "type": "integer", "default": 5, "minimum": 1, "maximum": 10 }
        },
        "required": ["query"]
      },
      "runner": { "type": "node", "entrypoint": "searxng_search.js" }
    }
  ]
}
```

