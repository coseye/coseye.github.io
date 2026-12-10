import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const accentEnum = z.enum([
  'cyan',
  'cobalt',
  'teal',
  'emerald',
  'indigo',
  'amber',
  'steel',
]);

const projects = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    shortTitle: z.string(),
    summary: z.string(),
    date: z.coerce.date(),
    domain: z.enum([
      'ai-vision',
      'hardware-embedded',
      'physics-simulation',
      'medical-ai',
      'systems',
    ]),
    domainLabel: z.string(),
    status: z.enum([
      'Completed',
      'Concept / Research Design',
      'Sanitized Overview',
      'In Development',
      'Prototype',
    ]),
    accent: accentEnum.default('cyan'),
    featured: z.boolean().default(false),
    tileSize: z.enum(['1x1', '2x1', '2x2']).optional(),
    tags: z.array(z.string()),
    highlights: z.array(z.string()).optional(),
    repoUrl: z.string().optional(),
    demoUrl: z.string().optional(),
  }),
});

const writing = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/writing' }),
  schema: z.object({
    title: z.string(),
    shortTitle: z.string(),
    summary: z.string(),
    date: z.coerce.date(),
    category: z.enum(['deep-dive', 'engineering-note', 'exploration']),
    categoryLabel: z.string(),
    accent: accentEnum.default('amber'),
    tags: z.array(z.string()),
    readingTime: z.string(),
    featured: z.boolean().default(false),
  }),
});

export const collections = { projects, writing };
