// Tailwind CSS v3 drop-in theme extension (compatible with shadcn/ui & Next.js)
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        display: ["'Recursive'", "'Obsidian Display'", "monospace"],
        sans: ["'Instrument Sans'", "system-ui", "sans-serif"],
        mono: ["'IBM Plex Mono'", "ui-monospace", "monospace"],
      },
      colors: {
        canvas: "#0B0E11",
        surface: "#131920",
        ink: "#F1F5F9",
        accent: "#10B981",
        muted: "#94A3B8",
      },
      borderRadius: {
        brand: "4px",
      },
    },
  },
};
