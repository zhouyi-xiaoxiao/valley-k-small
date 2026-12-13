import 'katex/dist/katex.min.css';
import '@/app/globals.css';

const BASE_PATH = (process.env.NEXT_PUBLIC_BASE_PATH || '').replace(/\/$/, '');
const CN_LANG_SCRIPT = "if(/\\/cn(\\/|$)/.test(location.pathname))document.documentElement.lang='zh-CN';";

export const metadata = {
  title: {
    default: 'Valley-K Small · a research atlas of first-passage times',
    template: '%s · Valley-K Small',
  },
  description:
    'Bilingual reports, talks and a book on first-passage times of random walks on lattices with shortcuts, by Xiaoxiao Zhouyi.',
  metadataBase: new URL('https://zhouyi-xiaoxiao.github.io/valley-k-small/'),
  openGraph: { type: 'website', title: 'Valley-K Small · a research atlas of first-passage times', description: 'Bilingual reports, talks and a book on first-passage times of random walks on lattices with shortcuts, by Xiaoxiao Zhouyi.', url: 'https://zhouyi-xiaoxiao.github.io/valley-k-small/', siteName: 'Valley-K Small' },
  twitter: { card: 'summary', title: 'Valley-K Small · a research atlas of first-passage times', description: 'Bilingual reports, talks and a book on first-passage times of random walks on lattices with shortcuts, by Xiaoxiao Zhouyi.' },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        {/* Pages under /cn/ are Chinese; the static export has one root layout, so set the document language before first paint. */}
        <script dangerouslySetInnerHTML={{ __html: CN_LANG_SCRIPT }} />
        <link rel="icon" href={`${BASE_PATH}/favicon.svg`} type="image/svg+xml" />
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify({ '@context': 'https://schema.org', '@type': 'WebSite', name: 'Valley-K Small · a research atlas of first-passage times', url: 'https://zhouyi-xiaoxiao.github.io/valley-k-small/', author: { '@id': 'https://zhouyixiaoxiao.com/#person' } }) }} />
      </head>
      <body>{children}</body>
    </html>
  );
}
