// Tailwind CSS v3 drop-in theme extension (compatible with shadcn/ui & Next.js)
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        display: ["'Playfair Display'", "'Editorial Display'", "serif"],
        sans: ["'Lora'", "system-ui", "sans-serif"],
        mono: ["'IBM Plex Mono'", "ui-monospace", "monospace"],
      },
      colors: {
        canvas: "#FAF8F3",
        surface: "#F2EDE4",
        ink: "#181615",
        accent: "#6B4E3D",
        muted: "#5E564F",
      },
      borderRadius: {
        brand: "0px",
      },
    },
  },
};
