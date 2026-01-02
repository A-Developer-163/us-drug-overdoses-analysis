import js from '@eslint/js';
import tseslint from 'typescript-eslint';
import prettierConfig from 'eslint-config-prettier';
import importPlugin from 'eslint-plugin-import';
import unusedImportsPlugin from 'eslint-plugin-unused-imports';
import globals from 'globals';

export default [
  // 1. Ignore files (Optional, but recommended)
  { ignores: ['dist', 'node_modules', 'build'] },

  // 2. Base JS Config
  js.configs.recommended,

  // 3. TypeScript Config
  ...tseslint.configs.recommended,

  // 4. Prettier (Must be after TS config to override conflicts)
  prettierConfig,

  // 5. Global Environment Settings (replaces "env" in old config)
  {
    languageOptions: {
      globals: {
        ...globals.node,   // CommonJS/Node globals (process, require)
        ...globals.es2020, // ES2020 globals
      },
    },
  },

  // 6. Custom Rules & Plugins
  {
    plugins: {
      import: importPlugin,
      'unused-imports': unusedImportsPlugin,
    },
    
    // Settings required for the 'import' plugin to work with TS paths
    settings: {
      'import/resolver': {
        typescript: true,
        node: true,
      },
    },

    rules: {
      // --- Your Original Rules ---
      'no-undef': 'off', // Off because TS handles this better
      '@typescript-eslint/no-floating-promises': 'error',
      'no-console': 'warn',
      'eqeqeq': 'error',

      // --- Plugin: unused-imports Configuration ---
      // Turn off the native TS unused-vars to avoid double warnings
      '@typescript-eslint/no-unused-vars': 'off', 
      'unused-imports/no-unused-imports': 'error',
      
      // Automatically remove unused variables (optional, strictly for imports use 'no-unused-imports')
      'unused-imports/no-unused-vars': [
        'warn',
        {
          vars: 'all',
          varsIgnorePattern: '^_',
          args: 'after-used',
          argsIgnorePattern: '^_',
        },
      ],

      // --- Plugin: import Configuration (Optional, adds nice ordering) ---
      'import/order': [
        'error',
        {
          groups: ['builtin', 'external', 'internal', ['parent', 'sibling'], 'index', 'object', 'type'],
          'newlines-between': 'always',
          alphabetize: { order: 'asc', caseInsensitive: true },
        },
      ],
    },
  },
];