// Tailwind CSS v3 drop-in theme extension (compatible with shadcn/ui & Next.js)
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        display: ["'Bricolage Grotesque'", "'Swiss Display'", "sans-serif"],
        sans: ["'DM Sans'", "system-ui", "sans-serif"],
        mono: ["'IBM Plex Mono'", "ui-monospace", "monospace"],
      },
      colors: {
        canvas: "#FAF8F5",
        surface: "#FFFFFF",
        ink: "#111827",
        accent: "#C2410C",
        muted: "#57534E",
      },
      borderRadius: {
        brand: "6px",
      },
    },
  },
};
