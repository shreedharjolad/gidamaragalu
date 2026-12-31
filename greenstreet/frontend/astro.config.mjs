import { defineConfig } from 'astro/config';
import react from '@astrojs/react';
import { AstroPWAIntegration } from '@vite-pwa/astro';

export default defineConfig({
  vite: {
    server: {
      proxy: {
        '/api': {
          target: 'http://localhost:8080',
          changeOrigin: true,
          headers: {
            Host: 'greenstreet.192.168.29.118.nip.io'
          }
        }
      }
    },
    preview: {
      allowedHosts: [
        'newsletters-will-acute-reduce.trycloudflare.com'
      ],
      proxy: {
        '/api': {
          target: 'http://localhost:8080',
          changeOrigin: true,
          headers: {
            Host: 'greenstreet.192.168.29.118.nip.io'
          }
        }
      }
    }
  },
  integrations: [
    react(),

    AstroPWAIntegration({
      // Ask users before refreshing when a new version is available.
      registerType: 'prompt',

      devOptions: {
        enabled: false
      },
      // Application identity and installation settings.
      manifest: {
        id: '/',
        name: 'GreenStreet',
        short_name: 'GreenStreet',
        description: 'Community-powered tree conservation in Kalaburagi.',
        lang: 'en-IN',

        start_url: '/',
        scope: '/',
        display: 'standalone',

        background_color: '#f0fdf4',
        theme_color: '#166534',

        icons: [
          {
            src: '/icons/icon-192.png',
            sizes: '192x192',
            type: 'image/png',
            purpose: 'any'
          },
          {
            src: '/icons/icon-512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'any'
          },
          {
            src: '/icons/icon-512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'maskable'
          }
        ]
      },

      // Cache generated static application files.
      workbox: {
        globPatterns: [
          '**/*.{html,js,css,svg,ico,woff,woff2}'
        ],

        navigateFallbackDenylist: [
          /^\/api(?:\/|$)/
        ]
      }
    })
  ]
});