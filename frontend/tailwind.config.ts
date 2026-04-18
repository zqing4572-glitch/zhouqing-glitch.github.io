/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: [
    './index.html',
    './src/**/*.{vue,js,ts,jsx,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        background: '#131318',
        'surface-container-lowest': '#0e0e13',
        'surface-container-low': '#1b1b20',
        'surface-container': '#1f1f24',
        'surface-container-high': '#2a292f',
        'surface-container-highest': '#35343a',
        primary: '#4cd7f6',
        secondary: '#d0bcff',
        tertiary: '#ffb873',
        'on-primary': '#003640',
        'on-secondary': '#3c0091',
        'on-tertiary': '#4b2800',
        'on-surface': '#e4e1e9',
        'on-background': '#e4e1e9',
        error: '#ffb4ab',
        outline: '#869397',
        'outline-variant': '#3d494c',
      },
      fontFamily: {
        headline: ['Manrope', 'sans-serif'],
        body: ['Inter', 'sans-serif'],
        label: ['Inter', 'sans-serif'],
      },
      borderRadius: {
        DEFAULT: '0.25rem',
        lg: '0.5rem',
        xl: '0.75rem',
        '2xl': '1rem',
        '3xl': '1.5rem',
        '4xl': '2rem',
        full: '9999px',
      },
    },
  },
  plugins: [],
}
