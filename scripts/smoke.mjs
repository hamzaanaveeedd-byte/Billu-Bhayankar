import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const base=process.env.TEST_URL||'http://127.0.0.1:3412';
const posts=JSON.parse(readFileSync(new URL('../content/posts.json',import.meta.url)));
async function get(path){const r=await fetch(base+path);assert.equal(r.status,200,path);return (await r.text()).replace(/<!--.*?-->/g,'')}
for(const p of ['/','/blog','/about','/contact','/privacy','/terms','/sitemap.xml','/robots.txt','/ads.txt'])await get(p);
for(const p of posts){const h=await get('/blog/'+p.slug);assert.ok(h.includes('BlogPosting'));assert.ok(h.includes(p.title))}
assert.ok((await get('/blog')).includes('40 articles found'));
assert.ok((await get('/blog?category=Design')).includes('8 articles found'));
assert.ok((await get('/blog?q=nonexistentzzzz')).includes('0 articles found'));
assert.ok((await get('/blog?page=2')).includes(posts[9].title));
const invalid=await fetch(base+'/api/contact',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({name:'',email:'bad',message:'short'})});assert.equal(invalid.status,400);
console.log('All 49 routes, search, filters, pagination and invalid-contact validation passed.');
