import {posts,site} from '../lib/posts';
export default function sitemap(){return [...['','/blog','/about','/contact','/privacy','/terms'].map(path=>({url:site+path})),...posts.map(p=>({url:site+'/blog/'+p.slug,lastModified:p.date}))]}
