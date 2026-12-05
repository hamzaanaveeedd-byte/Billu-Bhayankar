export function GET(){return new Response((process.env.ADS_TXT||'').replace(/\\n/g,'\n'),{headers:{'content-type':'text/plain; charset=utf-8'}})}
