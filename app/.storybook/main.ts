import type { StorybookConfig } from '@storybook/sveltekit';
import { mergeConfig } from 'vite';

const config: StorybookConfig = {
  "stories": [
    "../src/**/*.mdx",
    "../src/**/*.stories.@(js|ts|svelte)"
  ],
  "addons": [
    "@storybook/addon-svelte-csf",
    "@chromatic-com/storybook",
    "@storybook/addon-docs",
    "@storybook/addon-a11y",
    "@storybook/addon-vitest"
  ],
  "framework": {
    "name": "@storybook/sveltekit",
    "options": {}
  },
    async viteFinal(config) {
    // Merge your existing Vite config with Storybook's
    return mergeConfig(config, {
      // Add your alias configuration here
      resolve: {
        alias: {
          $lib: '/src/lib',
        },
      },
    });
  },
  
};
export default config;