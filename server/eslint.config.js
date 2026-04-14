import js from '@eslint/js';
import tseslint from 'typescript-eslint';
import prettierConfig from 'eslint-config-prettier';
import importPlugin from 'eslint-plugin-import';
import unusedImportsPlugin from 'eslint-plugin-unused-imports';
import globals from 'globals';

export default [
  { ignores: ['dist', 'node_modules', 'build'] },

  // 1. Base JS Config
  js.configs.recommended,

  // 2. TypeScript Config
  ...tseslint.configs.recommended,

  // 3. Prettier
  prettierConfig,

  // 4. Global Settings & Parser Options
  {
    // We add parserOptions here to enable TS extension imports if needed
    languageOptions: {
      globals: {
        ...globals.node,
        ...globals.es2020,
      },
      parserOptions: {
        allowImportingTsExtensions: true, 
      },
    },
  },

  // 5. Plugin Settings & Rules
  {
    plugins: {
      import: importPlugin,
      'unused-imports': unusedImportsPlugin,
    },
    
    settings: {
      'import/resolver': {
        // This requires: npm install -D eslint-import-resolver-typescript
        typescript: true,
        node: true,
      },
    },

    rules: {
      'no-undef': 'off',
      
      // TypeScript Rules
      '@typescript-eslint/no-floating-promises': 'error',
      
      // General Code Rules
      'no-console': 'warn',
      'eqeqeq': 'error',

      // --- REMOVED 'allowImportingTsExtensions' from here ---

      // --- Plugin: unused-imports ---
      '@typescript-eslint/no-unused-vars': 'off', 
      'unused-imports/no-unused-imports': 'error',
      'unused-imports/no-unused-vars': [
        'warn',
        {
          vars: 'all',
          varsIgnorePattern: '^_',
          args: 'after-used',
          argsIgnorePattern: '^_',
        },
      ],

      // --- Plugin: import ---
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