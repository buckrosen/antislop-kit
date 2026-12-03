// Tailwind CSS v3 drop-in theme extension (compatible with shadcn/ui & Next.js)
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        display: ["'Syne'", "'Kinetic Display'", "sans-serif"],
        sans: ["'Manrope'", "system-ui", "sans-serif"],
        mono: ["'Space Mono'", "ui-monospace", "monospace"],
      },
      colors: {
        canvas: "#111111",
        surface: "#1C1C1C",
        ink: "#F7F7F2",
        accent: "#D9F99D",
        muted: "#A3A3A3",
      },
      borderRadius: {
        brand: "2px",
      },
    },
  },
};
