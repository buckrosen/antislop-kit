// Tailwind CSS v3 drop-in theme extension (compatible with shadcn/ui & Next.js)
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        display: ["'Newsreader'", "'Minimalist Display'", "serif"],
        sans: ["'Source Sans 3'", "system-ui", "sans-serif"],
        mono: ["'IBM Plex Mono'", "ui-monospace", "monospace"],
      },
      colors: {
        canvas: "#F8F7F4",
        surface: "#EFECE6",
        ink: "#18181B",
        accent: "#1D4ED8",
        muted: "#52525B",
      },
      borderRadius: {
        brand: "8px",
      },
    },
  },
};
