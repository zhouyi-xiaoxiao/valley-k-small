import { renderAtlasHome } from '@/lib/render-home';

export const metadata = {
  title: { absolute: 'Valley-K Small · a research atlas of first-passage times' },
  description:
    'When does the time a random walker needs to reach a target split into two peaks? Bilingual reports, talks and a book on first-passage times on lattices with shortcuts, by Xiaoxiao Zhouyi.',
  alternates: {
    canonical: 'https://zhouyi-xiaoxiao.github.io/valley-k-small/',
    languages: {
      en: 'https://zhouyi-xiaoxiao.github.io/valley-k-small/',
      'zh-CN': 'https://zhouyi-xiaoxiao.github.io/valley-k-small/cn/',
    },
  },
};

export default function Page() {
  return renderAtlasHome('en', '');
}
