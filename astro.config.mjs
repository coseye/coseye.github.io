import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import tailwindcss from '@tailwindcss/vite';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

// GitHub Pages configuration:
// - If deploying to https://<username>.github.io, keep base: '/'.
// - If deploying to https://<username>.github.io/<repo-name>, set base: '/<repo-name>'
//   and uncomment `site` with your GitHub Pages URL.
export default defineConfig({
  site: 'https://coseye.github.io',
  base: '/',
  integrations: [mdx()],
  vite: {
    plugins: [tailwindcss()],
  },
  markdown: {
    remarkPlugins: [remarkMath],
    rehypePlugins: [rehypeKatex],
    shikiConfig: {
      theme: 'github-dark-default',
      wrap: false,
    },
  },
});
