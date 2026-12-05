import assert from 'node:assert/strict';
import {readFileSync,existsSync} from 'node:fs';
const posts=JSON.parse(readFileSync(new URL('../content/posts.json',import.meta.url)));
assert.equal(posts.length,40);assert.equal(new Set(posts.map(p=>p.slug)).size,40);
const counts=posts.map(p=>{assert.ok(existsSync(new URL('../public'+p.image,import.meta.url)));assert.ok(p.sections.length>=5);const wordCount=p.sections.map(s=>s.body).join(' ').trim().split(/\s+/).length;assert.ok(wordCount>=1000,p.title);return wordCount});
console.log('40 unique slugs, 40 local images, '+Math.min(...counts)+'–'+Math.max(...counts)+' words per article.');
