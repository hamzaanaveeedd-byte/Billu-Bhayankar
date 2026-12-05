import './globals.css';
import {Header,Footer} from '../components/ui';
import {site} from '../lib/posts';
import Script from 'next/script';
import type {Metadata} from 'next';
export const metadata:Metadata={metadataBase:new URL(site),title:{default:'Billu Bhayankar | Practical ideas for curious minds',template:'%s | Billu Bhayankar'},description:'Thoughtful practical guides on technology, creativity, productivity, home and everyday life.',icons:{icon:'/logo.svg'}};
export default function Layout({children}:{children:React.ReactNode}){const client=process.env.NEXT_PUBLIC_ADSENSE_CLIENT;return <html lang="en"><body><a className="sr-only focus:not-sr-only" href="#main">Skip to content</a><Header/><main id="main">{children}</main><Footer/>{client&&<Script async strategy="afterInteractive" src={'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+client} crossOrigin="anonymous"/>}</body></html>}
