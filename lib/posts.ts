import data from '../content/posts.json';
export const posts=data;
export type Post=(typeof posts)[number];
export const categories=[...new Set(posts.map(p=>p.category))];
export const site=process.env.NEXT_PUBLIC_SITE_URL || 'http://localhost:3000';
export const author='Billu Bhayankar Editorial Team';
