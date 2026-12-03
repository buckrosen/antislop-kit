// Tailwind CSS v3 drop-in theme extension (compatible with shadcn/ui & Next.js)
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        display: ["'Cormorant Garamond'", "'Editorial Display'", "serif"],
        sans: ["'Jost'", "system-ui", "sans-serif"],
        mono: ["'IBM Plex Mono'", "ui-monospace", "monospace"],
      },
      colors: {
        canvas: "#F9F6F2",
        surface: "#EFE9E1",
        ink: "#1C1917",
        accent: "#7C2D12",
        muted: "#78716C",
      },
      borderRadius: {
        brand: "2px",
      },
    },
  },
};
