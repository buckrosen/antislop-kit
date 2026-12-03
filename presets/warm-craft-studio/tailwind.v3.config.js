// Tailwind CSS v3 drop-in theme extension (compatible with shadcn/ui & Next.js)
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        display: ["'Fraunces'", "'Warm Display'", "serif"],
        sans: ["'Plus Jakarta Sans'", "system-ui", "sans-serif"],
        mono: ["'JetBrains Mono'", "ui-monospace", "monospace"],
      },
      colors: {
        canvas: "#FBF7F0",
        surface: "#F3EBDD",
        ink: "#1E1915",
        accent: "#9A3412",
        muted: "#6B5E53",
      },
      borderRadius: {
        brand: "14px",
      },
    },
  },
};
